import database

def main():
    database_connection = database.connect_to_database()

    if database_connection.is_connected():
        print("Successfully connected to the database.")
    database_connection.close()

if __name__ == "__main__":
    main()
