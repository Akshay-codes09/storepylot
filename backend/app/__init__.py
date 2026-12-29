from flask import Flask, render_template, request, redirect
from backend.categories import add_category, get_categories
from backend.dashboard import get_dashboard
from backend.products import add_product, get_inventory, get_low_stock

app = Flask(
    __name__,
    template_folder="../../frontend/templates",
    static_folder="../../frontend/static"
)
@app.route("/")
def home():
    return render_template("landing.html")


@app.route("/dashboard")
def dashboard_page():
    dashboard_data = get_dashboard()

    return render_template(
        "dashboard.html",
        dashboard_data=dashboard_data
    )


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
@app.route("/products", methods=["GET", "POST"])
def products_page():

    if request.method == "POST":

        name = request.form["name"].strip()
        category_id = int(request.form["category_id"])
        sku = request.form["sku"].strip()
        purchase_price = float(request.form["purchase_price"])
        selling_price = float(request.form["selling_price"])

        if name and sku:
            add_product(
                name,
                category_id,
                sku,
                purchase_price,
                selling_price
            )

        return redirect("/products")

    products = get_inventory()
    low_stock = get_low_stock()

    return render_template(
        "products.html",
        products=products,
        low_stock=low_stock
    )