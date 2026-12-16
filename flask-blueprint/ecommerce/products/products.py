from flask import Blueprint, render_template

from ecommerce.models import Product, db

products_bp = Blueprint(
    "products_bp",
    __name__,
    template_folder="templates",
    static_folder="static",
    static_url_path="assets",
)


@products_bp.route("/")
def list_products():
    products = db.session.execute(db.select(Product)).scalars()
    return render_template("products/list.html", products=products)


@products_bp.route("/view/<int:product_id>")
def view_product(product_id):
    product = db.get_or_404(Product, product_id)
    return render_template("products/view.html", product=product)
