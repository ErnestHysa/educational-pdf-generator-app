"""
Database models for the application.

This module defines the SQLAlchemy data models that are used to structure
the application's database. It includes the `User` model and the `db`
object that is used to interact with the database.
"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    """
    Represents a user in the database.

    Attributes:
        id (int): The unique identifier for the user.
        username (str): The user's chosen username, which must be unique.
        email (str): The user's email address, which must be unique.
    """
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        """
        Provides a developer-friendly string representation of the User object.
        """
        return f'<User {self.username}>'

    def to_dict(self):
        """
        Converts the User object to a dictionary.

        This is useful for serializing the object to JSON.

        Returns:
            dict: A dictionary containing the user's public information.
        """
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email
        }
