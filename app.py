from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "c007e3295a93387d13a5eb8214cdced4"

@app.route("/", methods=["GET", "POST"])
def home():

    forecast = None
    error = None

    if request.method == "POST":

        city = request.form.get("city")

        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            error = "City not found"

        else:

            forecast = []

            for item in data["list"][:8]:

                weather = {
                    "time": item["dt_txt"],
                    "temp": item["main"]["temp"],
                    "desc": item["weather"][0]["description"],
                    "icon": item["weather"][0]["icon"]
                }

                forecast.append(weather)

    return render_template("index.html", forecast=forecast, error=error)


if __name__ == "__main__":
    app.run(debug=True)