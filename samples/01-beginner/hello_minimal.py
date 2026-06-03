# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "flet[all]>=0.84.0",
# ]
# ///

import flet as ft

def main(page: ft.Page):
    page.add(ft.Text("Hello, Flet!"))

ft.run(main)
