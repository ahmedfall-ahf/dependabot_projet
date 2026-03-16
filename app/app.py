from flask import Flask
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "Dependabot Security Demo"

@app.route("/api")
def api():
    r = requests.get("https://api.github.com")
    return r.json()

if __name__ == "__main__":
    app.run(debug=True)