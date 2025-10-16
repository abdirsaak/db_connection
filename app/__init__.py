from flask import Flask
from flask_cors import CORS 


app = Flask(__name__)
app.config["SECRET_KEY"] = "abdi@12"
CORS(app)



# ............ modules
from app.models import users



# ............ views

from  app.views import user
