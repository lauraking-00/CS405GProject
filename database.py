import mysql.connector
import config

# The purpose of this file is to create Python functions corresponding 
# to SQL operations
# i.e. SELECT, INSERT, UPDATE, DELETE

# Connects to the database using the information
# provided in the config.py file
def connect_to_database():
    # Connect to MySQL database
    return mysql.connector.connect(
    host =config.host,
    user = config.user,
    password = config.password,
    database = config.database)

# Python function corresponding to SELECT * FROM (table)
# This will display the table
# database - the database connection object returned by connect_to_database
# table (string) - the name of the table
def select_all(database, table):
    cursor = database.cursor()
    cursor.execute(f"SELECT * FROM {table}")
    results = cursor.fetchall()
    print(results)
    return results

# Python function corresponding to SELECT FROM WHERE
# table (string) - the name of the table
# columns (list) - list of column names
# condition (string) - condition to filter data i.e. >10
# values (list) - list of values
def select_from_where(database, table, columns, condition, values):
    cursor = database.cursor()
    column_vals = ", ".join(columns)
    sql = f"SELECT {column_vals} FROM {table} WHERE {condition}"
    cursor.execute(sql, values)
    results = cursor.fetchall()
    print(results)
    return results

# Python function corresponding to INSERT INTO (table) VALUES (values)
# table (string) - the name of the table
# columns (list) - list of column names
# values (list) - list of values
def insert(database, table, columns, values):
    cursor = database.cursor()
    column_vals = ", ".join(columns)
    # Placeholder for the actual values to be passed into
    placeholder_vals = ", ".join(["%s"] * len(values))
    sql = f"INSERT INTO {table} ({column_vals}) VALUES ({placeholder_vals})"
    cursor.execute(sql, values)
    database.commit()

# Python function corresponding to UPDATE SET WHERE
# table (string) - the name of the table
# updates (list) - list of updates formatted as (column name) = (value) strings
# condition (string) - condition to filter data i.e. >10
# values (list) - list of values
def update_set_where(database, table, updates, condition, values):
    cursor = database.cursor()
    update_vals = ", ".join(updates)
    sql = f"UPDATE {table} SET {update_vals} WHERE {condition}"
    cursor.execute(sql, values)
    database.commit()

