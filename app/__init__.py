from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to StorePilot!"

@app.route("/about")
def about():
    return "StorePilot helps small stores manage their business."