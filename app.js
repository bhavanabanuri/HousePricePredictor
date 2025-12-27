function onPageLoad() {
    console.log("document loaded");
    var url = "/get_location_names";  // matches FastAPI
    $.get(url, function (data, status) {
        console.log("got response for get_location_names request", data);
        if (data) {
            var uiLocations = document.getElementById("uiLocations");
            $('#uiLocations').empty();
            $('#uiLocations').append(new Option("Choose a Location", ""));
            data.locations.forEach(function (loc) {
                $('#uiLocations').append(new Option(loc, loc));
            });
        }
    });
}

function getBHKValue() {
    return $("input[name='uiBHK']:checked").val();
}

function getBathValue() {
    return $("input[name='uiBathrooms']:checked").val();
}

function onClickedEstimatePrice() {
    var sqft = parseFloat($("#uiSqft").val());
    var bhk = parseInt(getBHKValue());
    var bath = parseInt(getBathValue());
    var location = $("#uiLocations").val();

    // balcony default
    var balcony = 1;

    var data = {
        total_sqft: sqft,
        bhk: bhk,
        bath: bath,
        balcony: balcony,
        location: location
    };

    $.ajax({
        url: "/predict",
        type: "POST",
        contentType: "application/json",
        data: JSON.stringify(data),
        success: function (resp) {
            $("#uiEstimatedPrice").html("<h2>" + resp.estimated_price + " Lakh</h2>");
        },
        error: function (err) {
            console.log(err);
            $("#uiEstimatedPrice").html("<h2>Error estimating price</h2>");
        }
    });
}


window.onload = onPageLoad;
