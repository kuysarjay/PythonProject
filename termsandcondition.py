import tkinter as tk
from tkinter import scrolledtext

def show_terms():
    WINDOW_WIDTH = 300
    WINDOW_HEIGHT = 500

    terms_window = tk.Toplevel()
    terms_window.title("Terms and Conditions")


    # Get the screen width and height
    screen_width = terms_window.winfo_screenwidth()
    screen_height = terms_window.winfo_screenheight()

    # Calculate position x, y to center the window
    x = (screen_width // 2) - (WINDOW_WIDTH // 2)
    y = (screen_height // 2) - (WINDOW_HEIGHT // 2)

    # Set the geometry of the window
    terms_window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")

    # Make the window not resizable
    terms_window.resizable(False, False)


    terms_text = scrolledtext.ScrolledText(terms_window, wrap=tk.WORD, width=80, height=20, font=("Times", 14))
    terms_text.pack(padx=10, pady=10)

    terms_content = """Terms and Conditions

By registering through this form, you hereby agree to the following terms:

1. You confirm that the information provided is accurate, complete, and truthful to the best of your knowledge.

2. You understand that providing false information may result in disqualification from the voting process or legal consequences.

3. You agree that you are registering voluntarily and that you are of legal voting age (18 years old or above).

4. You accept that your information may be stored in a secure database for the sole purpose of facilitating the voting process.

5. You understand that your personal information will not be shared with third parties except as required by law or necessary for election verification.

6. You acknowledge that your registration does not guarantee eligibility to vote unless verified by the appropriate authority.

7. You agree to comply with all voting rules, guidelines, and deadlines provided by the organization or electoral board.

By checking the box and submitting this form, you confirm that you have read, understood, and accepted these terms and conditions.

    """

    terms_text.insert(tk.END, terms_content)
    terms_text.configure(state='disabled')  # Make the text read-only
    close_button = tk.Button(terms_window, text="Close", command=terms_window.destroy, font=('Arial', 12,), bg='red', fg='white')
    close_button.pack(pady=10)