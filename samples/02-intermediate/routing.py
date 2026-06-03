# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Routing demo"

    def route_change(e: ft.RouteChangeEvent | None = None):
        page.views.clear()
        page.views.append(
            ft.View(
                route="/",
                controls=[
                    ft.AppBar(title=ft.Text("ホーム")),
                    ft.Button("詳細へ",
                              on_click=lambda _: page.navigate("/details")),
                ],
            )
        )
        if page.route == "/details":
            page.views.append(
                ft.View(
                    route="/details",
                    controls=[
                        ft.AppBar(title=ft.Text("詳細"),
                                  bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST),
                        ft.Text("ここは詳細ページです", size=22),
                        ft.OutlinedButton("戻る",
                                          on_click=lambda _: page.navigate("/")),
                    ],
                )
            )
        page.update()

    def view_pop(e: ft.ViewPopEvent):
        if e.view is not None:
            page.views.remove(e.view)
        top = page.views[-1]
        page.navigate(top.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()


ft.run(main)
