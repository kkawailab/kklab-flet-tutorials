# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0", "flet-charts>=0.84.0"]
# ///
import math
import flet as ft
import flet_charts as fch


def main(page: ft.Page):
    page.title = "LineChart demo"

    points = [
        fch.LineChartDataPoint(x, math.sin(x / 2))
        for x in range(0, 21)
    ]
    chart = fch.LineChart(
        data_series=[
            fch.LineChartData(
                points=points,
                stroke_width=3,
                color=ft.Colors.INDIGO,
                curved=True,
                rounded_stroke_cap=True,
            )
        ],
        min_x=0, max_x=20,
        min_y=-1.2, max_y=1.2,
        expand=True,
    )

    page.add(chart)


ft.run(main)
