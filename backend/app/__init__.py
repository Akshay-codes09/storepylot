import os
from flask import Flask, render_template, request, redirect
from backend import products
from backend import customers
from backend import suppliers
from backend.categories import add_category, get_categories
from backend.dashboard import get_dashboard
from backend.products import add_product, get_inventory, get_low_stock
from backend.suppliers import add_supplier, get_suppliers, update_supplier, remove_supplier
from backend.purchase import add_purchase, get_purchases
from backend.sale import add_sale, get_sales
from backend.returns import add_return, get_returns, get_return_options
from backend.expenses import add_expense, get_expenses
from backend.customers import add_customer, get_customers
from backend.reports import get_reports
from backend.assets import add_asset, get_assets, update_asset, remove_asset
from backend.orders import add_order, get_orders, update_order_status
app = Flask(
    __name__,
    template_folder="../../frontend/templates",
    static_folder="../../frontend/static"
)
app.config["DEMO_MODE"] = (
    os.environ.get("STOREPYLOT_DEMO_MODE") == "1"
)


@app.before_request
def protect_demo():

    if (
        app.config["DEMO_MODE"]
        and request.method not in ("GET", "HEAD", "OPTIONS")
    ):
        return "StorePylot is in read-only demo mode.", 403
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
    categories = get_categories()

    return render_template(
        "products.html",
        products=products,
        low_stock=low_stock,
        categories=categories
    )
@app.route("/suppliers", methods=["GET", "POST"])
def suppliers_page():
    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        address = request.form["address"]
        add_supplier(name, phone, address)
        return redirect("/suppliers")

    suppliers = get_suppliers()
    return render_template("suppliers.html", suppliers=suppliers)

@app.route("/purchases", methods=["GET", "POST"])
def purchases_page():

    if request.method == "POST":

        supplier_id = int(request.form["supplier_id"])
        product_id = int(request.form["product_id"])
        quantity = int(request.form["quantity"])
        unit_cost = float(request.form["unit_cost"])

        add_purchase(
            supplier_id,
            product_id,
            quantity,
            unit_cost
        )

        return redirect("/purchases")

    purchases = get_purchases()
    suppliers = get_suppliers()
    products = get_inventory()

    return render_template(
        "purchases.html",
        purchases=purchases,
        suppliers=suppliers,
        products=products
    )
@app.route("/sales", methods=["GET", "POST"])
def sales_page():
    if request.method == "POST":

        product_id = int(request.form["product_id"])
        quantity = int(request.form["quantity"])
        payment_method = request.form["payment_method"]

        customer_id = request.form.get("customer_id", "").strip()

        if customer_id:
            customer_id = int(customer_id)
        else:
            customer_id = None

        add_sale(product_id, quantity, payment_method, customer_id)

        return redirect("/sales")

    sales = get_sales()
    customers = get_customers()
    products = get_inventory()

    return render_template(
        "sales.html",
        sales=sales,
        customers=customers,
        products=products
    )
    sales = get_sales()

    return render_template("sales.html", sales=sales)
@app.route("/returns", methods=["GET", "POST"])
def returns_page():

    if request.method == "POST":

        sale_item = request.form["sale_item"]
        sale_id, product_id = map(int, sale_item.split(":"))

        quantity = int(request.form["quantity"])
        condition = request.form["condition"]

        add_return(sale_id, product_id, quantity, condition)

        return redirect("/returns")

    returns = get_returns()
    return_options = get_return_options()

    return render_template(
        "returns.html",
        returns=returns,
        return_options=return_options
    )
@app.route("/orders", methods=["GET", "POST"])
def orders_page():

    if request.method == "POST":

        action = request.form.get("action", "add")

        if action == "add":
            customer_id = int(request.form["customer_id"])
            product_id = int(request.form["product_id"])
            quantity = int(request.form["quantity"])

            add_order(customer_id, product_id, quantity)

        elif action == "update":
            order_id = int(request.form["order_id"])
            status = request.form["status"]

            update_order_status(order_id, status)

        return redirect("/orders")

    orders = get_orders()
    customers = get_customers()
    products = get_inventory()

    return render_template(
        "orders.html",
        orders=orders,
        customers=customers,
        products=products
    )
@app.route("/reports")
def reports_page():
    reports = get_reports()
    return render_template("reports.html", reports=reports)
@app.route("/assets", methods=["GET", "POST"])
def assets_page():

    if request.method == "POST":

        action = request.form.get("action", "add")

        if action == "add":
            name = request.form["name"].strip()
            category = request.form["category"].strip()
            purchase_price = float(request.form["purchase_price"])
            purchase_date = request.form["purchase_date"]
            condition = request.form["condition"]

            if name and category and purchase_price >= 0:
                add_asset(
                    name,
                    category,
                    purchase_price,
                    purchase_date,
                    condition
                )

        elif action == "update":
            asset_id = int(request.form["asset_id"])
            name = request.form["name"].strip()
            category = request.form["category"].strip()
            purchase_price = float(request.form["purchase_price"])
            purchase_date = request.form["purchase_date"]
            condition = request.form["condition"]

            update_asset(
                asset_id,
                name,
                category,
                purchase_price,
                purchase_date,
                condition
            )

        elif action == "remove":
            asset_id = int(request.form["asset_id"])
            remove_asset(asset_id)

        return redirect("/assets")

    assets = get_assets()

    return render_template("assets.html", assets=assets)
@app.route("/customers", methods=["GET", "POST"])
def customers_page():

    if request.method == "POST":

        name = request.form["name"].strip()
        phone = request.form["phone"].strip()
        address = request.form["address"].strip()

        if name:
            add_customer(name, phone, address)

        return redirect("/customers")

    customers = get_customers()

    return render_template(
        "customers.html",
        customers=customers
    )
@app.route("/expenses", methods=["GET", "POST"])
def expenses_page():

    if request.method == "POST":

        title = request.form["title"].strip()
        category = request.form["category"]
        amount = float(request.form["amount"])
        description = request.form["description"].strip()

        if title and category and amount >= 0:
            add_expense(title, category, amount, description)

        return redirect("/expenses")

    expenses = get_expenses()

    return render_template(
        "expenses.html",
        expenses=expenses
    )