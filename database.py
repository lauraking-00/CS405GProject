import mysql.connector
import config
from sshtunnel import SSHTunnelForwarder

# The purpose of this file is to create Python functions corresponding 
# to SQL operations
# i.e. SELECT, INSERT, UPDATE, DELETE

# Connects to the database using the information
# provided in the config.py file
def connect_to_database():
    # Establish SSH tunnel onto univserity server
    tunnel = SSHTunnelForwarder(
        # 22 is the standard port for SSH
        (config.SSH_HOST, 22),
        ssh_username = config.SSH_USERNAME,
        ssh_password = config.SSH_PASSWORD,
        # 3306 is the standard port for MySQL
        remote_bind_address=(config.SQL_HOST, 3306)
    )

    tunnel.start()

    # Connect to MySQL database through tunnel
    database = mysql.connector.connect(
        host = "127.0.0.1", #local host
        port = tunnel.local_bind_port,
        user = config.SQL_USER,
        password = config.SQL_PASSWORD,
        database = config.SQL_DATABASE
    )
    return database, tunnel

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





# Functions used by the GUI
# Each function below opens its own connection, runs one operation,
# and closes the connection again, so the GUI never has to manage one.


# Python function that turns a MySQL value into text for the GUI table
# TIME columns come back from MySQL as timedelta objects and DATE columns
# as date objects, so they are converted to text such as 15:00:00
# value - any value returned by a SELECT
def clean_value(value):
    if value is None:
        return ""
    if hasattr(value, "total_seconds"):
        total = int(value.total_seconds())
        return f"{total // 3600:02d}:{(total % 3600) // 60:02d}:{total % 60:02d}"
    return str(value)


# Python function corresponding to running any SELECT statement
# This opens its own connection and returns every row found,
# with each value already converted to text by clean_value
def run_query(sql, params=()):
    db, tunnel = connect_to_database()
    try:
        cursor = db.cursor()
        cursor.execute(sql, params)
        return [tuple(clean_value(v) for v in row) for row in cursor.fetchall()]
    finally:
        db.close()


# Python function that turns a MySQL error into a message a user can understand
def explain_error(error):
    code = getattr(error, "errno", None)
    message = getattr(error, "msg", None) or str(error)

    if code == 1062:
        return "That record already exists."
    if code == 1452:
        return ("The student, faculty member, or club (for that year) "
                "does not exist. Add it first and check the year.")
    if code == 3819:
        return "Invalid value. Make sure the end time is after the start time."
    return message


# *****Student Management*******
# Python function corresponding to INSERT INTO Student VALUES (id, name, grade)
# Adds a new student to the database
def add_student(student_id, name, grade):
    db, tunnel = connect_to_database()
    try:
        insert(db, "Student", ["ID", "name", "grade"], [student_id, name, grade])
    finally:
        db.close()


# Python function corresponding to INSERT INTO Memberships VALUES (club, student, year)
# Allows a student to join a club for a specific year
def join_club(student_id, club_name, year):
    db, tunnel = connect_to_database()
    try:
        insert(db, "Memberships", ["club_name", "student_ID", "year"],
               [club_name, student_id, year])
    finally:
        db.close()


# Python function corresponding to SELECT FROM Student
# This will return every student, ordered by ID
def get_students():
    return run_query("SELECT ID, name, grade FROM Student ORDER BY ID")


# Python function corresponding to SELECT FROM Memberships WHERE student_ID = (id)
# This will return every club (and year) that a student is a member of
def get_student_memberships(student_id):
    return run_query(
        "SELECT club_name, year FROM Memberships "
        "WHERE student_ID = %s ORDER BY year, club_name",
        (student_id,))


# Python function corresponding to SELECT FROM Memberships JOIN Events
# This will return all meetings and events a student is expected to
# attend. A student attends the events of the clubs they were a member
# of in the year the event takes place.
def get_student_schedule(student_id, date=None):
    sql = ("SELECT e.name, e.date, e.start_time, e.end_time, e.Description "
           "FROM Memberships m "
           "JOIN Events e ON e.name = m.club_name AND YEAR(e.date) = m.year "
           "WHERE m.student_ID = %s")
    params = [student_id]
    if date:
        sql += " AND e.date = %s"
        params.append(date)
    sql += " ORDER BY e.date, e.start_time"
    return run_query(sql, params)



# *****Faculty Management*****
# Python function corresponding to INSERT INTO Faculty VALUES (id, name)
# Adds a new faculty member to the database
def add_faculty(faculty_id, name):
    db, tunnel = connect_to_database()
    try:
        insert(db, "Faculty", ["ID", "name"], [faculty_id, name])
    finally:
        db.close()


# Python function corresponding to INSERT INTO Clubs ... ON DUPLICATE KEY UPDATE
# Assigns a faculty advisor to a club for a specific year
# If the club already exists that year its advisor is replaced,
# otherwise the club is created for that year with this advisor
def assign_advisor(faculty_id, club_name, year):
    db, tunnel = connect_to_database()
    try:
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO Clubs (name, faculty_ID, year) VALUES (%s, %s, %s) "
            "ON DUPLICATE KEY UPDATE faculty_ID = VALUES(faculty_ID)",
            (club_name, faculty_id, year))
        db.commit()
    finally:
        db.close()


