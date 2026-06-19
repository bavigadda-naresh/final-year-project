from flask import Flask, render_template, request
from model import predict_url

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/dashboard", methods=["POST"])
def dashboard():
    username = request.form["username"]
    return render_template("dashboard.html", username=username)

@app.route("/url_scan")
def url_scan():
    return render_template("url_scan.html")

@app.route("/scan_url", methods=["POST"])
def scan_url():
    url = request.form["url"]

    result = predict_url(url)

    if result == 1:
        output = "⚠️ Phishing Website Detected"
    else:
        output = "✅ Safe Website"

    return render_template("result.html", url=url, output=output)

if __name__ == "__main__":
    app.run(debug=True)