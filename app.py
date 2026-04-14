from flask import Flask, request
import datetime

app = Flask(__name__)

# Middleware
@app.before_request
def log_request():
    print("Time:", datetime.datetime.now())
    print("Method:", request.method)
    print("URL:", request.url)
    print("----------------------")

@app.route("/")
def home():
    return "Home Page"

@app.route("/about")
def about():
    return "About Page"

if __name__ == "__main__":
    app.run(debug=True)