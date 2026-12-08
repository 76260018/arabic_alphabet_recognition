from arch.services.registration_service import register_student, RegistrationError

from nicegui import ui
import re


USERNAME_PATTERN = re.compile(r"^[a-z0-9_]{3,30}$")
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PASSWORD_PATTERN = re.compile(r"^(?=.*[A-Z])(?=.*[0-9])(?=.*[^a-zA-Z0-9\s])\S{8,}$")


@ui.page("/register")
def register_page():
    ui.button("Home", on_click= lambda: ui.navigate.to("/home"))

    with ui.card():
        ui.label("Register")
        username = ui.input("Username: ", placeholder="Enter your username")
        email = ui.input("Email: ", placeholder="Enter your email")
        password = ui.input("Password: ", password=True, password_toggle_button=True, placeholder="Enter your password")
        confirm_password = ui.input("Confirm Password: ", password=True, password_toggle_button=True, placeholder="Enter your password again")
        def create_click():
            if not USERNAME_PATTERN.match(username.value.lower()):
                return ui.notify("Username must be 3 to 30 characters: letters, digits or underscore.", type="negative")
            
            if not EMAIL_PATTERN.match(email.value):
                return ui.notify("Wrong email", type="negative")

            if not PASSWORD_PATTERN.match(password.value):
                return ui.notify("Password must be at least 8 characters long. Password must contain at least one uppercase letter. Password must contain at least one number. Password must contain at least one special character.", type="negative")

            if password.value != confirm_password.value:
                return ui.notify("Password does not match confirm password", type="negative")

            try:
                register_student(username.value, email.value, password.value)
            except RegistrationError as e:
                return ui.notify(str(e), type="negative")

            ui.notify("Registered successfully", type="positive")
            # clear the password fields here

            username.value = ""
            email.value = ""
            password.value = ""
            confirm_password.value = ""

        create_button = ui.button("Create Account", on_click=create_click)


        ui.link("Already has an account? Login", "/login")