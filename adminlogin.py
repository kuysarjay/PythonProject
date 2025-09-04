# admin_login.py

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
from main import AdminMainMenu


class AdminLoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("EVOTE MO NA - Admin Login")
        self.root.configure(bg="#3477db")

        self.WINDOW_WIDTH = 400
        self.WINDOW_HEIGHT = 600

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (self.WINDOW_WIDTH // 2)
        y = (screen_height // 2) - (self.WINDOW_HEIGHT // 2)
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x}+{y}")
        self.root.resizable(False, False)

        self.create_admin_table()
        self.create_widgets()
        self.root.mainloop()

    def create_admin_table(self):
        conn = sqlite3.connect("admin.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS admin_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idnumber TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                firstname TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()

    def create_widgets(self):
        # Background
        try:
            bg_image = Image.open("background.png")
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.root, image=self.bg_photo)
            bg_label.image = self.bg_photo
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background failed to load:", e)

        # Header with logo and title
        header = tk.Frame(self.root, bg="white")
        header.pack(pady=20)

        logo_text_frame = tk.Frame(header, bg="white")
        logo_text_frame.pack()

        try:
            logo_image = Image.open("logo.png")
            logo_image = logo_image.resize((90, 90))
            self.logo_photo = ImageTk.PhotoImage(logo_image)
            logo_label = tk.Label(logo_text_frame, image=self.logo_photo, bg="white")
            logo_label.pack(side="left", padx=10)
        except Exception as e:
            print("Logo failed to load:", e)

        text_frame = tk.Frame(logo_text_frame, bg="white")
        text_frame.pack(side="left")

        tk.Label(text_frame, text="EVOTE\nMO NA", font=("Arial", 20, "bold"), fg="white", bg="#3477db").pack()
        tk.Label(text_frame, text="ADMINISTRATOR ACCESS", font=("Arial", 10), bg="white").pack()

        # Login form
        frame = tk.Frame(self.root, bg="white", height=600)
        frame.pack(pady=10)
        frame.pack_propagate(False)

        user_info_frame = tk.LabelFrame(frame, text="Admin Login", font=('Arial', 14, 'bold'))
        user_info_frame.grid(row=0, column=0, padx=10, pady=10)

        tk.Label(user_info_frame, text="Admin ID Number", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5)
        self.idnumber_entry = ttk.Entry(user_info_frame, width=30, font=("Arial", 12))
        self.idnumber_entry.grid(row=1, column=0, padx=10, pady=5)

        tk.Label(user_info_frame, text="Password", font=("Arial", 12, "bold")).grid(row=2, column=0, pady=5)
        self.password_entry = ttk.Entry(user_info_frame, width=30, show="*", font=("Arial", 12))
        self.password_entry.grid(row=3, column=0, padx=10, pady=5)

        login_button = tk.Button(user_info_frame, text="Login", font=("Arial", 12, "bold"),
                                 bg="#3477db", fg="white", padx=20, pady=5, command=self.login)
        login_button.grid(row=4, column=0, pady=20)

        # Footer
        footer = tk.Frame(self.root, bg="white")
        footer.pack(side="bottom", pady=20)
        tk.Label(footer, text="CMPE - 103 (Object Oriented Programming)", font=("Arial", 9), bg="white").pack()
        tk.Label(footer, text="The Last Project - Voting System", font=("Arial", 9), bg="white").pack()

    def login(self):
        idnumber = self.idnumber_entry.get()
        password = self.password_entry.get()

        if not idnumber or not password:
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return

        conn = sqlite3.connect("admin.db")
        cursor = conn.cursor()

        try:
            cursor.execute("SELECT password, firstname FROM admin_accounts WHERE idnumber=?", (idnumber,))
            result = cursor.fetchone()

            if result:
                stored_password, firstname = result
                if password == stored_password:
                    messagebox.showinfo("Login Success", "Admin Login Successful!")
                    self.root.withdraw()  # Hide login window
                    AdminMainMenu(firstname, show_login_window=self.show_login_again)
                else:
                    messagebox.showerror("Login Failed", "Incorrect Password.")
            else:
                messagebox.showerror("Login Failed", "Admin ID Number not found.")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            conn.close()

    def show_login_again(self):
        self.root.deiconify()


# Run the admin login window
if __name__ == "__main__":
    AdminLoginWindow()
