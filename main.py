import database
import test_database

def main():
    database_connection, tunnel = database.connect_to_database()

    if database_connection.is_connected():
        print("Successfully connected to the database.")

    # Testing functions
    
    # Running multiple times will give an error as you cannot add a student with the same ID twice
    #test_database.test_insert(database_connection) 
    test_database.test_select_all(database_connection)
    test_database.test_select_from_where(database_connection)
    # Don't run this unless you want to change one of the student's grade values
    #test_database.update_set_from_where(database_connection)

    database_connection.close()
    tunnel.stop()

if __name__ == "__main__":
    main()
