from flask import Flask, render_template, request, redirect
from backend.categories import add_category, get_categories
from backend.dashboard import get_dashboard
from backend.products import add_product, get_inventory, get_low_stock
from backend.suppliers import add_supplier, get_suppliers, update_supplier, remove_supplier
from backend.purchase import add_purchase, get_purchases
from backend.sale import add_sale, get_sales
from backend.returns import add_return, get_returns
from backend.expenses import add_expense, get_expenses
from backend.customers import add_customer, get_customers
from backend.reports import get_reports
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
        print("PURCHASE FORM SUBMITTED")

        supplier_id = int(request.form["supplier_id"])
        product_id = int(request.form["product_id"])
        quantity = int(request.form["quantity"])
        unit_cost = float(request.form["unit_cost"])

        add_purchase(supplier_id, product_id, quantity, unit_cost)

        print("PURCHASE FUNCTION FINISHED")
        return redirect("/purchases")

    purchases = get_purchases()
    return render_template("purchases.html", purchases=purchases)
@app.route("/sales", methods=["GET", "POST"])
def sales_page():

    if request.method == "POST":

        product_id = int(request.form["product_id"])
        quantity = int(request.form["quantity"])
        payment_method = request.form["payment_method"]

        add_sale(product_id, quantity, payment_method)

        return redirect("/sales")

    sales = get_sales()

    return render_template("sales.html", sales=sales)
@app.route("/returns", methods=["GET", "POST"])
def returns_page():

    if request.method == "POST":

        sale_id = int(request.form["sale_id"])
        product_id = int(request.form["product_id"])
        quantity = int(request.form["quantity"])
        condition = request.form["condition"]

        add_return(sale_id, product_id, quantity, condition)

        return redirect("/returns")

    returns = get_returns()

    return render_template("returns.html", returns=returns)
@app.route("/expenses", methods=["GET", "POST"])
def expenses_page():

    if request.method == "POST":

        title = request.form["title"]
        category = request.form["category"]
        amount = float(request.form["amount"])
        description = request.form["description"]

        add_expense(title, category, amount, description)

        return redirect("/expenses")

    expenses = get_expenses()

    return render_template("expenses.html", expenses=expenses)
@app.route("/customers", methods=["GET", "POST"])
def customers_page():

    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        address = request.form["address"]

        add_customer(name, phone, address)

        return redirect("/customers")

    customers = get_customers()

    return render_template("customers.html", customers=customers)
@app.route("/reports")
def reports_page():
    reports = get_reports()
    return render_template("reports.html", reports=reports)