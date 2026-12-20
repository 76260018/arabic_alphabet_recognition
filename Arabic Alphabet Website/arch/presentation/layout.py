from nicegui import app, ui


PAGE_BG = "#0b0b14"
CARD_BG = "#13131f"
BORDER = "#262638"
ACCENT = "#8b5cf6"
TEXT = "#e5e7eb"


def apply_theme():
    ui.dark_mode(True)
    ui.colors(primary=ACCENT)

    ui.add_css(f"""
        body, .body--dark, .q-layout, .q-page {{
            background-color: {PAGE_BG} !important;
            color: {TEXT};
        }}

        .q-card {{
            background-color: {CARD_BG} !important;
            border: 1px solid {BORDER};
            border-radius: 12px;
            box-shadow: none;
        }}

        .q-btn:not(.q-btn--flat):not(.q-btn--outline) {{
            background-color: {ACCENT} !important;
            color: white !important;
            border-radius: 8px;
        }}

        .q-drawer {{
            background-color: {CARD_BG} !important;
            border-right: 1px solid {BORDER};
        }}

        .q-header {{
            background-color: {CARD_BG} !important;
            border-bottom: 1px solid {BORDER};
            color: {TEXT};
        }}

                .q-uploader {{
            background-color: transparent !important;
            border: 2px dashed {BORDER};
            border-radius: 12px;
            box-shadow: none;
        }}
        .q-uploader__header {{
            background-color: transparent !important;
            color: {TEXT};
        }}
        .q-uploader__list {{
            background-color: transparent !important;
            min-height: 120px;
        }}
        .q-uploader__subtitle {{
            display: none;
        }}
    """)


def sidebar(active):
    def logout_click():
        app.storage.user.clear()
        ui.navigate.to("/home")

    items = [
        ("Dashboard", "dashboard", "/dashboard"),
        ("Recognize a letter", "upload", "/recognize"),
        ("My history", "history", "/history"),
    ]

    with ui.left_drawer(fixed=True).props("width=240").classes("p-4 gap-2") as drawer:
        for label, icon, path in items:
            props = "align=left no-caps" if label == active else "flat align=left no-caps"
            ui.button(label, icon=icon, on_click=lambda p=path: ui.navigate.to(p)).props(props).classes("w-full")
        ui.space()
        ui.button("Logout", icon="logout", on_click=logout_click).props("flat align=left no-caps").classes("w-full")

    with ui.header().classes("items-center gap-4 px-4 py-2"):
        ui.button(icon="menu", on_click=drawer.toggle).props("flat round")
        ui.label("Arabic Alphabet").classes("text-xl font-bold")