# Python function corresponding to SELECT FROM Faculty
# This will return every faculty member, ordered by ID
def get_faculty():
    return run_query("SELECT ID, name FROM Faculty ORDER BY ID")


# Python function corresponding to SELECT FROM Clubs WHERE faculty_ID = (id)
# This will return every club (and year) a faculty member advises
def get_faculty_clubs(faculty_id):
    return run_query(
        "SELECT name, year FROM Clubs "
        "WHERE faculty_ID = %s ORDER BY year, name",
        (faculty_id,))



# *****Club Management*****
# Python function corresponding to INSERT INTO Clubs VALUES (name, faculty, year)
# Creates a new club for a specific year, with its faculty advisor
# The faculty member must already exist
def create_club(club_name, faculty_id, year):
    db, tunnel = connect_to_database()
    try:
        insert(db, "Clubs", ["name", "faculty_ID", "year"],
               [club_name, faculty_id, year])
    finally:
        db.close()


# Python function corresponding to SELECT FROM Clubs
# This will return every club, ordered by year and name
def get_clubs():
    return run_query(
        "SELECT name, faculty_ID, year FROM Clubs ORDER BY year, name")


# Python function corresponding to SELECT FROM Memberships JOIN Student
# This will return every student who is a member of a club in a given year
def get_club_members(club_name, year):
    return run_query(
        "SELECT s.ID, s.name, s.grade "
        "FROM Memberships m JOIN Student s ON s.ID = m.student_ID "
        "WHERE m.club_name = %s AND m.year = %s ORDER BY s.name",
        (club_name, year))


# Python function corresponding to SELECT FROM Clubs JOIN Faculty
# This will return every club along with its faculty advisor
def get_clubs_and_advisors(year=None):
    sql = ("SELECT c.name, c.year, f.ID, f.name "
           "FROM Clubs c JOIN Faculty f ON f.ID = c.faculty_ID")
    params = []
    if year:
        sql += " WHERE c.year = %s"
        params.append(year)
    sql += " ORDER BY c.year, c.name"
    return run_query(sql, params)


# Python function corresponding to SELECT FROM Events WHERE name = (club)
# This will return all meetings and events for a club
def get_club_events(club_name, year=None):
    sql = ("SELECT name, date, start_time, end_time, Description "
           "FROM Events WHERE name = %s")
    params = [club_name]
    if year:
        sql += " AND YEAR(date) = %s"
        params.append(year)
    sql += " ORDER BY date, start_time"
    return run_query(sql, params)



# *****Scheduling Management*****
# Python function corresponding to INSERT INTO Events and then
# INSERT INTO Meetings or FieldTripEvents
# Schedules a club meeting or field trip
# The Events row and its Meetings / FieldTripEvents row are inserted in a
# single transaction. If a trigger rejects either one (overlapping club
# events or a double-booked classroom) everything is rolled back, so no
# half-created event is left behind.
def schedule_event(club_name, date, start_time, end_time, description,
                   event_type, place):
    year = int(date[:4])

    db, tunnel = connect_to_database()
    try:
        cursor = db.cursor()

        # Events only link to a club by name, so the database cannot tell
        # whether the club exists in this particular year. Check it here.
        cursor.execute("SELECT 1 FROM Clubs WHERE name = %s AND year = %s",
                       (club_name, year))
        if cursor.fetchone() is None:
            raise ValueError(f"{club_name} has no club record for {year}. "
                             "Create the club for that year first.")

        cursor.execute(
            "INSERT INTO Events (name, date, start_time, end_time, Description) "
            "VALUES (%s, %s, %s, %s, %s)",
            (club_name, date, start_time, end_time, description))

        if event_type == "Meeting":
            # Meetings store only the room, e.g. "101" (the
            # ClassroomReservations view adds the "Classroom " prefix)
            room = place.strip()
            if room.lower().startswith("classroom "):
                room = room[len("classroom "):].strip()
            cursor.execute(
                "INSERT INTO Meetings (name, date, start_time, classroom) "
                "VALUES (%s, %s, %s, %s)",
                (club_name, date, start_time, room))
        else:
            cursor.execute(
                "INSERT INTO FieldTripEvents (name, date, start_time, location) "
                "VALUES (%s, %s, %s, %s)",
                (club_name, date, start_time, place.strip()))

        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


# Python function corresponding to SELECT FROM Events
# This will return every meeting and event, ordered by date and time
def get_all_events():
    return run_query(
        "SELECT name, date, start_time, end_time, Description "
        "FROM Events ORDER BY date, start_time")


# Python function corresponding to SELECT FROM Events WHERE date = (date)
# This will return every meeting and event on a specific date
def get_events_by_date(date):
    return run_query(
        "SELECT name, date, start_time, end_time, Description "
        "FROM Events WHERE date = %s ORDER BY start_time",
        (date,))


# Python function corresponding to SELECT FROM ClassroomReservations
# This will return every classroom reservation from meetings and
# field trips that take place in a classroom
def get_classroom_reservations():
    return run_query(
        "SELECT name, date, start_time, classroom "
        "FROM ClassroomReservations ORDER BY date, start_time, classroom")



