# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import asyncio
import flet as ft


async def main(page: ft.Page):
    page.title = "Async demo"

    progress = ft.ProgressBar(width=320, value=0)
    label = ft.Text("0%")

    async def run(e):
        for i in range(0, 101, 5):
            progress.value = i / 100
            label.value = f"{i}%"
            page.update()
            await asyncio.sleep(0.15)

    page.add(progress, label, ft.FilledButton("開始", on_click=run))


ft.run(main)
