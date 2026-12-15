from flask import Blueprint, Flask

api_bp = Blueprint("api_bp", __name__, url_prefix="/api")
products_api_bp = Blueprint("products_api_bp", __name__)


@products_api_bp.route("/")
def list_products():
    return {"products": ["Keyboard", "Mouse"]}


api_bp.register_blueprint(products_api_bp, url_prefix="/products")

app = Flask(__name__)
app.register_blueprint(api_bp)
