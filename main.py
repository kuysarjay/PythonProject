import tkinter as tk
from PIL import Image, ImageTk
from locator import open_city_selector
from editinfo import EditInformationForm
import sqlite3


class MainMenu:
    def __init__(self, firstname, show_login_window):
        self.firstname = firstname
        self.show_login_window = show_login_window

        self.menu = tk.Tk()
        self.menu.title("Main Menu")
        self.menu.attributes('-fullscreen', True)

        self.bg_image = None
        self.set_background()
        self.create_widgets()

        self.menu.mainloop()

    def get_user_data_from_db(self):
        conn = sqlite3.connect("votingsystem.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Registration_Data WHERE firstname=?", (self.firstname,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            return {}

        # Adjust field names based on your actual table structure
        keys = [
            "lastname", "mi", "gender", "civilstatus", "birthdate",
            "region", "province", "city", "district", "barangay",
            "home_address", "id", "idnumber", "password", "firstname"
        ]
        return dict(zip(keys, row))

    def set_background(self):
        try:
            image = Image.open("background.png")
            screen_width = self.menu.winfo_screenwidth()
            screen_height = self.menu.winfo_screenheight()
            image = image.resize((screen_width, screen_height), Image.LANCZOS)
            self.bg_image = ImageTk.PhotoImage(image)

            bg_label = tk.Label(self.menu, image=self.bg_image)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background image failed to load:", e)

    def create_widgets(self):
        frame = tk.Frame(self.menu, bg="blue", bd=2)
        frame.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(frame, text=f"Welcome, {self.firstname}!", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=20)

        tk.Button(frame, text="Vote", font=("Arial", 14), width=25, command=self.open_voting).pack(pady=5)
        tk.Button(frame, text="Edit Info", font=("Arial", 14), width=25, command=self.open_edit_info).pack(pady=5)
        tk.Button(frame, text="Logout", font=("Arial", 14), width=25, bg="red", fg="white", command=self.logout).pack(pady=20)

    def open_voting(self):
        self.menu.destroy()
        open_city_selector(self.firstname, self.show_login_window)  # FIXED: don't call the function here

    def open_edit_info(self):
        self.menu.destroy()
        user_data = self.get_user_data_from_db()
        EditInformationForm(
            user_data=user_data,
            return_callback=lambda _: MainMenu(self.firstname, self.show_login_window),
            show_login_window=self.show_login_window
        )

    def logout(self):
        self.menu.destroy()
        self.show_login_window()
