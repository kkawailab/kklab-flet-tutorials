# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    selected = ft.Text()

    async def pick_files(e):
        files = await ft.FilePicker().pick_files(allow_multiple=True)
        if files:
            selected.value = "\n".join(
                f.path or f.name for f in files
            )
        else:
            selected.value = "（キャンセル）"
        page.update()

    page.add(
        ft.FilledButton("ファイルを選ぶ",
                        on_click=pick_files),
        selected,
    )


ft.run(main)
