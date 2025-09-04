import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3

# Database connections
cand_conn = sqlite3.connect("candidates.db")
cand_cursor = cand_conn.cursor()

vote_conn = sqlite3.connect("votes.db")
vote_cursor = vote_conn.cursor()

# Create table to track voters who already voted
vote_cursor.execute('''
CREATE TABLE IF NOT EXISTS voters_voted (
    firstname TEXT,
    city TEXT,
    PRIMARY KEY(firstname, city)
)
''')
vote_conn.commit()


class DigitalBallot:
    def __init__(self, firstname, selected_city, return_to_login, district=None):
        self.firstname = firstname
        self.selected_city = selected_city
        self.district = district
        self.return_to_login = return_to_login
        self.selected_vars = {}
        self.candidate_map = {}

        self.positions = self.get_positions()
        if not self.positions:
            messagebox.showinfo("No Candidates", f"No candidates found for {selected_city} district {district if district else ''}.")
            self.return_to_login()
            return

        self.current_index = 0
        self.show_position_window()

    def get_positions(self):
        national = ["President", "Vice President", "Senator"]
        cand_cursor.execute("SELECT DISTINCT position FROM candidates WHERE address = ?", (self.selected_city,))
        local = [row[0] for row in cand_cursor.fetchall() if row[0] not in national]
        return national + local

    def center_window(self, win, width, height):
        win.update_idletasks()
        screen_width = win.winfo_screenwidth()
        screen_height = win.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        win.geometry(f"{width}x{height}+{x}+{y}")

    def show_position_window(self):
        if self.current_index >= len(self.positions):
            self.show_summary()
            return

        self.position = self.positions[self.current_index]

        if hasattr(self, 'window'):
            self.window.destroy()

        self.window = tk.Tk()
        self.window.title(f"Vote - {self.position}")

        if self.position in ["President", "Vice President", "Senator"]:
            cand_cursor.execute("SELECT surname, firstname, middlename FROM candidates WHERE position = ?", (self.position,))
        else:
            if self.district:
                cand_cursor.execute("SELECT surname, firstname, middlename FROM candidates WHERE position = ? AND city = ? AND district = ?", (self.position, self.selected_city, self.district))
            else:
                cand_cursor.execute("SELECT surname, firstname, middlename FROM candidates WHERE position = ? AND city = ?", (self.position, self.selected_city))

        candidates = [f"{l}, {f} {m}".strip() for l, f, m in cand_cursor.fetchall()]

        if not candidates:
            messagebox.showinfo("No Candidates", f"No candidates available for {self.position} in {self.selected_city} district {self.district if self.district else ''}.")
            self.current_index += 1
            self.show_position_window()
            return

        height = 200 + 40 * min(len(candidates), 10)
        width = 500
        self.center_window(self.window, width, height)

        try:
            bg_image = Image.open("background.png").resize((width, height))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.window, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Failed to load background image:", e)

        tk.Label(self.window, text=f"DIGITAL BALLOT - {self.position}", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

        frame = tk.Frame(self.window, bg="white")
        frame.pack(pady=10, fill="both", expand=True)

        if self.position in ["Senator", "City Councilor"]:
            max_select = 12 if self.position == "Senator" else 6
            tk.Label(frame, text=f"Select up to {max_select} candidates", font=("Arial", 10, "italic"), fg="blue", bg="white").pack(anchor='center')

            canvas = tk.Canvas(frame, height=300, bg="white", highlightthickness=0)
            scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            scroll_frame = tk.Frame(canvas, bg="white")

            scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            vars_dict = {}
            for name in candidates:
                var = tk.BooleanVar()
                chk = tk.Checkbutton(scroll_frame, text=name, variable=var, font=("Arial", 12), bg="white", anchor="center", justify="center")
                chk.pack(anchor='center', pady=2)
                vars_dict[name] = var

            self.selected_vars[self.position] = vars_dict
            self.candidate_map[self.position] = candidates
        else:
            var = tk.IntVar()
            self.selected_vars[self.position] = var
            self.candidate_map[self.position] = {}
            for idx, name in enumerate(candidates, 1):
                self.candidate_map[self.position][idx] = name
                tk.Radiobutton(frame, text=name, variable=var, value=idx, font=("Arial", 12), bg="white", anchor="center", justify="center").pack(anchor='center')

        btn_frame = tk.Frame(self.window, bg="white")
        btn_frame.pack(pady=15)

        if self.current_index > 0:
            tk.Button(btn_frame, text="Back", command=self.prev_position, font=("Arial", 12), width=10, bg="gray", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Next", command=self.next_position, font=("Arial", 12), width=10, bg="green", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Exit", command=self.exit_vote, font=("Arial", 12), width=10, bg="red", fg="white").pack(side="left", padx=10)

        self.window.mainloop()

    def next_position(self):
        if self.position == "Senator":
            selected = [name for name, v in self.selected_vars[self.position].items() if v.get()]
            if len(selected) > 12:
                messagebox.showwarning("Selection Limit", "You can only select up to 12 Senators.")
                return
        self.current_index += 1
        self.show_position_window()

    def prev_position(self):
        self.current_index -= 1
        self.show_position_window()

    def show_summary(self):
        self.window.destroy()

        summary_dict = {}
        votes_to_cast = []

        for position, var in self.selected_vars.items():
            if position in ["Senator", "City Councilor"]:
                selected = [name for name, v in var.items() if v.get()]
                summary_dict[position] = ", ".join(selected) if selected else "No vote cast"
                for name in selected:
                    votes_to_cast.append((name, position))
            else:
                selected_id = var.get()
                if not selected_id:
                    summary_dict[position] = "No vote cast"
                else:
                    name = self.candidate_map[position][selected_id]
                    summary_dict[position] = name
                    votes_to_cast.append((name, position))

        if not votes_to_cast and all(v == "No vote cast" for v in summary_dict.values()):
            if not messagebox.askyesno("Confirm No Votes", "You didn't select any candidates. Are you sure you want to submit an empty ballot?"):
                self.current_index = 0
                self.show_position_window()
                return

        for name, position in votes_to_cast:
            vote_cursor.execute('''
                INSERT INTO votes (candidate_name, position, votes)
                VALUES (?, ?, 1)
                ON CONFLICT(candidate_name, position) DO UPDATE SET votes = votes + 1
            ''', (name, position))
        vote_conn.commit()

        vote_cursor.execute("INSERT OR IGNORE INTO voters_voted (firstname, city) VALUES (?, ?)", (self.firstname, self.selected_city))
        vote_conn.commit()

        SummaryWindow(self.firstname, self.selected_city, summary_dict, self.return_to_login)

    def exit_vote(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit without voting?"):
            self.window.destroy()
            self.return_to_login()


class SummaryWindow:
    def __init__(self, user_name, area, vote_summary_dict, return_to_login):
        self.summary_win = tk.Tk()
        self.summary_win.title("Vote Summary")
        self.center_window(self.summary_win, 400, 400)

        try:
            bg_image = Image.open("background.png").resize((400, 400))
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.summary_win, image=self.bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("Failed to load background image in summary:", e)

        content_frame = tk.Frame(self.summary_win, bg="white")
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(content_frame, text="Thank you for voting!", font=("Arial", 14), bg="white").pack(pady=10)
        tk.Label(content_frame, text=f"Voter: {user_name}", font=("Arial", 12), bg="white").pack()
        tk.Label(content_frame, text=f"Area: {area}", font=("Arial", 12), bg="white").pack(pady=10)

        display_order = ["President", "Vice President", "Senator", "Governor", "Vice Governor", "Mayor", "Vice Mayor", "City Councilor"]

        for position in display_order:
            if position in vote_summary_dict:
                tk.Label(content_frame, text=f"{position}: {vote_summary_dict[position]}", font=("Arial", 12), wraplength=380, bg="white").pack()

        for position, candidate in vote_summary_dict.items():
            if position not in display_order:
                tk.Label(content_frame, text=f"{position}: {candidate}", font=("Arial", 12), wraplength=380, bg="white").pack()

        tk.Button(content_frame, text="Print Summary", command=self.summary_win.destroy, font=("Arial", 11)).pack(pady=10)
        tk.Button(content_frame, text="Return to Login", command=lambda: (self.summary_win.destroy(), return_to_login()), font=("Arial", 11)).pack(pady=5)

        self.summary_win.mainloop()

    def center_window(self, win, width, height):
        screen_width = win.winfo_screenwidth()
        screen_height = win.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        win.geometry(f"{width}x{height}+{x}+{y}")


def open_voting_window(firstname, selected_city, return_to_login, district=None):
    vote_cursor.execute("SELECT 1 FROM voters_voted WHERE firstname = ? AND city = ?", (firstname, selected_city))
    if vote_cursor.fetchone():
        messagebox.showinfo("Already Voted", "You have already voted.")
        return_to_login()
        return

    DigitalBallot(firstname, selected_city, return_to_login, district)


def close_connections():
    cand_conn.close()
    vote_conn.close()
