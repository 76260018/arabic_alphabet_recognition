from arch.database.database import create_tables


from nicegui import ui
import re


from arch.presentation.register_page import register_page
from arch.presentation.login_page import login_page
from arch.presentation.dashboard_page import dashboard_page

@ui.page("/")
def index_page():
    ui.navigate.to("/home")

@ui.page("/home")
def home_page():
    with ui.card():
        ui.label("Arabic Alphabet Recognition")
        ui.button("Register", on_click= lambda: ui.navigate.to("/register"))
        ui.button("Login", on_click= lambda: ui.navigate.to("/login"))


create_tables()

ui.run(storage_secret="put-a-long-random-text-here")

# @ui.page("/login")
# def login_page():
#     with ui.card():
#         ui.label("Login")
#         username = ui.input("Username: ", placeholder="Enter your username")
#         password = ui.input("Password: ", password=True, password_toggle_button=True, placeholder="Enter your password")
        
#         def login_click():
#             if not username.value.strip():
#                 return ui.notify("Please enter the username", type="negative")
                
#             elif not password.value.strip():
#                 return ui.notify("Please enter the password", type="negative")

#             ui.notify(f"Username: {username.value}", type="positive")
        
#         login_button = ui.button("Login", on_click=login_click)





# @ui.page("/register")
# def register_page():
#     with ui.card().classes("absolute-center w-96"):
#         ui.label("Create account").classes("text-h5")
#         username = ui.input("Username").classes("w-full")
#         email = ui.input("Email").classes("w-full")
#         password = ui.input("Password", password=True, password_toggle_button=True).classes("w-full")
#         confirm = ui.input("Confirm password", password=True, password_toggle_button=True).classes("w-full")
#         error = ui.label().classes("text-negative")