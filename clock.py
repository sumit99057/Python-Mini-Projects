# import tkinter as tk
# from time import strftime

# def update_time():
#     # This gets the current time in 24-hour format
#     # Use %I for 12-hour format and %p for AM/PM

#     string = strftime('%H:%M:%S %p')
#     label.config(text=string)

#     # Call this fuction again after 1000ms (1 second)
#     label.after(1000, update_time)

# root = tk.Tk()

# # 1. Setup the main window
# # root = tk.Tk()
# root.title("MintWidget")

# # --- Applet Settings ---
# # 1. Window ki title bar aur buttons hatao (Clean look)
# root.overrideredirect(True) 

# # 2. Window ko hamesha sabse upar rakho
# root.attributes('-topmost', True)

# # 3. Transparency Settings (Linux specific)
# # Hum window ko transparent banate hain (0.0 full transparent, 1.0 solid)
# root.attributes('-alpha', 0.8) # Isse halki transparency aayegi

# # 4. Background aur Foreground colors
# # Mint Green text aur Dark background
# bg_color = '#2f343f'
# fg_color = '#43d300'

# root.config(bg=bg_color)

# label = tk.Label(
#     root, 
#     font=('ubuntu', 30, 'bold'), 
#     background='#2f343f', 
#     foreground='#43d300',
#     borderwidth=4,
#     relief="ridge"
# )

# label.pack(expand=True, fill='both')

# # Mouse se drag karne ke liye (Optional)
# def start_move(event):
#     root.x = event.x
#     root.y = event.y

# def stop_move(event):
#     deltax = event.x - root.x
#     deltay = event.y - root.y
#     root.geometry(f"+{root.winfo_x() + deltax}+{root.winfo_y() + deltay}")

# # Right click se close karne ke liye
# root.bind("<Button-3>", lambda e: root.destroy())
# label.bind("<ButtonPress-1>", start_move)
# label.bind("<B1-Motion>", stop_move)

# update_time()
# root.mainloop()


import tkinter as tk
from time import strftime

def update_time():
    string = strftime('%H:%M:%S %p')
    label.config(text=string)
    label.after(1000, update_time)

root = tk.Tk()

# 1. Window Borders hatao
root.overrideredirect(True)

# 2. Always on top
root.attributes('-topmost', True)

# 3. Transparency Settings (Linux specific)
# Hum window ko transparent banate hain (0.0 full transparent, 1.0 solid)
root.attributes('-alpha', 0.5) # Isse halki transparency aayegi

# 4. Background aur Foreground colors
# Mint Green text aur Dark background
bg_color = '#2f343f'
fg_color = '#43d300'

root.config(bg=bg_color)

label = tk.Label(
    root, 
    font=('ubuntu', 40, 'bold'), 
    background=bg_color, 
    foreground=fg_color
)
label.pack(padx=10, pady=10)

# Window ko move karne ke liye functions
def start_move(event):
    root.x = event.x
    root.y = event.y

def stop_move(event):
    x = root.winfo_x() + (event.x - root.x)
    y = root.winfo_y() + (event.y - root.y)
    root.geometry(f"+{x}+{y}")

# Bindings
label.bind("<ButtonPress-1>", start_move)
label.bind("<B1-Motion>", stop_move)
root.bind("<Button-3>", lambda e: root.destroy()) # Right click to close

update_time()
root.mainloop()