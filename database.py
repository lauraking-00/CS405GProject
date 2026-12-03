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



# Helpers used by the GUI
# Each function below opens its own connection, runs one operation,
# and closes the connection again, so the GUI never has to manage one.


# Turns MySQL values into text the GUI table can display
# (TIME columns come back as timedelta, DATE columns as date objects)
def clean_value(value):
    if value is None:
        return ""
    if hasattr(value, "total_seconds"):
        total = int(value.total_seconds())
        return f"{total // 3600:02d}:{(total % 3600) // 60:02d}:{total % 60:02d}"
    return str(value)


# Runs a SELECT and returns a list of rows (each row is a tuple of text)
def run_query(sql, params=()):
    db = connect_to_database()
    try:
        cursor = db.cursor()
        cursor.execute(sql, params)
        return [tuple(clean_value(v) for v in row) for row in cursor.fetchall()]
    finally:
        db.close()


# Turns a MySQL error into a message a user can understand.
# Errors raised by the triggers (SIGNAL SQLSTATE '45000') already
# have readable messages, so those are passed through unchanged.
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



# Student Management

# 1. Add Student
def add_student(student_id, name, grade):
    db = connect_to_database()
    try:
        insert(db, "Student", ["ID", "name", "grade"], [student_id, name, grade])
    finally:
        db.close()


# 1a. Join a Club
def join_club(student_id, club_name, year):
    db = connect_to_database()
    try:
        insert(db, "Memberships", ["club_name", "student_ID", "year"],
               [club_name, student_id, year])
    finally:
        db.close()


# View Students
def get_students():
    return run_query("SELECT ID, name, grade FROM Student ORDER BY ID")


# View Student Memberships
def get_student_memberships(student_id):
    return run_query(
        "SELECT club_name, year FROM Memberships "
        "WHERE student_ID = %s ORDER BY year, club_name",
        (student_id,))


# 1b. View all meetings and events a student is expected to attend
# on a specific date (date = None returns every date)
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




# Faculty Management

# Add Faculty
def add_faculty(faculty_id, name):
    db = connect_to_database()
    try:
        insert(db, "Faculty", ["ID", "name"], [faculty_id, name])
    finally:
        db.close()


# 2a. Assign a faculty advisor to a club for a specific year.
# If the club already exists that year its advisor is replaced,
# otherwise the club is created for that year with this advisor.
def assign_advisor(faculty_id, club_name, year):
    db = connect_to_database()
    try:
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO Clubs (name, faculty_ID, year) VALUES (%s, %s, %s) "
            "ON DUPLICATE KEY UPDATE faculty_ID = VALUES(faculty_ID)",
            (club_name, faculty_id, year))
        db.commit()
    finally:
        db.close()


# View Faculty
def get_faculty():
    return run_query("SELECT ID, name FROM Faculty ORDER BY ID")


# View Faculty Clubs
def get_faculty_clubs(faculty_id):
    return run_query(
        "SELECT name, year FROM Clubs "
        "WHERE faculty_ID = %s ORDER BY year, name",
        (faculty_id,))





# Club Management

# 3a. Create a new club
def create_club(club_name, faculty_id, year):
    db = connect_to_database()
    try:
        insert(db, "Clubs", ["name", "faculty_ID", "year"],
               [club_name, faculty_id, year])
    finally:
        db.close()


# View Clubs
def get_clubs():
    return run_query(
        "SELECT name, faculty_ID, year FROM Clubs ORDER BY year, name")


# 3b. View all student members of a club (for a given year)
def get_club_members(club_name, year):
    return run_query(
        "SELECT s.ID, s.name, s.grade "
        "FROM Memberships m JOIN Student s ON s.ID = m.student_ID "
        "WHERE m.club_name = %s AND m.year = %s ORDER BY s.name",
        (club_name, year))


# 3c. View all clubs and their faculty advisors (year = None returns all years)
def get_clubs_and_advisors(year=None):
    sql = ("SELECT c.name, c.year, f.ID, f.name "
           "FROM Clubs c JOIN Faculty f ON f.ID = c.faculty_ID")
    params = []
    if year:
        sql += " WHERE c.year = %s"
        params.append(year)
    sql += " ORDER BY c.year, c.name"
    return run_query(sql, params)


# 3e. View all meetings and events for a club (year = None returns all years)
def get_club_events(club_name, year=None):
    sql = ("SELECT name, date, start_time, end_time, Description "
           "FROM Events WHERE name = %s")
    params = [club_name]
    if year:
        sql += " AND YEAR(date) = %s"
        params.append(year)
    sql += " ORDER BY date, start_time"
    return run_query(sql, params)



# Scheduling Management

# 3d. Schedule a club meeting or field trip.
# The Events row and its Meetings / FieldTripEvents row are inserted in a
# single transaction. If a trigger rejects either one (overlapping club
# events or a double-booked classroom) everything is rolled back, so no
# half-created event is left behind.
def schedule_event(club_name, date, start_time, end_time, description,
                   event_type, place):
    year = int(date[:4])

    db = connect_to_database()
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


# View All Events
def get_all_events():
    return run_query(
        "SELECT name, date, start_time, end_time, Description "
        "FROM Events ORDER BY date, start_time")


# View Events by Date
def get_events_by_date(date):
    return run_query(
        "SELECT name, date, start_time, end_time, Description "
        "FROM Events WHERE date = %s ORDER BY start_time",
        (date,))


# View Classroom Reservations
def get_classroom_reservations():
    return run_query(
        "SELECT name, date, start_time, classroom "
        "FROM ClassroomReservations ORDER BY date, start_time, classroom")
