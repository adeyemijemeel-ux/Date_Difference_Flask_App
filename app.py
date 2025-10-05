from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        try:
            date1 = request.form["date1"]
            date2 = request.form["date2"]

            d1 = datetime.strptime(date1, "%Y-%m-%d")
            d2 = datetime.strptime(date2, "%Y-%m-%d")

            diff = abs((d2 - d1).days)

            result = f"The difference between {date1} and {date2} is {diff} day(s)."
        except ValueError:
            result = "Please enter valid dates."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
