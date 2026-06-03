# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


async def main(page: ft.Page):
    page.title = "Persistent counter"

    prefs = ft.SharedPreferences()
    key = "tutorial.count"
    count = await prefs.get(key) or 0
    label = ft.Text(f"{count}", size=48)

    async def add(e):
        nonlocal count
        count += 1
        await prefs.set(key, count)
        page.session.store.set("last_count", count)
        label.value = str(count)
        page.update()

    page.add(label, ft.FilledButton("＋1", on_click=add))


ft.run(main)
