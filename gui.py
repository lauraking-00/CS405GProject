import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

#all used colors
BG = "#133E4C"
CARD = "#203039"
ACCENT = "#77D5DF"
TEXT = "#E2F2F5"
SECONDARY = "#A9C4CE"

#creates a window 
window = tk.Tk()
window.title("After-School Club Management System")
window.geometry("1000x650")
window.configure(bg=BG)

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


# Temporary button action until we connect the database
def not_connected_yet():
    messagebox.showinfo(
        "Database Connection",
        "This GUI is ready. We will connect this operation to MySQL next."
    )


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

        entry = tk.Entry(
          form,
          font=("Arial", 12),
          bg="#E2F2F5",
          fg="#133E4C",
          insertbackground="#133E4C",
          relief="flat",
          highlightthickness=1,
          highlightbackground=SECONDARY,
          highlightcolor=ACCENT
       )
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

        not_connected_yet()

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


# Creates a page for searching and displaying records
def show_table_page(operation, columns, search_fields=None):

    clear_content()
    create_page_header(operation)

    # Search section, when needed
    search_entries = {}

    if search_fields:

        search_frame = tk.Frame(content, bg=CARD)
        search_frame.pack(fill="x", padx=5, pady=15)

        for field in search_fields:

            tk.Label(
                search_frame,
                text=field,
                font=("Arial", 11, "bold"),
                bg=CARD,
                fg=TEXT
            ).pack(anchor="w", padx=15, pady=(12, 4))

            entry = tk.Entry(
                search_frame,
                font=("Arial", 12),
                bg=BG,
                fg=TEXT,
                insertbackground=TEXT,
                relief="flat"
            )
            entry.pack(fill="x", padx=15, ipady=7)

            search_entries[field] = entry

        tk.Button(
            search_frame,
            text="Search",
            font=("Arial", 11, "bold"),
            bg=ACCENT,
            fg=BG,
            relief="flat",
            cursor="hand2",
            command=not_connected_yet
        ).pack(anchor="w", padx=15, pady=15)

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
    table = ttk.Treeview(
        results_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=140, anchor="center")

    table.pack(fill="both", expand=True, padx=15, pady=(0, 15))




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
        "search": ["Student ID"]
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
        "columns": ["Club Name", "Year", "Faculty ID", "Faculty Name"]
    },

    "View Club Events": {
        "columns": [
            "Event Name",
            "Date",
            "Start Time",
            "End Time",
            "Description"
        ],
        "search": ["Club Name"]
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
        "search": ["Date"]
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



def show_schedule_event():

    clear_content()
    create_page_header("Schedule Event")

    form = tk.Frame(content, bg=CARD)
    form.pack(fill="x", padx=5, pady=20)

    # Common event information
    fields = [
        "Club Name",
        "Date (YYYY-MM-DD)",
        "Start Time (HH:MM:SS)",
        "End Time (HH:MM:SS)",
        "Description"
    ]

    entries = {}

    for field in fields:

        tk.Label(
            form,
            text=field,
            font=("Arial", 12, "bold"),
            bg=CARD,
            fg=TEXT
        ).pack(anchor="w", padx=20, pady=(12, 5))

        entry = tk.Entry(
            form,
            font=("Arial", 12),
            bg=BG,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat"
        )
        entry.pack(fill="x", padx=20, ipady=8)

        entries[field] = entry

    # Event type
    tk.Label(
        form,
        text="Event Type",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", padx=20, pady=(12, 5))

    event_type = ttk.Combobox(
        form,
        values=["Meeting", "Field Trip"],
        state="readonly",
        font=("Arial", 12)
    )
    event_type.pack(fill="x", padx=20, ipady=5)
    event_type.set("Meeting")

    # Additional information for the event type
    extra_label = tk.Label(
        form,
        text="Classroom",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=TEXT
    )
    extra_label.pack(anchor="w", padx=20, pady=(12, 5))

    extra_entry = tk.Entry(
        form,
        font=("Arial", 12),
        bg=BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )
    extra_entry.pack(fill="x", padx=20, ipady=8)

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

        not_connected_yet()

    tk.Button(
        form,
        text="Schedule Event",
        font=("Arial", 12, "bold"),
        bg=ACCENT,
        fg=BG,
        relief="flat",
        cursor="hand2",
        command=submit_event
    ).pack(anchor="w", padx=20, pady=20)


#setup student page
# Add Student page
def show_add_student():

    clear_content()

    # Back button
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
        lambda event: show_management("Student Management")
    )

    # Page title
    tk.Label(
        content,
        text="Add Student",
        font=("Arial", 30, "bold"),
        bg=BG,
        fg=ACCENT
    ).pack(anchor="w")

    tk.Label(
        content,
        text="Enter the student's information below.",
        font=("Arial", 13),
        bg=BG,
        fg=SECONDARY
    ).pack(anchor="w", pady=10)

    # Form card
    form = tk.Frame(content, bg=CARD)
    form.pack(fill="x", padx=5, pady=20)

    # Student ID
    tk.Label(
        form,
        text="Student ID",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", padx=20, pady=(20, 5))

    student_id_entry = tk.Entry(
        form,
        font=("Arial", 12),
        bg=BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )
    student_id_entry.pack(fill="x", padx=20, ipady=8)

    # Student Name
    tk.Label(
        form,
        text="Student Name",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", padx=20, pady=(15, 5))

    name_entry = tk.Entry(
        form,
        font=("Arial", 12),
        bg=BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )
    name_entry.pack(fill="x", padx=20, ipady=8)

    # Grade
    tk.Label(
        form,
        text="Grade",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", padx=20, pady=(15, 5))

    grade_entry = tk.Entry(
        form,
        font=("Arial", 12),
        bg=BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )
    grade_entry.pack(fill="x", padx=20, ipady=8)

    # Submit function
    def submit_student():

        student_id = student_id_entry.get().strip()
        name = name_entry.get().strip()
        grade = grade_entry.get().strip()

        # Check for empty fields
        if not student_id or not name or not grade:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        try:
            student_id = int(student_id)
            grade = int(grade)

            # Call database function
            database.add_student(student_id, name, grade)

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            # Clear the input fields
            student_id_entry.delete(0, tk.END)
            name_entry.delete(0, tk.END)
            grade_entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Student ID and grade must be numbers."
            )

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

    # Submit button
    tk.Button(
        form,
        text="Add Student",
        font=("Arial", 12, "bold"),
        bg=ACCENT,
        fg=BG,
        relief="flat",
        cursor="hand2",
        command=submit_student
    ).pack(anchor="w", padx=20, pady=20)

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
            page.get("search")
        )
        return

show_home()
window.mainloop()




