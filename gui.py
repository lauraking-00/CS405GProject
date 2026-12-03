import tkinter as tk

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
def create_card(parent, title, description, row, column):

    #create a card frame
    card = tk.Frame(parent, bg=CARD)

    #position of the card in the grid
    card.grid(
        row=row,
        column=column,
        sticky="nsew",
        padx=8,
        pady=8
    )

    #cards title
    tk.Label(
        card,
        text=title,
        font=("Arial", 18, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w", padx=20, pady=(20, 5))

    #cards description
    tk.Label(
        card,
        text=description,
        font=("Arial", 12),
        bg=CARD,
        fg=SECONDARY
    ).pack(anchor="w", padx=20, pady=5)

    #the "manage" link
    manage = tk.Label(
        card,
        text="Manage →",
        font=("Arial", 12, "bold"),
        bg=CARD,
        fg=ACCENT,
        cursor="hand2"
    )
    #display the manage link
    manage.pack(anchor="w", padx=20, pady=(15, 20))

    manage.bind(
        "<Button-1>", #left mouse click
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
    ).pack(anchor="w", pady=20)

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


show_home()
window.mainloop()
