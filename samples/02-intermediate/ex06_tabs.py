# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Tabs demo"

    page.add(
        ft.Tabs(
            selected_index=0,
            animation_duration=200,
            length=3,
            expand=1,
            content=ft.Column(
                expand=True,
                controls=[
                    ft.TabBar(
                        tabs=[
                            ft.Tab(label="概要", icon=ft.Icons.INFO),
                            ft.Tab(label="入力", icon=ft.Icons.EDIT),
                            ft.Tab(label="設定", icon=ft.Icons.SETTINGS),
                        ]
                    ),
                    ft.TabBarView(
                        expand=True,
                        controls=[
                            ft.Container(
                                padding=20,
                                content=ft.Text("概要タブの内容です。"),
                            ),
                            ft.Container(
                                padding=20,
                                content=ft.TextField(label="メモ"),
                            ),
                            ft.Container(
                                padding=20,
                                content=ft.Switch(label="通知を有効化"),
                            ),
                        ],
                    ),
                ],
            ),
        )
    )


ft.run(main)
