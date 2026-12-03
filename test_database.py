import database

# database_connection - the database connection object returned by connect_to_database
def test_select_all (database_connection):
    table = "faculty"
    print("Test select all:")
    database.select_all(database_connection, table)
    print("\n")

# database_connection - the database connection object returned by connect_to_database
def test_insert(database_connection):
    table_name = "student"
    column_names = ["ID", "name", "grade"]
    insert_values = [111222556, "Mickey Mouse", 5]
    database.insert(database_connection, table_name, column_names, insert_values)


# database_connection - the database connection object returned by connect_to_database
def test_select_from_where(database_connection):
    table = "student"
    column_names = ["ID", "name"]
    condition = "grade < %s AND grade > %s"
    values = [8, 5]
    print("Test select from where:")
    database.select_from_where(
        database_connection, 
        table, 
        column_names, 
        condition, 
        values)
    print("\n")

# database_connection - the database connection object returned by connect_to_database
def update_set_from_where(database_connection):
    table = "student"
    updates = ["grade = %s"]
    condition = "name = %s"
    values = [5, "John Backpack"]
    database.update_set_where(database_connection, table, updates, condition, values)