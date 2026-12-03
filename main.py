import database
import test_database

def main():
    database_connection = database.connect_to_database()

    if database_connection.is_connected():
        print("Successfully connected to the database.")

    # Testing functions
    
    #test_database.test_insert(database_connection) # Running multiple times will give an error as you cannot add a student with the same ID twice
    test_database.test_select_all(database_connection)
    test_database.test_select_from_where(database_connection)
    database_connection.close()

if __name__ == "__main__":
    main()
