
async function getTemperature() {
    const output = document.getElementById("temperature");

    try {
        const url =
            "https://api.open-meteo.com/v1/forecast" +
            "?latitude=47.4979" +
            "&longitude=19.0402" +
            "&current=temperature_2m" +
            "&timezone=Europe%2FBudapest";

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error("Weather API request failed");
        }

        const data = await response.json();

        const temperature = data.current.temperature_2m;

        output.textContent = `Budapest: ${temperature} °C`;

    } catch (error) {
        output.textContent = "Temperature unavailable";
        console.error(error);
    }
}

getTemperature();
