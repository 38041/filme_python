from flask import Blueprint, request
from controllers.filme_controllers import get_filme, create_filme


filme_routes = Blueprint('filme_routes', __name__)

@filme_routes.route('/filme', methods=['GET'])
def filme_get():
    return get_filme()

@filme_routes.route('/filme', methods=['GET'])
def filme_get():
    return create_filme(request.json)
    