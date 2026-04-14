from flask import Blueprint
from controllers.product_controller import create_product

product_routes = Blueprint("product_routes", __name__)

product_routes.route("/produtos", methods=["POST"])(create_product)