from flask import request, jsonify
from app import app
from app.models.users import check_user_connection # Import the helper function
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()
