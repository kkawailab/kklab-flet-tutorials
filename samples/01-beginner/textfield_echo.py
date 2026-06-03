# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    name = ft.TextField(label="お名前", hint_text="例：太郎")
    greeting = ft.Text()

    def hello(e):
        greeting.value = f"こんにちは，{name.value} さん！"
        page.update()

    page.add(name, ft.Button("挨拶する", on_click=hello), greeting)


ft.run(main)
