import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3


class LoginWindow:
    def __init__(self, open_main_menu, open_registration_form):
        self.open_main_menu = open_main_menu
        self.open_registration_form = open_registration_form

        self.root = tk.Tk()
        self.root.title("EVOTE MO NA - Government System")
        self.root.configure(bg="#3477db")
        self.WINDOW_WIDTH = 400
        self.WINDOW_HEIGHT = 600
        self.setup_window()
        self.create_widgets()
        self.root.mainloop()

    def setup_window(self):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (self.WINDOW_WIDTH // 2)
        y = (screen_height // 2) - (self.WINDOW_HEIGHT // 2)
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x}+{y}")
        self.root.resizable(False, False)

        try:
            bg_image = Image.open("background.png")
            bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.root, image=bg_photo)
            bg_label.image = bg_photo
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background failed to load:", e)

    def create_widgets(self):
        header = tk.Frame(self.root, bg="white")
        header.pack(pady=20)

        logo_text_frame = tk.Frame(header, bg="white")
        logo_text_frame.pack()

        try:
            logo_image = Image.open("logo.png").resize((90, 90))
            logo_photo = ImageTk.PhotoImage(logo_image)
            logo_label = tk.Label(logo_text_frame, image=logo_photo, bg="white")
            logo_label.image = logo_photo
            logo_label.pack(side="left", padx=10)
        except Exception as e:
            print("Logo failed to load:", e)

        text_frame = tk.Frame(logo_text_frame, bg="white")
        text_frame.pack(side="left")

        tk.Label(text_frame, text="EVOTE\nMO NA", font=("Arial", 20, "bold"), fg="white", bg="#3477db").pack()
        tk.Label(text_frame, text="GOVERNMENT SYSTEM", font=("Arial", 10), bg="white").pack()

        frame = tk.Frame(self.root, bg="white", height=600)
        frame.pack(pady=10)
        frame.pack_propagate(False)

        user_info_frame = tk.LabelFrame(frame, text="Voter's Login", font=('Arial', 14, 'bold'))
        user_info_frame.grid(row=0, column=0, padx=10, pady=10)

        tk.Label(user_info_frame, text="ID TYPE", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5)

        self.option_var = tk.StringVar()
        option_menu = ttk.Combobox(user_info_frame, textvariable=self.option_var,
                                   values=["Voter's ID", "PhilSys ID"], state="readonly", font=("Arial", 12))
        option_menu.grid(row=1, column=0, padx=10, pady=5)
        option_menu.set("Voter's ID")

        tk.Label(user_info_frame, text="ID Number", font=("Arial", 12, "bold")).grid(row=2, column=0, pady=5)
        self.idnumber_entry = ttk.Entry(user_info_frame, width=30, font=("Arial", 12))
        self.idnumber_entry.grid(row=3, column=0, padx=10, pady=5)

        tk.Label(user_info_frame, text="Password", font=("Arial", 12, "bold")).grid(row=4, column=0, pady=5)
        self.password_entry = ttk.Entry(user_info_frame, width=30, show="*", font=("Arial", 12))
        self.password_entry.grid(row=5, column=0, padx=10, pady=5)

        tk.Button(user_info_frame, text="Login", font=("Arial", 12, "bold"),
                  bg="#3477db", fg="white", padx=20, pady=5, command=self.login).grid(row=6, column=0, pady=10)

        tk.Button(user_info_frame, text="Register", font=("Arial", 12, "bold"),
                  bg="#3477db", fg="white", padx=20, pady=5, command=self.open_registration).grid(row=7, column=0, pady=5)

        footer = tk.Frame(self.root, bg="white")
        footer.pack(side="bottom", pady=20)
        tk.Label(footer, text="CMPE - 103 (Object Oriented Programming)", font=("Arial", 9), bg="white").pack()
        tk.Label(footer, text="The Last Project - Voting System", font=("Arial", 9), bg="white").pack()

    def login(self):
        idnumber = self.idnumber_entry.get()
        password = self.password_entry.get()
        id_type = self.option_var.get()

        if not idnumber or not password or not id_type:
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return

        try:
            conn = sqlite3.connect("votingsystem.db")
            cursor = conn.cursor()
            cursor.execute("SELECT password, firstname FROM Registration_Data WHERE id=? AND idnumber=?", (id_type, idnumber))
            result = cursor.fetchone()

            if result:
                stored_password, firstname = result
                if password == stored_password:
                    messagebox.showinfo("Login Success", "Login Successful!")
                    self.root.destroy()
                    self.open_main_menu(firstname)
                else:
                    messagebox.showerror("Login Failed", "Incorrect Password.")
            else:
                messagebox.showerror("Login Failed", "ID Type or ID Number not found.")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            conn.close()

    def open_registration(self):
        self.root.destroy()
        self.open_registration_form()