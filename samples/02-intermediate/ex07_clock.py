# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import asyncio
from datetime import datetime
import flet as ft


async def main(page: ft.Page):
    page.title = "Clock"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    clock = ft.Text(size=48, weight=ft.FontWeight.BOLD)

    async def tick():
        while True:
            clock.value = datetime.now().strftime("%H:%M:%S")
            page.update()
            await asyncio.sleep(1)

    page.add(clock)
    page.run_task(tick)


ft.run(main)
