from flask import Blueprint, current_app, jsonify, request
from src.http_types.http_request import HttpRequest
from src.main.composer.product_creator_composer import product_creator_composer
from src.main.composer.product_finder_composer import product_finder_composer


products_routes_bp = Blueprint('products_routes', __name__)

@products_routes_bp.route('/products', methods=['POST'])
def insert_product():
    http_request = HttpRequest(body=request.get_json())
    product_creator = product_creator_composer(
        current_app.extensions["redis_connection"],
        current_app.extensions["postgresql_connection"],
    )
    http_response = product_creator.create(http_request)

    return jsonify(http_response.body), http_response.status_code

@products_routes_bp.route('/products/<product_name>', methods=['GET'])
def get_product(product_name):
    http_request = HttpRequest(params={ 'product_name': product_name })
    product_finder = product_finder_composer(
        current_app.extensions["redis_connection"],
        current_app.extensions["postgresql_connection"],
    )
    http_response = product_finder.find_by_name(http_request)

    return jsonify(http_response.body), http_response.status_code
