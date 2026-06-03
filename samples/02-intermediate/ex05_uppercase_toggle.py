# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Uppercase toggle"

    source = ft.TextField(label="テキスト", value="Hello Flet")
    output = ft.Text(size=24)
    toggle = ft.Switch(label="大文字で表示", value=False)

    def refresh(e=None):
        text = source.value or ""
        output.value = text.upper() if toggle.value else text
        page.update()

    source.on_change = refresh
    toggle.on_change = refresh
    page.add(source, toggle, output)
    refresh()


ft.run(main)
