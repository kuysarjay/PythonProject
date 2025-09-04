import sqlite3
import tkinter as tk
from tkinter import ttk

def show_summary_window(parent):
    summary_win = tk.Toplevel(parent)
    summary_win.title("Voting Summary Report")
    summary_win.geometry("600x400")


    tree = ttk.Treeview(summary_win, columns=("Candidate", "Position", "Votes"), show="headings")
    tree.heading("Candidate", text="Candidate")
    tree.heading("Position", text="Position")
    tree.heading("Votes", text="Votes")
    tree.pack(fill="both", expand=True)

    # Scrollbar
    scrollbar = ttk.Scrollbar(summary_win, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # Fetch data from DB
    conn = sqlite3.connect("votes.db")
    cursor = conn.cursor()
    cursor.execute("SELECT candidate_name, position, votes FROM votes")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", "end", values=row)
