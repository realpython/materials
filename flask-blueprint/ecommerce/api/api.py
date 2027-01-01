from flask import Blueprint

from ecommerce.models import Product, db

api_bp = Blueprint("api_bp", __name__)


@api_bp.route("/products/")
def list_products():
    products = db.session.execute(db.select(Product)).scalars()
    return {"products": [product.to_dict() for product in products]}


@api_bp.route("/products/<int:product_id>")
def get_product(product_id):
    return db.get_or_404(Product, product_id).to_dict()
