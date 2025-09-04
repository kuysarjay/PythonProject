import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from locationdata import location_data
from PIL import ImageTk, Image

class VotersInformationForm:
    def __init__(self, user_data, return_callback, show_login_window):
        self.user_data = user_data
        self.return_callback = return_callback
        self.show_login_window = show_login_window

        self.window = tk.Toplevel()
        self.window.title("Voters Information")
        self.center_window(650, 600)
        self.window.resizable(False, False)

        self.init_widgets()
        self.populate_fields()

    def center_window(self, width, height):
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")

        try:
            bg_image = Image.open("background.png")
            bg_image = bg_image.resize((width, height))
            bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.window, image=bg_photo)
            bg_label.image = bg_photo
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background failed to load:", e)

    def capitalize_entry(self, entry):
        def on_key_release(event):
            text = entry.get()
            words = text.split()
            capitalized = ' '.join(word.capitalize() for word in words)
            entry.delete(0, tk.END)
            entry.insert(0, capitalized)
        entry.bind("<KeyRelease>", on_key_release)

    def init_widgets(self):
        self.frame = tk.Frame(self.window, bg="#ffffff")
        self.frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.create_info_section()
        self.create_address_section()
        self.create_id_section()
        self.create_password_section()
        self.create_button_section()

    def create_info_section(self):
        info_frame = tk.LabelFrame(self.frame, text="Voter's Information", font=('Arial', 14, 'bold'))
        info_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        tk.Label(info_frame, text="First Name:", font=('Arial', 12)).grid(row=0, column=0)
        tk.Label(info_frame, text="Last Name:", font=('Arial', 12)).grid(row=0, column=1)
        tk.Label(info_frame, text="Middle Name:", font=('Arial', 12)).grid(row=0, column=2)

        self.first_name_entry = tk.Entry(info_frame, width=22, font=('Arial', 12))
        self.last_name_entry = tk.Entry(info_frame, width=22, font=('Arial', 12))
        self.mi_entry = tk.Entry(info_frame, width=15, font=('Arial', 12))

        self.first_name_entry.grid(row=1, column=0, padx=5, pady=5)
        self.last_name_entry.grid(row=1, column=1, padx=5, pady=5)
        self.mi_entry.grid(row=1, column=2, padx=5, pady=5)

        for entry in [self.first_name_entry, self.last_name_entry, self.mi_entry]:
            self.capitalize_entry(entry)

        tk.Label(info_frame, text="Birthdate (YYYY-MM-DD):", font=('Arial', 12)).grid(row=2, column=0)
        self.birthdate_entry = tk.Entry(info_frame, width=22, font=('Arial', 12))
        self.birthdate_entry.grid(row=3, column=0, padx=5, pady=5)

        tk.Label(info_frame, text="Gender:", font=('Arial', 12)).grid(row=2, column=1)
        self.gender_combobox = ttk.Combobox(info_frame, values=["Male", "Female"], width=20, font=('Arial', 12), state="readonly")
        self.gender_combobox.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(info_frame, text="Civil Status:", font=('Arial', 12)).grid(row=2, column=2)
        self.civil_status_combobox = ttk.Combobox(info_frame, values=["Single", "Married", "Widowed", "Separated"], width=13, font=('Arial', 12), state="readonly")
        self.civil_status_combobox.grid(row=3, column=2, padx=5, pady=5)

    def create_address_section(self):
        address_frame = tk.LabelFrame(self.frame, text="Voter's Address", font=('Arial', 14, 'bold'))
        address_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

        tk.Label(address_frame, text="Region:", font=('Arial', 12)).grid(row=0, column=0)
        self.region_combobox = ttk.Combobox(address_frame, values=list(location_data.keys()), width=18, font=('Arial', 12), state="readonly")
        self.region_combobox.grid(row=1, column=0, padx=5, pady=5)

        tk.Label(address_frame, text="Province:", font=('Arial', 12)).grid(row=0, column=1)
        self.province_combobox = ttk.Combobox(address_frame, width=18, font=('Arial', 12), state="readonly")
        self.province_combobox.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(address_frame, text="City:", font=('Arial', 12)).grid(row=0, column=2)
        self.city_combobox = ttk.Combobox(address_frame, width=18, font=('Arial', 12), state="readonly")
        self.city_combobox.grid(row=1, column=2, padx=5, pady=5)

        tk.Label(address_frame, text="District:", font=('Arial', 12)).grid(row=2, column=0)
        self.district_entry = tk.Entry(address_frame, width=20, font=('Arial', 12))
        self.district_entry.grid(row=3, column=0, padx=5, pady=5)

        tk.Label(address_frame, text="Barangay:", font=('Arial', 12)).grid(row=2, column=1)
        self.barangay_entry = tk.Entry(address_frame, width=20, font=('Arial', 12))
        self.barangay_entry.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(address_frame, text="Home Address:", font=('Arial', 12)).grid(row=2, column=2)
        self.home_address_entry = tk.Entry(address_frame, width=20, font=('Arial', 12))
        self.home_address_entry.grid(row=3, column=2, padx=5, pady=5)

        for entry in [self.district_entry, self.barangay_entry, self.home_address_entry]:
            self.capitalize_entry(entry)

        self.region_combobox.bind("<<ComboboxSelected>>", self.update_provinces)
        self.province_combobox.bind("<<ComboboxSelected>>", self.update_cities)

    def create_id_section(self):
        id_frame = tk.LabelFrame(self.frame, text="Voter's / PhilSys ID", font=('Arial', 14, 'bold'))
        id_frame.grid(row=2, column=0, padx=10, pady=10, sticky="ew")

        tk.Label(id_frame, text="ID Type:", font=('Arial', 12)).grid(row=0, column=0)
        self.id_combobox = ttk.Combobox(id_frame, values=["Voter's ID", "PhilSys ID"], width=28, font=('Arial', 12), state="readonly")
        self.id_combobox.grid(row=1, column=0, padx=5, pady=5)

        tk.Label(id_frame, text="ID Number:", font=('Arial', 12)).grid(row=0, column=1)
        self.idnumber_entry = tk.Entry(id_frame, width=32, font=('Arial', 12))
        self.idnumber_entry.grid(row=1, column=1, padx=5, pady=5)
        self.capitalize_entry(self.idnumber_entry)

    def create_password_section(self):
        password_frame = tk.LabelFrame(self.frame, text="Password", font=('Arial', 14, 'bold'))
        password_frame.grid(row=3, column=0, padx=10, pady=10, sticky="ew")

        tk.Label(password_frame, text="Password:", font=('Arial', 12)).grid(row=0, column=0)
        self.password_entry = tk.Entry(password_frame, width=28, show="*", font=('Arial', 12))
        self.password_entry.grid(row=1, column=0, padx=5, pady=5)

        self.show_password_var = tk.BooleanVar(value=False)
        tk.Checkbutton(password_frame, variable=self.show_password_var, command=self.toggle_password).grid(row=1, column=1, sticky="w")

        tk.Label(password_frame, text="Confirm Password:", font=('Arial', 12)).grid(row=0, column=2)
        self.confirm_entry = tk.Entry(password_frame, width=28, show="*", font=('Arial', 12))
        self.confirm_entry.grid(row=1, column=2, padx=5, pady=5)

        self.show_confirm_var = tk.BooleanVar(value=False)
        tk.Checkbutton(password_frame, variable=self.show_confirm_var, command=self.toggle_confirm_password).grid(row=1, column=3, sticky="w")

    def create_button_section(self):
        button_frame = tk.Frame(self.frame)
        button_frame.grid(row=4, column=0, pady=10)

        tk.Button(button_frame, text="Update", command=self.update_data, width=15, font=('Arial', 12), bg='blue', fg='white').grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Clear", command=self.clear_fields, width=15, font=('Arial', 12), bg='gray', fg='white').grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Cancel", command=self.on_cancel, width=15, font=('Arial', 12), bg='red', fg='white').grid(row=0, column=2, padx=10)

    def toggle_password(self):
        self.password_entry.config(show="" if self.show_password_var.get() else "*")

    def toggle_confirm_password(self):
        self.confirm_entry.config(show="" if self.show_confirm_var.get() else "*")

    def update_provinces(self, event=None):
        region = self.region_combobox.get()
        provinces = list(location_data.get(region, {}).keys())
        self.province_combobox.config(values=provinces)
        self.province_combobox.set('')
        self.city_combobox.set('')

    def update_cities(self, event=None):
        region = self.region_combobox.get()
        province = self.province_combobox.get()
        cities = location_data.get(region, {}).get(province, [])
        self.city_combobox.config(values=cities)
        self.city_combobox.set('')

    def clear_fields(self):
        for entry in [
            self.first_name_entry, self.last_name_entry, self.mi_entry, self.birthdate_entry,
            self.district_entry, self.barangay_entry, self.home_address_entry,
            self.idnumber_entry, self.password_entry, self.confirm_entry
        ]:
            entry.delete(0, tk.END)

        for combo in [
            self.gender_combobox, self.civil_status_combobox,
            self.region_combobox, self.province_combobox, self.city_combobox, self.id_combobox
        ]:
            combo.set('')

    def populate_fields(self):
        if not self.user_data:
            return
        self.first_name_entry.insert(0, self.user_data.get('firstname', ''))
        self.last_name_entry.insert(0, self.user_data.get('lastname', ''))
        self.mi_entry.insert(0, self.user_data.get('mi', ''))
        self.birthdate_entry.insert(0, self.user_data.get('birthdate', ''))
        self.gender_combobox.set(self.user_data.get('gender', ''))
        self.civil_status_combobox.set(self.user_data.get('civilstatus', ''))
        self.region_combobox.set(self.user_data.get('region', ''))
        self.update_provinces()
        self.province_combobox.set(self.user_data.get('province', ''))
        self.update_cities()
        self.city_combobox.set(self.user_data.get('city', ''))
        self.district_entry.insert(0, self.user_data.get('district', ''))
        self.barangay_entry.insert(0, self.user_data.get('barangay', ''))
        self.home_address_entry.insert(0, self.user_data.get('home_address', ''))
        self.id_combobox.set(self.user_data.get('id', ''))
        self.idnumber_entry.insert(0, self.user_data.get('idnumber', ''))
        self.password_entry.insert(0, self.user_data.get('password', ''))
        self.confirm_entry.insert(0, self.user_data.get('password', ''))

    def update_data(self):
        firstname = self.first_name_entry.get().strip()
        lastname = self.last_name_entry.get().strip()
        mi = self.mi_entry.get().strip()
        birthdate = self.birthdate_entry.get().strip()
        gender = self.gender_combobox.get()
        civilstatus = self.civil_status_combobox.get()
        region = self.region_combobox.get()
        province = self.province_combobox.get()
        city = self.city_combobox.get()
        district = self.district_entry.get().strip()
        barangay = self.barangay_entry.get().strip()
        home_address = self.home_address_entry.get().strip()
        id_type = self.id_combobox.get()
        idnumber = self.idnumber_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_entry.get()

        if not all([firstname, lastname, mi, birthdate, gender, civilstatus, region, province, city,
                    district, barangay, home_address, id_type, idnumber, password, confirm_password]):
            messagebox.showwarning("Error", "Please fill out all required fields.")
            return

        if password != confirm_password:
            messagebox.showwarning("Error", "Passwords do not match.")
            return

        try:
            datetime.strptime(birthdate, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning("Invalid Birthdate", "Birthdate must be in YYYY-MM-DD format.")
            return

        try:
            conn = sqlite3.connect('votingsystem.db')
            cursor = conn.cursor()
            cursor.execute("""UPDATE Registration_Data SET
                        lastname=?, mi=?, gender=?, civilstatus=?, birthdate=?, region=?, province=?,
                        city=?, district=?, barangay=?, home_address=?, id=?, idnumber=?, password=?
                        WHERE firstname=?""",
                           (lastname, mi, gender, civilstatus, birthdate, region, province, city,
                            district, barangay, home_address, id_type, idnumber, password, firstname))
            conn.commit()
            messagebox.showinfo("Success", "Information updated successfully.")
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"An error occurred: {e}")
        finally:
            if conn:
                conn.close()

def on_cancel(self):
        self.window.destroy()
