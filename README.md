# CS405GProject

Database for Middle School After School Activities
# Info on Connecting to a MySQL Database

To connect to a local SQL database, you will need to do the following:

- Set up/install MySQL locally. Here, you will set up your password.

- Connect to MySQL from your terminal using 'mysql -u root -p'. You will be prompted to enter your password.

- Once you have connected, run 'CREATE DATABASE database_name;' to create your database

- To check if you correctly created a database, run 'SHOW DATABASES;'

- Next, create a file in the project directory entitled "config.py". Note that the file MUST be named this exactly or else it will not be covered by .gitignore and may be pushed to the GitHub.

- config.py should contain the following lines:

```
    host = "localhost"

    user = "root"

    password = (your password)

    database = (your database name)
```

- Run the main file main.py in the terminal. You should receive a message saying you've connected to the database.