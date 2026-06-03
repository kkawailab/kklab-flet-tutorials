# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Name and age"

    name = ft.TextField(label="名前", hint_text="例：山田")
    age = ft.TextField(label="年齢", width=160,
                       keyboard_type=ft.KeyboardType.NUMBER)
    result = ft.Text(size=20)

    def show(e):
        n = (name.value or "").strip()
        a = (age.value or "").strip()
        if not n or not a:
            result.value = "名前と年齢を入力してください"
            result.color = ft.Colors.RED
        else:
            result.value = f"{n}さんは {a} 歳です"
            result.color = ft.Colors.BLACK
        page.update()

    page.add(name, age, ft.FilledButton("表示", on_click=show), result)


ft.run(main)
