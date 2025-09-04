import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3

class CandidateManager:
    def __init__(self, master):
        self.master = master
        master.title("Candidate Manager")
        master.geometry("600x600")

        # Center the window
        master.update_idletasks()
        width = 600
        height = 600
        x = (master.winfo_screenwidth() // 2) - (width // 2)
        y = (master.winfo_screenheight() // 2) - (height // 2)
        master.geometry(f"{width}x{height}+{x}+{y}")
        master.resizable(False, False)

        # Set background
        try:
            bg_image = Image.open("background.png").resize((600, 600))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(master, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading background: {e}")

        # SQLite setup
        self.conn = sqlite3.connect("candidates.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                surname TEXT NOT NULL,
                firstname TEXT NOT NULL,
                middlename TEXT,
                nickname TEXT,
                address TEXT,
                position TEXT NOT NULL
            )
        ''')
        self.conn.commit()

        self.positions = [
            "President", "Vice President", "Senator",
            "Governor", "Vice Governor", "Provincial Board Member",
            "House of Representative", "Mayor", "Vice Mayor", "City Councilor"
        ]
        self.candidate_id_map = []

        self.create_widgets()
        self.clear_entries()

    def create_widgets(self):
        content = tk.Frame(self.master, bg="white")
        content.place(relx=0.5, rely=0.5, anchor="center")

        # Header
        header_frame = tk.Frame(content, bg="white")
        header_frame.pack(pady=5)
        try:
            logo = Image.open("logo.png").resize((70, 70))
            self.logo_photo = ImageTk.PhotoImage(logo)
            tk.Label(header_frame, image=self.logo_photo, bg="white").grid(row=0, column=0, padx=10)
        except Exception as e:
            print(f"Error loading logo: {e}")
            tk.Label(header_frame, text="[Logo]", bg="white", font=("Arial", 16)).grid(row=0, column=0, padx=10)
        tk.Label(header_frame, text="Candidate Management System", font=("Arial", 16, "bold"), bg="white").grid(row=0, column=1)

        # Candidate Profile Frame
        profile_frame = tk.LabelFrame(content, text="Candidate Profile", font=("Arial", 11, "bold"), bg="white", width=560, height=200)
        profile_frame.pack(padx=10, pady=10)
        profile_frame.pack_propagate(False)

        labels = ["Surname:", "First Name:", "Middle Name:", "Nickname:", "Residence/Address:"]
        self.entries = []
        for i, text in enumerate(labels):
            tk.Label(profile_frame, text=text, font=("Arial", 10), bg="white").grid(row=i, column=0, sticky="e", padx=5, pady=2)
            entry = tk.Entry(profile_frame, font=("Arial", 10), width=30)
            entry.grid(row=i, column=1, padx=5, pady=2)
            self.entries.append(entry)

        self.surname_entry, self.firstname_entry, self.middlename_entry, self.nickname_entry, self.address_entry = self.entries

        tk.Label(profile_frame, text="Position:", font=("Arial", 10), bg="white").grid(row=5, column=0, sticky="e", padx=5, pady=2)
        self.position_var = tk.StringVar()
        self.position_menu = ttk.Combobox(profile_frame, textvariable=self.position_var, values=self.positions, state="readonly", font=("Arial", 10), width=28)
        self.position_menu.grid(row=5, column=1, padx=5, pady=2)
        self.position_menu.bind("<<ComboboxSelected>>", lambda e: self.refresh_listbox())

        # Candidate List Frame
        list_frame = tk.LabelFrame(content, text="Candidates", font=("Arial", 11, "bold"), bg="white", width=500, height=160)
        list_frame.pack(padx=10, pady=10)
        list_frame.pack_propagate(False)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(list_frame, width=60, height=10, font=("Arial", 12), yscrollcommand=scrollbar.set)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        scrollbar.config(command=self.listbox.yview)

        self.listbox.bind("<<ListboxSelect>>", self.fill_form_from_listbox)

        # Buttons Frame
        btn_frame1 = tk.Frame(content, bg="white")
        btn_frame1.pack(pady=2)
        tk.Button(btn_frame1, text="Add", command=self.add_candidate, width=15, bg="blue", fg="white").pack(side="left", padx=5)
        tk.Button(btn_frame1, text="Clear", command=self.clear_entries, width=15, bg="orange").pack(side="left", padx=5)
        tk.Button(btn_frame1, text="Edit", command=self.edit_candidate, width=15, bg="green", fg="white").pack(side="left", padx=5)

        btn_frame2 = tk.Frame(content, bg="white")
        btn_frame2.pack(pady=5)
        tk.Button(btn_frame2, text="Delete", command=self.delete_candidate, width=15, bg="red", fg="white").pack(side="left", padx=5)
        tk.Button(btn_frame2, text="Exit", command=self.master.destroy, width=15, bg="gray", fg="white").pack(side="left", padx=5)

    def validate_entries(self):
        if not all(entry.get().strip() for entry in [self.surname_entry, self.firstname_entry, self.address_entry]):
            return False
        if not self.position_var.get().strip():
            return False
        return True

    def add_candidate(self):
        if not self.validate_entries():
            messagebox.showwarning("Missing Info", "Please fill out all required fields.")
            return
        self.cursor.execute('''INSERT INTO candidates (surname, firstname, middlename, nickname, address, position)
                               VALUES (?, ?, ?, ?, ?, ?)''',
                            (self.surname_entry.get(), self.firstname_entry.get(), self.middlename_entry.get(),
                             self.nickname_entry.get(), self.address_entry.get(), self.position_var.get()))
        self.conn.commit()
        self.refresh_listbox()
        self.clear_entries()

    def edit_candidate(self):
        selected = self.listbox.curselection()
        if not selected or self.candidate_id_map[selected[0]] is None:
            messagebox.showwarning("No Selection", "Select a candidate to edit.")
            return
        cid = self.candidate_id_map[selected[0]]
        self.cursor.execute('''UPDATE candidates SET surname=?, firstname=?, middlename=?, nickname=?, address=?, position=?
                               WHERE id=?''',
                            (self.surname_entry.get(), self.firstname_entry.get(), self.middlename_entry.get(),
                             self.nickname_entry.get(), self.address_entry.get(), self.position_var.get(), cid))
        self.conn.commit()
        self.refresh_listbox()
        self.clear_entries()

    def delete_candidate(self):
        selected = self.listbox.curselection()
        if not selected or self.candidate_id_map[selected[0]] is None:
            messagebox.showwarning("No Selection", "Select a candidate to delete.")
            return
        cid = self.candidate_id_map[selected[0]]
        self.cursor.execute("DELETE FROM candidates WHERE id = ?", (cid,))
        self.conn.commit()
        self.refresh_listbox()
        self.clear_entries()

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        self.candidate_id_map.clear()
        pos = self.position_var.get()
        if not pos:
            return
        self.cursor.execute("SELECT id, surname, firstname FROM candidates WHERE position = ? ORDER BY surname", (pos,))
        rows = self.cursor.fetchall()
        if not rows:
            self.listbox.insert(tk.END, "No candidates found.")
            self.candidate_id_map.append(None)
        else:
            for cid, sname, fname in rows:
                self.listbox.insert(tk.END, f"{sname}, {fname}")
                self.candidate_id_map.append(cid)

    def fill_form_from_listbox(self, event):
        selection = self.listbox.curselection()
        if not selection or self.candidate_id_map[selection[0]] is None:
            return
        cid = self.candidate_id_map[selection[0]]
        self.cursor.execute("SELECT * FROM candidates WHERE id = ?", (cid,))
        row = self.cursor.fetchone()
        if row:
            self.surname_entry.delete(0, tk.END)
            self.firstname_entry.delete(0, tk.END)
            self.middlename_entry.delete(0, tk.END)
            self.nickname_entry.delete(0, tk.END)
            self.address_entry.delete(0, tk.END)
            self.position_var.set(row[6])

            self.surname_entry.insert(0, row[1])
            self.firstname_entry.insert(0, row[2])
            self.middlename_entry.insert(0, row[3])
            self.nickname_entry.insert(0, row[4])
            self.address_entry.insert(0, row[5])

    def clear_entries(self):
        for entry in self.entries:
            entry.delete(0, tk.END)
        self.position_var.set("")
        self.refresh_listbox()

if __name__ == "__main__":
    root = tk.Tk()
    app = CandidateManager(root)
    root.mainloop()
