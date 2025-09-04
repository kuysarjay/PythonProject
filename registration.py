import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from termsandcondition import show_terms
from PIL import Image, ImageTk
from locationdata import location_data

class RegistrationForm:
    def __init__(self, show_login_window):
        self.show_login_window = show_login_window
        self.window = tk.Tk()
        self.window.title("Voter's Registration Form")

        self.set_background()
        self.setup_geometry()
        self.create_header()
        self.create_main_frame()
        self.create_voter_info_section()
        self.create_address_section()
        self.create_registration_info_section()
        self.create_terms_section()
        self.create_action_buttons()

        self.window.mainloop()

    def setup_geometry(self):
        self.window.attributes("-fullscreen", True)
        self.window.bind("<Escape>", lambda e: self.window.attributes("-fullscreen", False))

    def set_background(self):
        try:
            image = Image.open("background.png")
            screen_width = self.window.winfo_screenwidth()
            screen_height = self.window.winfo_screenheight()
            image = image.resize((screen_width, screen_height), Image.LANCZOS)
            self.bg_image = ImageTk.PhotoImage(image)
            bg_label = tk.Label(self.window, image=self.bg_image)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Background image failed to load:", e)

    def create_header(self):
        header = tk.Frame(self.window, bg="#ffffff")
        header.pack(pady=20)
        logo_text_frame = tk.Frame(header, bg="#ffffff")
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

    def create_main_frame(self):
        self.frame = tk.Frame(self.window, bg="#ffffff", highlightbackground="#cccccc", highlightthickness=2)
        self.frame.pack(pady=10, ipadx=30, ipady=20, anchor='n')

    def capitalize_entry(self, entry):
        def on_key_release(event):
            value = entry.get()
            entry.delete(0, tk.END)
            entry.insert(0, value.title())
        entry.bind("<KeyRelease>", on_key_release)

    def create_voter_info_section(self):
        info = tk.LabelFrame(self.frame, text="Voter's Information", font=('Arial', 14, 'bold'), bg="white")
        info.pack(padx=10, pady=10, fill='x')
        for i in range(3):
            info.columnconfigure(i, weight=1)

        tk.Label(info, text="First Name:", font=('Arial', 12), bg="white").grid(row=0, column=0, sticky='ew', padx=10, pady=5)
        tk.Label(info, text="Last Name:", font=('Arial', 12), bg="white").grid(row=0, column=1, sticky='ew', padx=10, pady=5)
        tk.Label(info, text="Middle Name:", font=('Arial', 12), bg="white").grid(row=0, column=2, sticky='ew', padx=10, pady=5)

        self.first_name_entry = tk.Entry(info, font=('Arial', 12), width=22)
        self.last_name_entry = tk.Entry(info, font=('Arial', 12), width=22)
        self.mi_entry = tk.Entry(info, font=('Arial', 12), width=17)

        self.first_name_entry.grid(row=1, column=0, padx=10, pady=5)
        self.last_name_entry.grid(row=1, column=1, padx=10, pady=5)
        self.mi_entry.grid(row=1, column=2, padx=10, pady=5)

        self.capitalize_entry(self.first_name_entry)
        self.capitalize_entry(self.last_name_entry)
        self.capitalize_entry(self.mi_entry)

        tk.Label(info, text="Birthdate (YYYY-MM-DD):", font=('Arial', 12), bg="white").grid(row=2, column=0, sticky='ew', padx=10, pady=5)
        tk.Label(info, text="Gender:", font=('Arial', 12), bg="white").grid(row=2, column=1, sticky='ew', padx=10, pady=5)
        tk.Label(info, text="Civil Status:", font=('Arial', 12), bg="white").grid(row=2, column=2, sticky='ew', padx=10, pady=5)

        self.birthdate_entry = tk.Entry(info, font=('Arial', 12), width=22)
        self.gender_combobox = ttk.Combobox(info, values=["Male", "Female"], font=('Arial', 12), width=20, state="readonly")
        self.civil_status_combobox = ttk.Combobox(info, values=["Single", "Married", "Widowed", "Separated"], font=('Arial', 12), width=15, state="readonly")

        self.birthdate_entry.grid(row=3, column=0, padx=10, pady=5)
        self.gender_combobox.grid(row=3, column=1, padx=10, pady=5)
        self.civil_status_combobox.grid(row=3, column=2, padx=10, pady=5)

    def create_address_section(self):
        address = tk.LabelFrame(self.frame, text="Voter's Address", font=('Arial', 14, 'bold'), bg="white")
        address.pack(padx=10, pady=10, fill='x')
        for i in range(3):
            address.columnconfigure(i, weight=1)

        self.region_combobox = ttk.Combobox(address, values=list(location_data.keys()), font=('Arial', 12), width=18, state="readonly")
        self.province_combobox = ttk.Combobox(address, font=('Arial', 12), width=18, state="readonly")
        self.city_combobox = ttk.Combobox(address, font=('Arial', 12), width=18, state="readonly")
        self.district_entry = ttk.Entry(address, font=('Arial', 12), width=20)
        self.barangay_entry = ttk.Entry(address, font=('Arial', 12), width=20)
        self.home_address_entry = tk.Entry(address, font=('Arial', 12), width=20)

        for e in [self.district_entry, self.barangay_entry, self.home_address_entry]:
            self.capitalize_entry(e)

        labels = ["Region:", "Province:", "City/Municipality:", "District:", "Barangay:", "Home Address:"]
        widgets = [self.region_combobox, self.province_combobox, self.city_combobox,
                   self.district_entry, self.barangay_entry, self.home_address_entry]

        for i, (label, widget) in enumerate(zip(labels, widgets)):
            row = i // 3 * 2
            col = i % 3
            tk.Label(address, text=label, font=('Arial', 12), bg="white").grid(row=row, column=col, sticky='ew', padx=10, pady=5)
            widget.grid(row=row + 1, column=col, sticky='ew', padx=10, pady=5)

        self.region_combobox.bind("<<ComboboxSelected>>", self.update_provinces)
        self.province_combobox.bind("<<ComboboxSelected>>", self.update_cities)

    def create_registration_info_section(self):
        reg = tk.LabelFrame(self.frame, text="Registration Information", font=('Arial', 14, 'bold'), bg="white")
        reg.pack(padx=10, pady=10, fill='x')
        for i in range(3):
            reg.columnconfigure(i, weight=1)

        self.id_combobox = ttk.Combobox(reg, values=["Voter's ID", "PhilSys ID"], font=('Arial', 12), width=18, state="readonly")
        self.idnumber_entry = tk.Entry(reg, font=('Arial', 12), width=20)
        self.password_entry = tk.Entry(reg, font=('Arial', 12), width=20, show="*")
        self.confirm_entry = tk.Entry(reg, font=('Arial', 12), width=20, show="*")

        self.show_passwords_var = tk.BooleanVar()
        def toggle_passwords():
            show = '' if self.show_passwords_var.get() else '*'
            self.password_entry.config(show=show)
            self.confirm_entry.config(show=show)

        show_cb = tk.Checkbutton(reg, variable=self.show_passwords_var, command=toggle_passwords, font=('Arial', 12), bg="white")

        self.capitalize_entry(self.idnumber_entry)

        labels = ["ID Type:", "ID Number:", "Password:", "Confirm Password:"]
        widgets = [self.id_combobox, self.idnumber_entry, self.password_entry, self.confirm_entry]

        for i, (label, widget) in enumerate(zip(labels, widgets)):
            row = i // 2 * 2
            col = i % 2
            tk.Label(reg, text=label, font=('Arial', 12), bg="white").grid(row=row, column=col, sticky='ew', padx=10, pady=5)
            widget.grid(row=row + 1, column=col, sticky='ew', padx=10, pady=5)

        show_cb.grid(row=3, column=2, sticky='w', padx=10, pady=5)

    def create_terms_section(self):
        terms = tk.LabelFrame(self.frame, text="Terms & Conditions", font=('Arial', 14, 'bold'), bg="white")
        terms.pack(padx=10, pady=10, fill='x')
        self.accept_var = tk.StringVar(value="Not Accepted")

        terms.columnconfigure(0, weight=1)
        terms.columnconfigure(1, weight=1)

        terms_cb = tk.Checkbutton(terms, text="I accept the terms and conditions.", variable=self.accept_var,
                                  onvalue="Accepted", offvalue="Not Accepted", font=('Arial', 12), bg="white")
        terms_cb.grid(row=0, column=0, sticky='w', padx=10, pady=5)

        terms_label = tk.Label(terms, text="Read Terms and Conditions", font=('Arial', 12), fg="blue", bg="white")
        terms_label.grid(row=0, column=1, padx=10, pady=5, sticky='w')
        terms_label.bind("<Button-1>", lambda e: show_terms())
        terms_label.bind("<Enter>", lambda e: terms_label.config(cursor="hand2", font=('Arial', 12, 'underline')))
        terms_label.bind("<Leave>", lambda e: terms_label.config(cursor="", font=('Arial', 12)))

    def create_action_buttons(self):
        buttons = tk.Frame(self.frame, bg="white")
        buttons.pack(padx=10, pady=10)
        tk.Button(buttons, text="Register", font=('Arial', 12, 'bold'), bg='blue', fg='white', width=30, command=self.enter_data).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(buttons, text="Cancel", font=('Arial', 12, 'bold'), bg='red', fg='white', width=30, command=self.on_cancel).grid(row=0, column=1, padx=10, pady=10)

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

    def enter_data(self):
        if self.accept_var.get() != "Accepted":
            messagebox.showwarning("Terms not Accepted", "You must accept the Terms and Conditions.")
            return

        try:
            birthdate = self.birthdate_entry.get()
            datetime.strptime(birthdate, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning("Invalid Birthdate", "Birthdate must be in YYYY-MM-DD format.")
            return

        values = {
            'firstname': self.first_name_entry.get(),
            'lastname': self.last_name_entry.get(),
            'mi': self.mi_entry.get(),
            'birthdate': self.birthdate_entry.get(),
            'gender': self.gender_combobox.get(),
            'civilstatus': self.civil_status_combobox.get(),
            'region': self.region_combobox.get(),
            'province': self.province_combobox.get(),
            'city': self.city_combobox.get(),
            'district': self.district_entry.get(),
            'barangay': self.barangay_entry.get(),
            'home_address': self.home_address_entry.get(),
            'id': self.id_combobox.get(),
            'idnumber': self.idnumber_entry.get(),
            'password': self.password_entry.get(),
            'confirm': self.confirm_entry.get()
        }

        if not all(values.values()):
            messagebox.showwarning("Error", "Fill all required fields.")
            return

        if values['password'] != values['confirm']:
            messagebox.showwarning("Password Error", "Passwords do not match.")
            return

        conn = sqlite3.connect("votingsystem.db")
        conn.execute('''CREATE TABLE IF NOT EXISTS Registration_Data (
            firstname TEXT, lastname TEXT, mi TEXT, gender TEXT, birthdate TEXT, civilstatus TEXT,
            region TEXT, province TEXT, city TEXT, district TEXT, barangay TEXT,
            home_address TEXT, id TEXT, idnumber TEXT, password TEXT)''')

        conn.execute('''INSERT INTO Registration_Data VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                     (values['firstname'], values['lastname'], values['mi'], values['gender'], values['birthdate'],
                      values['civilstatus'], values['region'], values['province'], values['city'], values['district'],
                      values['barangay'], values['home_address'], values['id'], values['idnumber'], values['password']))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Registered Successfully.")
        self.window.destroy()
        self.show_login_window()

    def on_cancel(self):
        self.window.destroy()
        self.show_login_window()
