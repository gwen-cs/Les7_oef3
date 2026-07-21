from flask import Flask, render_template, request, redirect, flash, url_for, session
from dotenv import load_dotenv
from products import PRODUCTS
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("GEHEIME_CODE")

@app.route("/", methods = ["GET", "POST"])
def index():

    if request.method == "POST":
        return uit_te_voeren()

    cart = session.get("cart", [])

    cart_total = 0

    for item in cart:
        cart_total += item["price"] * item["quantity"]

    return render_template(
        "index.html",
        products=PRODUCTS,
        cart=cart,
        cart_total=cart_total
    )


def uit_te_voeren ():

    product_id = request.form.get("product")
    aantal = int(request.form.get("quantity"))

    product = find_product_by_id(product_id)

    if not product:
        flash("Product not found.")
        return redirect(
            url_for("index")
        )

    item = {
        "name": product["name"],
        "price": product["price"],
        "quantity": aantal
    }

    cart = session.get("cart", [])
    cart.append(item)
    session['cart']= cart


    totaal = product["price"] * aantal

    flash (
        f"You added { aantal } x {product['name']} to your chart "
        f"Totaal: EUR {totaal:.2f}"
    )

    return redirect(url_for("index"))


def find_product_by_id (product_id):
    for product in PRODUCTS:
        if product['id'] == product_id:
            return product
    return None