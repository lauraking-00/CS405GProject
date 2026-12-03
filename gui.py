import tkinter as tk

window = tk.Tk()

window.title("Database Application")
window.geometry("1920x1080")

# Create three frames
# Frames only take up as much space as the content within them,
# so until more content is added, these frames will take up minimal 
# space in the window
query_data_frame = tk.Frame(window)
query_data_frame.grid(row=0, column = 0)
view_data_frame = tk.Frame(window)
view_data_frame.grid(row = 0, column = 1)

# Create widgets inside the query data frame
query_header = tk.Label(query_data_frame, text = "Query Data")
query_header.pack()

# Create a simple "query database" form


# Create widgets inside the view data frame
view_header = tk.Label(view_data_frame, text = "View Data")
view_header.pack()

window.mainloop()
