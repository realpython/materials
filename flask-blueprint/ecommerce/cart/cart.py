from flask import Blueprint, render_template

cart_bp = Blueprint("cart_bp", __name__, template_folder="templates")


@cart_bp.route("/")
def view_cart():
    return render_template("cart/view.html", items=[])
