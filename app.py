from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/intro")
def intro():
    return render_template("intro.html")

@app.route("/calculation", methods=["GET", "POST"])
def calculation():
    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height_ft = float(request.form["height"])
            height_m = height_ft * 0.3048
            height_cm = round(height_m * 100, 1)
            bmi = round(weight / (height_m ** 2), 2)

            if bmi < 18.5:
                category = "Underweight"
                advice = "You are underweight. Consider increasing calorie intake and consulting a nutritionist."
                color = "underweight"
            elif 18.5 <= bmi < 24.9:
                category = "Normal weight"
                advice = "Great! You have a healthy BMI. Keep maintaining a balanced diet and exercise."
                color = "normal"
            elif 25 <= bmi < 29.9:
                category = "Overweight"
                advice = "You are overweight. Regular exercise and a healthy diet can help reduce weight."
                color = "overweight"
            else:
                category = "Obese"
                advice = "Your BMI is in the obese range. Please consult a healthcare professional."
                color = "obese"

            return render_template(
                "bmi.html",
                weight=weight,
                height_cm=height_cm,
                bmi=bmi,
                category=category,
                advice=advice,
                color=color
            )
        except ValueError:
            return render_template("calculation.html", error="Please enter valid numbers.")
    return render_template("calculation.html")

if __name__ == "__main__":
    app.run(debug=True)

