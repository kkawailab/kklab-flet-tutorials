# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


class Calculator:
    def __init__(self):
        self.expr = ""
        self.display = ft.Text("0", size=42, text_align=ft.TextAlign.RIGHT,
                               weight=ft.FontWeight.BOLD)

    def press(self, key: str):
        if key == "C":
            self.expr = ""
        elif key == "=":
            try:
                # デモ用。実アプリでは専用パーサで式を評価する。
                safe = (
                    len(self.expr) <= 80
                    and "**" not in self.expr
                    and all(c in "0123456789.+-*/()" for c in self.expr)
                )
                if safe:
                    self.expr = str(eval(self.expr, {"__builtins__": {}}, {}))
                else:
                    self.expr = "Err"
            except Exception:
                self.expr = "Err"
        else:
            if self.expr in ("0", "Err"):
                self.expr = ""
            self.expr += key
        self.display.value = self.expr or "0"


def main(page: ft.Page):
    page.title = "Calculator"
    page.window.width = 320
    page.window.height = 440
    page.theme_mode = ft.ThemeMode.DARK

    calc = Calculator()

    def click(e):
        calc.press(e.control.data)
        page.update()

    def btn(label, color=None, expand=1):
        return ft.FilledButton(
            label, data=label, on_click=click,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8),
                bgcolor=color,
            ),
            expand=expand,
        )

    rows = [
        ["C", "(", ")", "/"],
        ["7", "8", "9", "*"],
        ["4", "5", "6", "-"],
        ["1", "2", "3", "+"],
        ["0", ".", "="],
    ]

    grid = ft.Column(
        controls=[
            ft.Container(
                content=calc.display,
                alignment=ft.Alignment(1, 0),
                padding=16,
                height=90,
            ),
        ]
    )

    for row in rows:
        grid.controls.append(
            ft.Row(controls=[btn(k) for k in row], spacing=6)
        )

    page.add(grid)


ft.run(main)
