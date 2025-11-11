"""
API routes for user management.

This blueprint provides a set of RESTful endpoints for interacting with user data,
including creating, reading, updating, and deleting users (CRUD). Each endpoint
is designed to handle standard HTTP methods and return JSON responses.
"""
from flask import Blueprint, jsonify, request
from src.models.user import User, db

user_bp = Blueprint('user', __name__)

@user_bp.route('/users', methods=['GET'])
def get_users():
    """
    Retrieves a list of all users.

    This endpoint returns a JSON array containing all users in the database,
    with each user represented as a dictionary.

    Returns:
        A JSON response with a list of all users and a 200 OK status code.
    """
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])

@user_bp.route('/users', methods=['POST'])
def create_user():
    """
    Creates a new user.

    This endpoint accepts a JSON object with 'username' and 'email' in the
    request body and creates a new user in the database.

    Returns:
        A JSON response with the newly created user's data and a 201 Created
        status code.
    """
    data = request.json
    user = User(username=data['username'], email=data['email'])
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@user_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    Retrieves a single user by their ID.

    This endpoint returns the data for a specific user, identified by their
    unique ID. If the user is not found, it returns a 404 Not Found error.

    Args:
        user_id (int): The unique identifier for the user.

    Returns:
        A JSON response with the user's data and a 200 OK status code, or a
        404 Not Found error if the user does not exist.
    """
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """
    Updates an existing user's information.

    This endpoint updates a user's 'username' and/or 'email' based on the
    JSON data provided in the request body. If the user is not found, it
    returns a 404 Not Found error.

    Args:
        user_id (int): The unique identifier for the user.

    Returns:
        A JSON response with the updated user's data and a 200 OK status code.
    """
    user = User.query.get_or_404(user_id)
    data = request.json
    user.username = data.get('username', user.username)
    user.email = data.get('email', user.email)
    db.session.commit()
    return jsonify(user.to_dict())

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """
    Deletes a user.

    This endpoint removes a user from the database, identified by their unique
    ID. If the user is not found, it returns a 404 Not Found error.

    Args:
        user_id (int): The unique identifier for the user.

    Returns:
        An empty response with a 204 No Content status code upon successful
        deletion.
    """
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return '', 204
