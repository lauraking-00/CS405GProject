# CS405GProject
Database for Middle School After School Activities

## How to run
Before running this program, you must complete the following:
- Run requirements.txt
- Populate your MySQL database
- Create a config.py file to connect to your MySQL Database
After you have completed these steps, you may run the program by navigating to the project directory and running `python gui.py`.
### Running requirements.txt
- Navigate to the project directory
- Run `pip install -r requirements.txt`
### Populating your MySQL Database
Before running the program, the user should populate their UK-provided MySQL database using the file named 'CS405GDatabaseScript.sql'. One method of doing this is as follows.
- If you are not connected to a university WIFI network, connect to your UK-provided VPN.
- Navigate to the project directory in a terminal
- Transfer the file 'CS405GDatabaseScript.sql' to your UK-provided MySQL server by running `scp "CS405GDatabaseScript.sql" (your linkblue)@rose.cs.uky.edu:~`
- SSH into the UK Multilab server and enter into your provided MySQL server
- Run `USE (your linkblue);` in MySQL to access your database
- Run `SOURCE CS405GDatabaseScript.sql;` to run the database file and populate the database 
### Creating config.py
To connect to the MySQL Database, you must also create a file in the project directory that stores authentication information. The steps to this are as follows:
- Navigate to the project directory
- Create a file entitled "config.py". The title must match this EXACTLY or it will not be covered by the .gitignore.
- config.py should contain the following lines:
```

    SSH_HOST = "rose.cs.uky.edu"

    SSH_USERNAME = (your UK linkblue)

    SSH_PASSWORD = (your UK linkblue password)

  

    SQL_HOST = "mysql.cs.uky.edu"

    SQL_USER = (your linkblue)

    SQL_PASSWORD = (your MySQL database password)

    SQL_DATABASE = (your linkblue)

```
