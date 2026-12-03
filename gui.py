import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

import mysql.connector
import database

#all used colors
BG = "#133E4C"
CARD = "#203039"
ACCENT = "#77D5DF"
TEXT = "#E2F2F5"
SECONDARY = "#A9C4CE"

#text box colors (used by every text box and dropdown)
ENTRY_BG = "#E2F2F5"
ENTRY_TEXT = "#133E4C"

#creates a window 
window = tk.Tk()
window.title("After-School Club Management System")
window.geometry("1000x650")
window.configure(bg=BG)

#text box with the same look everywhere.
#It sits inside a light frame with an outline, so the box is always
#visible, even on computers that do not draw an empty text box until
#it is clicked. It is used exactly like a normal tk.Entry
#(pack, grid, get, insert, delete).
class create_entry(tk.Entry):

    def __init__(self, parent):

        #the light frame with the outline
        self.holder = tk.Frame(
            parent,
            bg=ENTRY_BG,
            highlightthickness=1,
            highlightbackground=SECONDARY,
            highlightcolor=ACCENT
        )

        super().__init__(
            self.holder,
            font=("Arial", 12),
            bg=ENTRY_BG,
            fg=ENTRY_TEXT,
            insertbackground=ENTRY_TEXT,
            relief="flat",
            bd=0,
            highlightthickness=0
        )

        #outline turns cyan while typing
        self.bind("<FocusIn>", lambda e: self.holder.config(highlightbackground=ACCENT))
        self.bind("<FocusOut>", lambda e: self.holder.config(highlightbackground=SECONDARY))

    #the frame is what gets placed on the page; ipady is applied to the text box inside
    def pack(self, **options):
        ipady = options.pop("ipady", 0)
        tk.Entry.pack(self, fill="both", expand=True, padx=3, ipady=ipady)
        self.holder.pack(**options)

    def grid(self, **options):
        ipady = options.pop("ipady", 0)
        tk.Entry.pack(self, fill="both", expand=True, padx=3, ipady=ipady)
        self.holder.grid(**options)


#dropdown boxes (ttk) need a style to match the text boxes
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TCombobox",
    fieldbackground=ENTRY_BG,
    background=ENTRY_BG,
    foreground=ENTRY_TEXT,
    arrowcolor=ENTRY_TEXT,
    bordercolor=SECONDARY,
    lightcolor=ENTRY_BG,
    darkcolor=ENTRY_BG,
    selectbackground=ENTRY_BG,
    selectforeground=ENTRY_TEXT
)
style.map(
    "TCombobox",
    fieldbackground=[("readonly", ENTRY_BG)],
    foreground=[("readonly", ENTRY_TEXT)],
    selectbackground=[("readonly", ENTRY_BG)],
    selectforeground=[("readonly", ENTRY_TEXT)]
)

#colors for the list that opens under a dropdown
window.option_add("*TCombobox*Listbox.background", ENTRY_BG)
window.option_add("*TCombobox*Listbox.foreground", ENTRY_TEXT)
window.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
window.option_add("*TCombobox*Listbox.selectForeground", ENTRY_TEXT)

#footer
tk.Label(
    window,
    text="CS405G | University of Kentucky",
    font=("Arial", 10),
    bg=CARD,
    fg=SECONDARY, #text
    pady=12
).pack(side="bottom", fill="x")

# Main content
content = tk.Frame(window, bg=BG) #"div" in python tkinter 
content.pack(fill="both", expand=True, padx=50, pady=40)


#clears the old page before displaying a new one.
def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


#create management card
def create_card(parent, title, description, row, column):

    #create a card frame
    card = tk.Frame(parent, bg=CARD, cursor="hand2")

    #position of the card in the grid
    card.grid(
        row=row,
        column=column,
        sticky="nsew",
        padx=8,
        pady=8
    )

    #cards title
    title_label = tk.Label(
        card,
        text=title,
        font=("Arial", 18, "bold"),
        bg=CARD,
        fg=TEXT,
        cursor="hand2"
    )
    title_label.pack(padx=20, pady=(20, 5))

    #cards description
    description_label = tk.Label(
        card,
        text=description,
        font=("Arial", 12),
        bg=CARD,
        fg=SECONDARY,
        cursor="hand2"
    )
    description_label.pack(padx=20, pady=5)

    #make the entire card clickable
    for widget in (card, title_label, description_label):
        widget.bind(
            "<Button-1>",
            lambda event: show_management(title)
        )


