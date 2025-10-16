from app.db_configration import MyConfiguration, Database
import mysql.connector
from flask import jsonify
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

class Users:
    def __init__(self, connection):
        """
        The constructor requires a database connection object.
        """
        if not connection:
            raise ValueError("Database connection object is required.")
        try:
            self.connection = connection
            self.cursor = connection.cursor(dictionary=True) # Use dictionary=True to get results as dicts
        except Exception as err:
            print(f'Error initializing Users model: {err}')
            raise

    

# mar walba fucntion hoose waxaad ka sameystaa object class kaaga, 
# tusaale class Users ii sameysan, waxaan ka sameystay
# object users_object :   users_object = Users(mysql_connect.connection)
def check_user_connection():
    """
    Establishes a database connection and returns a configured Users object.
    """
    try:
        my_configuration = MyConfiguration()
        mysql_connect = Database(
            host=my_configuration.DB_HOSTNAME,
            port=3306,
            user=my_configuration.DB_USERNAME,
            password=my_configuration.DB_PASSWORD,
            database=my_configuration.DB_NAME
        )
        mysql_connect.make_connection()
        # Create an instance of the Users class correctly, with the connection
        users_object = Users(mysql_connect.connection)
        return True, users_object
    except Exception as e:
        print(f'Failed to connect to the database: {e}')
        return False, f'Error: {e}'
