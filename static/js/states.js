document.addEventListener("DOMContentLoaded", async function () {

    const stateSelect = document.getElementById("state");
    const lgaSelect = document.getElementById("lga");

    if (!stateSelect || !lgaSelect) return;

    try {

        const response = await fetch("/static/data/states-lgas.json");

        const stateInfo = await response.json();

        // Populate States
        stateInfo.forEach((item) => {

            stateSelect.add(new Option(item.state, item.state));

        });

        // Populate LGAs
        stateSelect.addEventListener("change", function () {

            lgaSelect.length = 1;

            const selectedState = stateInfo.find(
                item => item.state === this.value
            );

            if (!selectedState) return;

            selectedState.local.forEach((lga) => {

                lgaSelect.add(new Option(lga, lga));

            });

        });

    } catch (error) {

        console.error("Error loading State/LGA data:", error);

    }

});