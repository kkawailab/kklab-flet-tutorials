# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import re
import flet as ft


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def main(page: ft.Page):
    page.title = "Form validation"

    name = ft.TextField(label="氏名", helper="必須項目")
    email = ft.TextField(label="メールアドレス", helper="example@x.com")
    age = ft.TextField(label="年齢", keyboard_type=ft.KeyboardType.NUMBER)
    msg = ft.Text(color=ft.Colors.RED)

    def submit(e):
        errors = []
        name.error = None
        email.error = None
        age.error = None

        if not name.value.strip():
            name.error = "氏名は必須です"
            errors.append("name")
        if not EMAIL_RE.match(email.value or ""):
            email.error = "メールアドレスの形式が不正"
            errors.append("email")
        try:
            n = int(age.value)
            if n < 0 or n > 150:
                raise ValueError
        except ValueError:
            age.error = "0〜150 の整数を入力してください"
            errors.append("age")

        msg.value = "送信完了" if not errors else ""
        page.update()

    page.add(name, email, age,
             ft.FilledButton("送信", on_click=submit), msg)


ft.run(main)
