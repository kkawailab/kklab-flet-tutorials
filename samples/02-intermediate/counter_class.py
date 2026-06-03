# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


class Counter:
    def __init__(self, page: ft.Page):
        self.page = page
        self.value = 0
        self.display = ft.Text(str(self.value), size=48)
        self.controls = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.display,
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.IconButton(ft.Icons.REMOVE, on_click=self.dec),
                        ft.IconButton(ft.Icons.ADD, on_click=self.inc),
                    ],
                ),
            ],
        )

    def inc(self, e):
        self.value += 1
        self._refresh()

    def dec(self, e):
        self.value -= 1
        self._refresh()

    def _refresh(self):
        self.display.value = str(self.value)
        self.page.update()


def main(page: ft.Page):
    counter = Counter(page)
    page.add(counter.controls)


ft.run(main)
