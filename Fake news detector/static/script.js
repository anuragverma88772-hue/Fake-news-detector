async function checkNews() {

    const title = document.getElementById("title").value.trim();

    const text = document.getElementById("text").value.trim();

    const button = document.getElementById("checkBtn");


    if (!title && !text) {

        alert("Please enter a headline or news article.");

        return;
    }


    button.disabled = true;

    button.innerText = "⏳ Analyzing...";


    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                title: title,

                text: text

            })

        });


        const data = await response.json();


        if (!data.success) {

            alert(data.message);

            return;
        }


        // Result

        const resultText =
            document.getElementById("resultText");

        const resultIcon =
            document.getElementById("resultIcon");

        const description =
            document.getElementById("resultDescription");


        resultText.innerText =
            data.result + " NEWS";


        // Confidence

        document.getElementById("confidence").innerText =
            data.confidence + "%";


        document.getElementById("progressBar").style.width =
            data.confidence + "%";


        // Probabilities

        document.getElementById("fakeProbability").innerText =
            data.fake_probability + "%";


        document.getElementById("realProbability").innerText =
            data.real_probability + "%";


        // Risk

        document.getElementById("risk").innerText =
            data.risk;


        // Result description

        if (data.result === "Fake") {

            resultIcon.innerText = "🚨";

            description.innerText =
                "The model detected patterns associated with potentially misleading or fabricated information.";

        } else {

            resultIcon.innerText = "✅";

            description.innerText =
                "The model classified this article as likely credible based on its learned patterns.";

        }


    } catch (error) {

        console.error(error);

        alert(
            "Something went wrong. Make sure the Flask server is running."
        );

    } finally {

        button.disabled = false;

        button.innerText = "🔍 Check News";

    }

}