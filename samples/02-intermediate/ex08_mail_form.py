# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Mail form"

    email = ft.TextField(label="メールアドレス", width=360)

    def submit(e):
        email.error = None
        if "@" not in (email.value or ""):
            email.error = "メールアドレスに @ が必要です"
            page.update()
            return
        page.show_dialog(ft.SnackBar(ft.Text("送信しました")))

    page.add(email, ft.FilledButton("送信", on_click=submit))


ft.run(main)
