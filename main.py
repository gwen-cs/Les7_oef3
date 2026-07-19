from flask import Flask, render_template
from dotenv import load_dotenv
from products import PRODUCTS
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("GEHEIME_CODE")

@app.route("/")
def index():
    return render_template(
        "index.html"
    )

