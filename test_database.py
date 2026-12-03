import database

# database_connection - the database connection object returned by connect_to_database
def test_select_all (database_connection):
    table = "faculty"
    database.select_all(database_connection, table)

# database_connection - the database connection object returned by connect_to_database
def test_insert(database_connection):
    table_name = "student"
    column_names = ["ID", "name", "grade"]
    insert_values = [111222556, "Mickey Mouse", 5]
    database.insert(database_connection, table_name, column_names, insert_values)
