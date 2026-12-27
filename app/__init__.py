from flask import Flask, render_template, request, redirect
from categories import add_category, get_categories

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to StorePylot!"


@app.route("/about")
def about():
    return "StorePylot helps small stores manage their business."


@app.route("/categories", methods=["GET", "POST"])
def categories_page():
    if request.method == "POST":
        name = request.form["name"].strip()
        if name:
            add_category(name)
        return redirect("/categories")
    return render_template("categories.html", categories=get_categories())