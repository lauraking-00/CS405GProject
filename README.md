# CS405GProject

Database for Middle School After School Activities
## How to run

#### Set up MySQL

- Set up/install MySQL locally. Here, you will set up your password.

- Navigate to the project directory

- Connect to MySQL from your terminal using `mysql -u root -p`. You will be prompted to enter your password.

- Once you have connected, run 'CREATE DATABASE database_name;' to create your database

- To check if you correctly created a database, run `SHOW DATABASES;`

#### Populate your local database

- Run `USE (database_name);` to acces your database

- Run the provided sql file CS405GDatabaseScript with `SOURCE CS405GDatabaseScript.py;`

#### Create config.py

- Next, create a file in the project directory entitled "config.py". Note that the file MUST be named this exactly or else it will not be covered by .gitignore and may be pushed to the GitHub.

- config.py should contain the following lines:

```
    host = "localhost"

    user = "root"

    password = (your password)

    database = (your database name)
```
#### Install requirements and run program
- Run requirements.txt with `pip install -r requirements.txt`

- Run `python gui.py` to start the program