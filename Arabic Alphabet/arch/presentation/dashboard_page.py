from nicegui import app, ui

@ui.page("/dashboard")
def dashboard_page():
    with ui.card():
        ui.label("Dashboard")
        ui.label(f"Welcome, {app.storage.user.get('student_username')}")