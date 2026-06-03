# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Checkbox validation"

    status = ft.Text()
    submit = ft.FilledButton("送信", disabled=True)
    checks = [
        ft.Checkbox(label="利用規約に同意"),
        ft.Checkbox(label="メールを受け取る"),
        ft.Checkbox(label="サンプルデータを使う"),
    ]

    def refresh(e=None):
        submit.disabled = not any(c.value for c in checks)
        page.update()

    def send(e):
        selected = [c.label for c in checks if c.value]
        status.value = "選択：" + "、".join(selected)
        page.update()

    for c in checks:
        c.on_change = refresh
    submit.on_click = send

    page.add(*checks, submit, status)


ft.run(main)
