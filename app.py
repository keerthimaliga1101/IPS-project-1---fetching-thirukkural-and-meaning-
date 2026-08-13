from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    kural = None
    meaning = None
    error = None
    number = None

    if request.method == "POST":

        number = request.form.get("number")

        # Validate input
        try:
            number = int(number)

            if number < 1 or number > 1330:
                error = "திருக்குறள் எண் 1 முதல் 1330 வரை இருக்க வேண்டும்."

            else:
                # Live API
                url = f"https://tamil-kural-api.vercel.app/api/kural/{number}"

                response = requests.get(url)

                if response.status_code == 200:

                    data = response.json()

                    kural = data.get("kural")
                    meaning_data = data.get("meaning", {})

                    # Tamil meaning
                    meaning = meaning_data.get("ta_mu_va")

                else:
                    error = "திருக்குறள் தரவை பெற முடியவில்லை."

        except ValueError:
            error = "தயவுசெய்து சரியான எண்ணை உள்ளிடவும்."

    return render_template(
        "index.html",
        kural=kural,
        meaning=meaning,
        error=error,
        number=number
    )


if __name__ == "__main__":
    app.run(debug=True)
    