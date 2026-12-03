import mysql.connector
import config

# Create Python functions corresponding to SQL operations
# i.e. SELECT, INSERT, UPDATE, DELETE
def connect_to_database():
    # Connect to MySQL database
    return mysql.connector.connect(
    host =config.host,
    user = config.user,
    password = config.password,
    database = config.database)