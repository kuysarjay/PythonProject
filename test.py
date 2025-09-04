from login import LoginWindow
from registration import RegistrationForm
from main import MainMenu
from locator import PrecinctLocator


def main():
    # Show login window first
    def show_login_window():
        LoginWindow(open_main_menu, open_registration_form)

    # Open main menu after login
    def open_main_menu(firstname):
        MainMenu(firstname, show_login_window)

    # Open registration form
    def open_registration_form():
        RegistrationForm(show_login_window)


    # Start with login
    show_login_window()


if __name__ == "__main__":
    main()
