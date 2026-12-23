
const dateInput = document.getElementById("journey_date");
const form = document.getElementById("flightForm");
const searchButton = document.getElementById("searchButton");

// Prevent selecting a past journey date
if (dateInput) {
    const today = new Date();
    const localDate = new Date(
        today.getTime() - today.getTimezoneOffset() * 60000
    ).toISOString().split("T")[0];

    dateInput.min = localDate;
}

// Prevent selecting the same source and destination
if (form) {
    form.addEventListener("submit", function(event) {

        const source = document.getElementById("source").value;
        const destination = document.getElementById("destination").value;

        if (source === destination) {
            event.preventDefault();
            alert("Source and destination cannot be the same.");
            return;
        }

        searchButton.textContent = "Searching...";
        searchButton.disabled = true;
    });
}
