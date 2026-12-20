from nicegui import app, ui
from arch.presentation.layout import apply_theme
from arch.services.login_service import login_student, AuthenticationError


@ui.page("/login")
def login_page():
    apply_theme()
    ui.button("Home", on_click= lambda: ui.navigate.to("/home"))

    with ui.card().classes("w-96 p-6 gap-4 absolute-center"):
        ui.label("Login").classes("text-2xl font-bold")
        username = ui.input("Username ", placeholder="Enter your username").props("outlined").classes("w-full")
        password = ui.input("Password ", password=True, password_toggle_button=True, placeholder="Enter your password").props("outlined").classes("w-full")
        
        def login_click():
            if not username.value.strip():
                return ui.notify("Please enter the username", type="negative")
                
            elif not password.value.strip():
                return ui.notify("Please enter the password", type="negative")

            try:
                student = login_student(username.value, password.value)
            except AuthenticationError as e:
                return ui.notify(str(e), type="negative")

            app.storage.user["student_id"] = student.id
            app.storage.user["student_username"] = student.username
            password.value = ""
            ui.navigate.to("/dashboard")

            ui.notify(f"Loged in Successfully: {username.value}", type="positive")
        
        login_button = ui.button("Login", on_click=login_click).classes("w-full")

        username.on("keydown.enter", login_click)
        password.on("keydown.enter", login_click)

        ui.link("Don't have an account? Register here", "/register")