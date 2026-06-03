# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


SAMPLE = """\
# メモ

これは **Flet** で書いた *Markdown* メモアプリです。

- 左で編集
- 右でプレビュー

```python
print("hello")
```
"""


def main(page: ft.Page):
    page.title = "Markdown memo"
    page.window.width = 1000
    page.window.height = 600

    editor = ft.TextField(
        value=SAMPLE,
        multiline=True,
        expand=True,
        text_style=ft.TextStyle(font_family="Courier"),
        border_color=ft.Colors.TRANSPARENT,
    )

    preview = ft.Markdown(
        SAMPLE,
        selectable=True,
        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
        code_theme="atom-one-dark",
    )

    def on_change(e):
        preview.value = editor.value
        page.update()

    editor.on_change = on_change

    page.add(
        ft.Row(
            expand=True,
            controls=[
                ft.Container(editor, expand=1, padding=12,
                             bgcolor=ft.Colors.GREY_100),
                ft.VerticalDivider(width=1),
                ft.Container(preview, expand=1, padding=12),
            ],
        )
    )


ft.run(main)