#homepage
def show_home():
    clear_content()

    tk.Label(
        content,
        text="Welcome!",
        font=("Arial", 40, "bold"),
        bg=BG,
        fg=ACCENT
    ).pack(anchor="w")

    tk.Label(
        content,
        text="After-School Club Management System",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", pady=5)

    tk.Label(
        content,
        text="Manage your school's clubs, members, and activities.",
        font=("Arial", 13),
        bg=BG,
        fg=SECONDARY
    ).pack(anchor="w", pady=(5, 30))

    #divider
    tk.Frame(
        content,
        bg="#345C67",
        height=1
    ).pack(fill="x")

    #management center
    tk.Label(
        content,
        text="Management Center",
        font=("Arial", 23, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="center", pady=20)

    cards = tk.Frame(content, bg=BG)
    cards.pack(fill="x")

    cards.columnconfigure(0, weight=1)
    cards.columnconfigure(1, weight=1)

    create_card(
        cards,
        "Student Management",
        "Club memberships and student schedules",
        0, 0
    )

    create_card(
        cards,
        "Faculty Management",
        "Faculty and club advisor assignments",
        0, 1
    )

    create_card(
        cards,
        "Club Management",
        "Create clubs and view members",
        1, 0
    )

    create_card(
        cards,
        "Scheduling Management",
        "Manage meetings and events",
        1, 1
    )


#operations for each management page
operations = {

  "Student Management": [
    "Add Student",
    "View Students",
    "Join a Club",
    "View Student Memberships",
    "View Student Schedule"
  ],

  "Faculty Management": [
    "Add Faculty",
    "View Faculty",
    "Assign Faculty Advisor",
    "View Faculty Clubs"
  ],

  "Club Management": [
    "Create Club",
    "View Clubs",
    "View Club Members",
    "View Clubs and Advisors",
    "View Club Events"
  ],

  "Scheduling Management": [
    "Schedule Event",
    "View All Events",
    "View Events by Date",
    "View Classroom Reservations"
  ]
}

#management page
def show_management(title):
  clear_content()

  #back to home button
  back = tk.Label(
    content,
    text="← Back to Home",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=ACCENT,
    cursor="hand2"
  )

  back.pack(anchor="w", pady=(0, 25))
  back.bind("<Button-1>", lambda event: show_home())

  #page title
  tk.Label(
    content,
    text=title,
    font=("Arial", 30, "bold"),
    bg=BG,
    fg=ACCENT
  ).pack(anchor="w")

  tk.Label(
    content,
    text="Select an operation below.",
    font=("Arial", 13),
    bg=BG,
    fg=SECONDARY
  ).pack(anchor="w", pady=10)

  #frame to hold operation cards
  operation_frame = tk.Frame(content, bg=BG)
  operation_frame.pack(fill="both", expand=True, pady=10)

  operation_frame.columnconfigure(0, weight=1)
  operation_frame.columnconfigure(1, weight=1)

  #create a card for each operation
  for index, operation in enumerate(operations[title]):

    row = index // 2
    column = index % 2

    card = tk.Frame(operation_frame, bg=CARD, cursor="hand2")

    card.grid(
      row=row,
      column=column,
      sticky="nsew",
      padx=8,
      pady=8
    )

    #operation name
    operation_label = tk.Label(
      card,
      text=operation,
      font=("Arial", 15, "bold"),
      bg=CARD,
      fg=TEXT,
      cursor="hand2",
      justify="center"
    )
    operation_label.pack(padx=15, pady=(15, 15))

    #make the entire operation card clickable
    for widget in (card, operation_label):
      widget.bind(
        "<Button-1>",
        lambda event, op=operation: show_operation(op)
      )



# Find which management category an operation belongs to
def get_category(operation):
    for category, items in operations.items():
        if operation in items:
            return category


# ----------------------------------------------------------------------
# Input checking and database error handling
# ----------------------------------------------------------------------

# Converts a text box value to a whole number
def to_int(value, field):
    try:
        return int(value.strip())
    except ValueError:
        raise ValueError(field + " must be a whole number.")


# Checks a date typed as YYYY-MM-DD
def to_date(value, field="Date"):
    try:
        datetime.strptime(value.strip(), "%Y-%m-%d")
        return value.strip()
    except ValueError:
        raise ValueError(field + " must look like YYYY-MM-DD (e.g. 2026-03-15).")


# Checks a time typed as HH:MM:SS (HH:MM is also accepted)
def to_time(value, field):
    value = value.strip()
    for time_format in ("%H:%M:%S", "%H:%M"):
        try:
            parsed = datetime.strptime(value, time_format)
            return parsed.strftime("%H:%M:%S")
        except ValueError:
            pass
    raise ValueError(field + " must look like HH:MM:SS (e.g. 15:30:00).")


# Runs a database action and shows a friendly message if it fails.
# Returns True when the action worked.
def run_database_action(action):
    try:
        action()
        return True

    except ValueError as error:
        messagebox.showerror("Invalid Input", str(error))

    except mysql.connector.Error as error:
        messagebox.showerror("Database Error", database.explain_error(error))

    return False


# Creates a consistent page heading and back button
def create_page_header(operation):
    category = get_category(operation)

    back = tk.Label(
        content,
        text="← Back to Management",
        font=("Arial", 12, "bold"),
        bg=BG,
        fg=ACCENT,
        cursor="hand2"
    )
    back.pack(anchor="w", pady=(0, 25))
    back.bind(
        "<Button-1>",
        lambda event: show_management(category)
    )

    tk.Label(
        content,
        text=operation,
        font=("Arial", 30, "bold"),
        bg=BG,
        fg=ACCENT
    ).pack(anchor="w")

    tk.Label(
        content,
        text="Enter information or view records below.",
        font=("Arial", 13),
        bg=BG,
        fg=SECONDARY
    ).pack(anchor="w", pady=10)


# Creates a form page
def show_form_page(operation, fields):

    clear_content()
    create_page_header(operation)

    form = tk.Frame(content, bg=CARD)
    form.pack(fill="x", padx=5, pady=20)

    entries = {}

    for field in fields:

        tk.Label(
            form,
            text=field,
            font=("Arial", 12, "bold"),
            bg=CARD,
            fg=TEXT
        ).pack(anchor="w", padx=20, pady=(15, 5))

        entry = create_entry(form)
        entry.pack(fill="x", padx=20, ipady=8)

        entries[field] = entry

    def submit_form():
        # Check that all fields have been filled in
        for field, entry in entries.items():
            if not entry.get().strip():
                messagebox.showerror(
                    "Missing Information",
                    "Please enter: " + field
                )
                return

        # Read what was typed, then send it to the database
        values = {field: entry.get().strip() for field, entry in entries.items()}

        if run_database_action(lambda: form_actions[operation](values)):
            messagebox.showinfo("Success", form_success[operation])

            # Clear the input fields
            for entry in entries.values():
                entry.delete(0, tk.END)

    tk.Button(
        form,
        text=operation,
        font=("Arial", 12, "bold"),
        bg=ACCENT,
        fg=BG,
        relief="flat",
        cursor="hand2",
        command=submit_form
    ).pack(anchor="w", padx=20, pady=20)

    window.update_idletasks()


# Creates a page for searching and displaying records
def show_table_page(operation, columns, search_fields=None, optional_fields=()):

    clear_content()
    create_page_header(operation)

    # Search section, when needed
    search_entries = {}

    if search_fields:

        search_frame = tk.Frame(content, bg=CARD)
        search_frame.pack(fill="x", padx=5, pady=15)

        # One column per search box, with the Search button at the end
        for column in range(len(search_fields)):
            search_frame.columnconfigure(column, weight=1)

        for column, field in enumerate(search_fields):

            # Optional search boxes are labeled so the user knows
            label_text = field + " (optional)" if field in optional_fields else field

            tk.Label(
                search_frame,
                text=label_text,
                font=("Arial", 11, "bold"),
                bg=CARD,
                fg=TEXT
            ).grid(row=0, column=column, sticky="w", padx=15, pady=(12, 4))

            entry = create_entry(search_frame)
            entry.grid(row=1, column=column, sticky="ew", padx=15, pady=(0, 15), ipady=7)

            search_entries[field] = entry

    # Results section
    results_frame = tk.Frame(content, bg=CARD)
    results_frame.pack(fill="both", expand=True, padx=5, pady=10)

    tk.Label(
        results_frame,
        text="Results",
        font=("Arial", 14, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", padx=15, pady=12)

    # Table
    table_frame = tk.Frame(results_frame, bg=CARD)
    table_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(column, text=column)

        # Long text columns get more room
        if column in ("Description", "Classroom / Location"):
            table.column(column, width=260, anchor="center")
        else:
            table.column(column, width=120, anchor="center")

    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    table.pack(side="left", fill="both", expand=True)

    # Gets the rows from the database and shows them in the table
    def load_results():

        # Read the search boxes
        values = {field: entry.get().strip() for field, entry in search_entries.items()}

        # Check that every required search box has been filled in
        for field in search_fields or []:
            if field not in optional_fields and not values[field]:
                messagebox.showerror(
                    "Missing Information",
                    "Please enter: " + field
                )
                return

        rows = []

        def fetch():
            rows.extend(table_queries[operation](values))

        if not run_database_action(fetch):
            return

        # Replace the old rows with the new ones
        table.delete(*table.get_children())

        for row in rows:
            table.insert("", "end", values=row)

        if not rows and search_fields:
            messagebox.showinfo("No Results", "No records were found.")

    if search_fields:
        tk.Button(
            search_frame,
            text="Search",
            font=("Arial", 11, "bold"),
            bg=ACCENT,
            fg=BG,
            relief="flat",
            cursor="hand2",
            command=load_results
        ).grid(row=1, column=len(search_fields), sticky="s", padx=(0, 15), pady=(0, 15), ipadx=10, ipady=4)

    else:
        # Pages with no search boxes show everything right away
        load_results()


# Forms for adding or creating records
form_pages = {

    "Add Student": [
        "Student ID",
        "Student Name",
        "Grade"
    ],

    "Add Faculty": [
        "Faculty ID",
        "Faculty Name"
    ],

    "Join a Club": [
        "Student ID",
        "Club Name",
        "Year"
    ],

    "Assign Faculty Advisor": [
        "Faculty ID",
        "Club Name",
        "Year"
    ],

    "Create Club": [
        "Club Name",
        "Faculty ID",
        "Year"
    ]
}

# What each form does when it is submitted
# (values is a dictionary of the text typed in each box)
form_actions = {

    "Add Student": lambda v: database.add_student(
        to_int(v["Student ID"], "Student ID"),
        v["Student Name"],
        to_int(v["Grade"], "Grade")
    ),

    "Add Faculty": lambda v: database.add_faculty(
        to_int(v["Faculty ID"], "Faculty ID"),
        v["Faculty Name"]
    ),

    "Join a Club": lambda v: database.join_club(
        to_int(v["Student ID"], "Student ID"),
        v["Club Name"],
        to_int(v["Year"], "Year")
    ),

    "Assign Faculty Advisor": lambda v: database.assign_advisor(
        to_int(v["Faculty ID"], "Faculty ID"),
        v["Club Name"],
        to_int(v["Year"], "Year")
    ),

    "Create Club": lambda v: database.create_club(
        v["Club Name"],
        to_int(v["Faculty ID"], "Faculty ID"),
        to_int(v["Year"], "Year")
    )
}

# Message shown after each form succeeds
form_success = {
    "Add Student": "Student added successfully!",
    "Add Faculty": "Faculty member added successfully!",
    "Join a Club": "Student joined the club successfully!",
    "Assign Faculty Advisor": "Faculty advisor assigned successfully!",
    "Create Club": "Club created successfully!"
}


# Pages that display database records
table_pages = {

    "View Students": {
        "columns": ["Student ID", "Name", "Grade"]
    },

    "View Student Memberships": {
        "columns": ["Club Name", "Year"],
        "search": ["Student ID"]
    },

    "View Student Schedule": {
        "columns": [
            "Event Name",
            "Date",
            "Start Time",
            "End Time",
            "Description"
        ],
        "search": ["Student ID", "Date (YYYY-MM-DD)"],
        "optional": ["Date (YYYY-MM-DD)"]
    },

    "View Faculty": {
        "columns": ["Faculty ID", "Name"]
    },

    "View Faculty Clubs": {
        "columns": ["Club Name", "Year"],
        "search": ["Faculty ID"]
    },

    "View Clubs": {
        "columns": ["Club Name", "Faculty ID", "Year"]
    },

    "View Club Members": {
        "columns": ["Student ID", "Student Name", "Grade"],
        "search": ["Club Name", "Year"]
    },

    "View Clubs and Advisors": {
        "columns": ["Club Name", "Year", "Faculty ID", "Faculty Name"],
        "search": ["Year"],
        "optional": ["Year"]
    },

    "View Club Events": {
        "columns": [
            "Event Name",
            "Date",
            "Start Time",
            "End Time",
            "Description"
        ],
        "search": ["Club Name", "Year"],
        "optional": ["Year"]
    },

    "View All Events": {
        "columns": [
            "Club Name",
            "Date",
            "Start Time",
            "End Time",
            "Description"
        ]
    },

    "View Events by Date": {
        "columns": [
            "Club Name",
            "Date",
            "Start Time",
            "End Time",
            "Description"
        ],
        "search": ["Date (YYYY-MM-DD)"]
    },

    "View Classroom Reservations": {
        "columns": [
            "Event Name",
            "Date",
            "Start Time",
            "Classroom / Location"
        ]
    }
}

# Which database function fills each table page
# (v is a dictionary of the text typed in each search box)
table_queries = {

    "View Students": lambda v: database.get_students(),

    "View Student Memberships": lambda v: database.get_student_memberships(
        to_int(v["Student ID"], "Student ID")
    ),

    "View Student Schedule": lambda v: database.get_student_schedule(
        to_int(v["Student ID"], "Student ID"),
        to_date(v["Date (YYYY-MM-DD)"]) if v["Date (YYYY-MM-DD)"] else None
    ),

    "View Faculty": lambda v: database.get_faculty(),

    "View Faculty Clubs": lambda v: database.get_faculty_clubs(
        to_int(v["Faculty ID"], "Faculty ID")
    ),

    "View Clubs": lambda v: database.get_clubs(),

    "View Club Members": lambda v: database.get_club_members(
        v["Club Name"],
        to_int(v["Year"], "Year")
    ),

    "View Clubs and Advisors": lambda v: database.get_clubs_and_advisors(
        to_int(v["Year"], "Year") if v["Year"] else None
    ),

    "View Club Events": lambda v: database.get_club_events(
        v["Club Name"],
        to_int(v["Year"], "Year") if v["Year"] else None
    ),

    "View All Events": lambda v: database.get_all_events(),

    "View Events by Date": lambda v: database.get_events_by_date(
        to_date(v["Date (YYYY-MM-DD)"])
    ),

    "View Classroom Reservations": lambda v: database.get_classroom_reservations()
}



def show_schedule_event():

    clear_content()
    create_page_header("Schedule Event")

    form = tk.Frame(content, bg=CARD)
    form.pack(fill="x", padx=5, pady=10)

    # Two columns so the whole form fits on the screen
    form.columnconfigure(0, weight=1, uniform="column")
    form.columnconfigure(1, weight=1, uniform="column")

    # Creates one labeled cell of the form at a grid position
    def create_cell(row, column):
        cell = tk.Frame(form, bg=CARD)
        cell.grid(row=row, column=column, sticky="nsew", padx=20, pady=(8, 2))
        return cell

    # Creates the label and text box for one field
    def create_field(row, column, field):
        cell = create_cell(row, column)

        label = tk.Label(
            cell,
            text=field,
            font=("Arial", 12, "bold"),
            bg=CARD,
            fg=TEXT
        )
        label.pack(anchor="w", pady=(0, 4))

        entry = create_entry(cell)
        entry.pack(fill="x", ipady=7)

        return label, entry

    entries = {}

    # Left column: when and which club
    for row, field in enumerate([
        "Club Name",
        "Date (YYYY-MM-DD)",
        "Start Time (HH:MM:SS)",
        "End Time (HH:MM:SS)"
    ]):
        entries[field] = create_field(row, 0, field)[1]

    # Right column: description, event type, and where it is
    entries["Description"] = create_field(0, 1, "Description")[1]

    # Event type
    type_cell = create_cell(1, 1)

    tk.Label(
        type_cell,
        text="Event Type",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", pady=(0, 4))

    event_type = ttk.Combobox(
        type_cell,
        values=["Meeting", "Field Trip"],
        state="readonly",
        font=("Arial", 12)
    )
    event_type.pack(fill="x", ipady=5)
    event_type.set("Meeting")

    # Additional information for the event type
    extra_label, extra_entry = create_field(2, 1, "Classroom")

    def update_event_field(event=None):

        if event_type.get() == "Meeting":
            extra_label.config(text="Classroom")
        else:
            extra_label.config(text="Location")

        extra_entry.delete(0, tk.END)

    event_type.bind("<<ComboboxSelected>>", update_event_field)

    def submit_event():

        for field, entry in entries.items():
            if not entry.get().strip():
                messagebox.showerror(
                    "Missing Information",
                    "Please enter: " + field
                )
                return

        if not event_type.get():
            messagebox.showerror("Error", "Select an event type.")
            return

        if not extra_entry.get().strip():
            messagebox.showerror(
                "Missing Information",
                "Please enter the " + extra_label.cget("text") + "."
            )
            return

        def schedule():
            date = to_date(entries["Date (YYYY-MM-DD)"].get())
            start_time = to_time(entries["Start Time (HH:MM:SS)"].get(), "Start time")
            end_time = to_time(entries["End Time (HH:MM:SS)"].get(), "End time")

            if end_time <= start_time:
                raise ValueError("End time must be after the start time.")

            database.schedule_event(
                entries["Club Name"].get().strip(),
                date,
                start_time,
                end_time,
                entries["Description"].get().strip(),
                event_type.get(),
                extra_entry.get().strip()
            )

        if run_database_action(schedule):
            messagebox.showinfo("Success", "Event scheduled successfully!")

            # Clear the input fields
            for entry in entries.values():
                entry.delete(0, tk.END)
            extra_entry.delete(0, tk.END)

    # Button sits in the last free slot of the right column
    button_cell = create_cell(3, 1)

    tk.Button(
        button_cell,
        text="Schedule Event",
        font=("Arial", 12, "bold"),
        bg=ACCENT,
        fg=BG,
        relief="flat",
        cursor="hand2",
        command=submit_event
    ).pack(anchor="w", pady=(18, 0), ipadx=6, ipady=2)


#operation page
# Displays the correct page for each operation
def show_operation(operation):

    # Special page for scheduling events
    if operation == "Schedule Event":
        show_schedule_event()
        return

    # Display a form page
    if operation in form_pages:
        show_form_page(operation, form_pages[operation])
        return

    # Display a results table page
    if operation in table_pages:

        page = table_pages[operation]

        show_table_page(
            operation,
            page["columns"],
            page.get("search"),
            page.get("optional", [])
        )
        return

show_home()
window.mainloop()




