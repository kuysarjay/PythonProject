import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
from locationdata import location_data
from digital_ballot import open_voting_window  # Updated import


class PrecinctLocator:
    def __init__(self, voter_id, show_login_window):
        self.voter_id = voter_id
        self.show_login_window = show_login_window

        self.conn = sqlite3.connect("votingsystem.db")
        self.cursor = self.conn.cursor()
        self.firstname, self.region, self.province, self.city, self.district = self.get_voter_info()

        self.root = tk.Tk()
        self.root.title("Precinct Locator")
        self.WINDOW_WIDTH = 400
        self.WINDOW_HEIGHT = 650
        self.center_window()
        self.setup_ui()
        self.root.mainloop()

    def get_voter_info(self):
        self.cursor.execute("SELECT firstname, region, province, city, district FROM Registration_Data WHERE id = ?", (self.voter_id,))
        result = self.cursor.fetchone()
        if result:
            return result
        return str(self.voter_id), '', '', '', ''

    def center_window(self):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (self.WINDOW_WIDTH // 2)
        y = (screen_height // 2) - (self.WINDOW_HEIGHT // 2)
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x}+{y}")
        self.root.resizable(False, False)

    def setup_ui(self):
        try:
            bg_image = Image.open("background.png").resize((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.root, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Failed to load background image:", e)

        content = tk.Frame(self.root, bg="white", bd=2, relief="solid")
        content.pack(pady=20, padx=20)

        try:
            logo_img = Image.open("logo.png").resize((80, 80))
            logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(content, image=logo_photo, bg="white")
            logo_label.image = logo_photo
            logo_label.pack(pady=10)
        except Exception:
            pass

        tk.Label(content, text=f"WELCOME {self.firstname}!", font=("Arial", 20, "bold"), fg="blue", bg="white").pack(pady=5)
        tk.Label(content, text="ENTER YOUR\nVOTING PRECINCT", font=("Arial", 14), fg="black", bg="white").pack(pady=5)

        tk.Label(content, text="Region", font=("Arial", 12), bg="white").pack(pady=5)
        self.region_var = tk.StringVar(value=self.region)
        self.region_combo = ttk.Combobox(content, textvariable=self.region_var, font=("Arial", 11), width=27, state="readonly")
        self.region_combo['values'] = list(location_data.keys())
        self.region_combo.pack(pady=5)
        self.region_combo.bind("<<ComboboxSelected>>", self.update_province_combo)

        tk.Label(content, text="Province", font=("Arial", 12), bg="white").pack(pady=5)
        self.province_var = tk.StringVar(value=self.province)
        self.province_combo = ttk.Combobox(content, textvariable=self.province_var, font=("Arial", 11), width=27, state="readonly")
        self.province_combo.pack(pady=5)
        self.province_combo.bind("<<ComboboxSelected>>", self.update_city_combo)

        tk.Label(content, text="City", font=("Arial", 12), bg="white").pack(pady=5)
        self.city_var = tk.StringVar(value=self.city)
        self.city_combo = ttk.Combobox(content, textvariable=self.city_var, font=("Arial", 11), width=27, state="readonly")
        self.city_combo.pack(pady=5)

        tk.Label(content, text="District", font=("Arial", 12), bg="white").pack(pady=5)
        self.district_entry = ttk.Entry(content, font=("Arial", 11), width=27)
        self.district_entry.insert(0, self.district)
        self.district_entry.pack(pady=5)
        self.district_entry.bind("<KeyRelease>", self.capitalize_first_letter)

        tk.Button(content, text="Submit", command=self.submit_area, font=("Arial", 12, "bold"), bg="blue", fg="white", width=25).pack(pady=12)
        tk.Button(content, text="Back", command=self.go_back, font=("Arial", 12, "bold"), bg="red", fg="white", width=25).pack(pady=(0, 10))

        if self.region:
            self.update_province_combo()
        if self.province:
            self.update_city_combo()

    def update_province_combo(self, event=None):
        region = self.region_var.get()
        provinces = list(location_data.get(region, {}).keys())
        self.province_combo['values'] = provinces
        self.province_var.set(self.province if self.province in provinces else '')
        self.city_combo.set('')
        self.city_combo['values'] = []

    def update_city_combo(self, event=None):
        region = self.region_var.get()
        province = self.province_var.get()
        cities = location_data.get(region, {}).get(province, [])
        self.city_combo['values'] = cities
        self.city_var.set(self.city if self.city in cities else '')

    def capitalize_first_letter(self, event=None):
        current = self.district_entry.get()
        if current:
            capitalized = current[0].upper() + current[1:]
            if current != capitalized:
                cursor_pos = self.district_entry.index(tk.INSERT)
                self.district_entry.delete(0, tk.END)
                self.district_entry.insert(0, capitalized)
                self.district_entry.icursor(cursor_pos)

    def submit_area(self):
        region = self.region_var.get()
        province = self.province_var.get()
        city = self.city_var.get()
        district = self.district_entry.get()

        if not (region and province and city and district):
            messagebox.showwarning("Missing Selection", "Please complete all fields.")
            return

        self.root.destroy()
        open_voting_window(self.firstname, city, self.show_login_window)

    def go_back(self):
        self.root.destroy()
        self.show_login_window()

def open_city_selector(voter_id, show_login_window):
    PrecinctLocator(voter_id, show_login_window)
