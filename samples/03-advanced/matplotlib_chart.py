# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "flet[all]>=0.84.0",
#   "flet-charts>=0.84.0",
#   "matplotlib>=3.8",
#   "numpy>=1.26",
# ]
# ///
import flet as ft
import flet_charts as fch
import matplotlib.pyplot as plt
import numpy as np


def main(page: ft.Page):
    page.title = "Matplotlib demo"

    fig, ax = plt.subplots()
    x = np.linspace(0, 2 * np.pi, 200)
    ax.plot(x, np.sin(x), label="sin")
    ax.plot(x, np.cos(x), label="cos")
    ax.legend()
    ax.grid(True)

    page.add(fch.MatplotlibChart(figure=fig, expand=True))


ft.run(main)
