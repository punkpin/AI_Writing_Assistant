import flet as ft
from app.config.settings import settings

def main(page: ft.Page):
    page.title = settings.app_name
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(ft.Text("Hello AI Writing Assiatant ", size=32))

if __name__ == "__main__":
    ft.app(target=main)