# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


class Message:
    def __init__(self, user: str, text: str):
        self.user = user
        self.text = text


class ChatMessage(ft.Row):
    def __init__(self, msg: Message):
        super().__init__()
        is_user = msg.user == "You"
        self.alignment = (ft.MainAxisAlignment.END
                          if is_user else ft.MainAxisAlignment.START)
        self.controls = [
            ft.Container(
                content=ft.Column([
                    ft.Text(msg.user, size=12, color=ft.Colors.GREY_700),
                    ft.Text(msg.text, selectable=True),
                ]),
                padding=10,
                bgcolor=(ft.Colors.BLUE_50 if is_user else ft.Colors.GREY_100),
                border_radius=10,
                width=320,
            )
        ]


def main(page: ft.Page):
    page.title = "Chat"
    page.theme_mode = ft.ThemeMode.LIGHT

    chat = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, spacing=8)
    entry = ft.TextField(hint_text="メッセージを入力", expand=True,
                         on_submit=lambda e: send(None))

    def send(_):
        text = entry.value.strip()
        if not text:
            return
        chat.controls.append(ChatMessage(Message("You", text)))
        # 簡単なエコー応答
        chat.controls.append(ChatMessage(Message("Bot", f"あなたは「{text}」と書きました")))
        entry.value = ""
        page.update()

    page.add(
        ft.Container(chat, expand=True, padding=10,
                     bgcolor=ft.Colors.WHITE),
        ft.Row([entry, ft.IconButton(ft.Icons.SEND, on_click=send)]),
    )


ft.run(main)
