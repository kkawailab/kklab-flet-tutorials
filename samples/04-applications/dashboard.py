# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "flet[all]>=0.84.0",
#   "flet-charts>=0.84.0",
#   "pandas>=2.2",
#   "matplotlib>=3.8",
# ]
# ///
import io
import flet as ft
import flet_charts as fch
import matplotlib.pyplot as plt
import pandas as pd


CSV = """\
year,gdp,cpi
2018,548.4,100.0
2019,557.9,100.5
2020,539.0,100.5
2021,549.1,100.3
2022,556.4,102.8
2023,569.0,106.3
2024,576.0,108.7
2025,583.3,110.4
"""


def main(page: ft.Page):
    page.title = "Economic dashboard"
    page.theme_mode = ft.ThemeMode.LIGHT

    df = pd.read_csv(io.StringIO(CSV))

    series_sel = ft.Dropdown(
        label="表示する系列",
        value="gdp",
        options=[
            ft.DropdownOption("gdp", "実質 GDP (兆円)"),
            ft.DropdownOption("cpi", "消費者物価指数"),
        ],
    )
    chart_holder = ft.Container(expand=True)

    def draw():
        fig, ax = plt.subplots(figsize=(6, 4))
        col = series_sel.value
        ax.plot(df["year"], df[col], marker="o")
        ax.set_xlabel("Year")
        ax.set_ylabel(col.upper())
        ax.grid(True)
        chart_holder.content = fch.MatplotlibChart(figure=fig, expand=True)
        page.update()

    series_sel.on_select = lambda e: draw()

    page.add(
        ft.Row([series_sel]),
        chart_holder,
        ft.DataTable(
            columns=[ft.DataColumn(ft.Text(c)) for c in df.columns],
            rows=[
                ft.DataRow(cells=[ft.DataCell(ft.Text(str(v))) for v in row])
                for row in df.itertuples(index=False)
            ],
        ),
    )
    draw()


ft.run(main)
