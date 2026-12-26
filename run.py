from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to storepylot"

@app.route("/about")
def about():
    return "Storepylot helps small store manage their bussiness."

if __name__ == "__main__":
    app.run(debug=True)