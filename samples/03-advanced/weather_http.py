# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0", "httpx>=0.27"]
# ///
import httpx
import flet as ft


URL = "https://api.open-meteo.com/v1/forecast"


async def main(page: ft.Page):
    page.title = "Weather"

    lat = ft.TextField(label="緯度", value="35.18")
    lon = ft.TextField(label="経度", value="136.91")
    result = ft.Text(selectable=True)

    async def fetch(e):
        result.value = "取得中..."
        page.update()
        async with httpx.AsyncClient(timeout=10) as cli:
            r = await cli.get(URL, params={
                "latitude": lat.value,
                "longitude": lon.value,
                "current": "temperature_2m,wind_speed_10m",
            })
        if r.status_code == 200:
            cw = r.json()["current"]
            result.value = (
                f"気温: {cw['temperature_2m']} °C\n"
                f"風速: {cw['wind_speed_10m']} km/h"
            )
        else:
            result.value = f"エラー: {r.status_code}"
        page.update()

    page.add(lat, lon,
             ft.FilledButton("取得", on_click=fetch),
             result)


ft.run(main)
