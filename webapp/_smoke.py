# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "flet[all]>=0.84.0",
#   "flet-charts>=0.84.0",
#   "pandas>=2.2",
#   "matplotlib>=3.8",
# ]
# ///
"""各 View ビルダーが現行 Flet で例外なく構築できるかを確認する簡易テスト。"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "tut_main", Path(__file__).with_name("main.py")
)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class FakePage:
    """ビルダーが build 時に呼ぶ最小限のメソッドだけを備えたダミー Page。"""
    def __init__(self):
        self.views = []
        self.title = ""
        self.theme_mode = None
        self.route = "/"

    def update(self):
        pass

    def navigate(self, route):
        pass


builders = {
    "home": m.view_home,
    "counter": m.view_counter,
    "theme": m.view_theme,
    "todo": m.view_todo,
    "calc": m.view_calc,
    "memo": m.view_memo,
    "dashboard": m.view_dashboard,
    "chat": m.view_chat,
}

failed = False
for name, fn in builders.items():
    try:
        view = fn(FakePage())
        assert view.route, f"{name}: route 未設定"
        print(f"OK   {name:10s} -> route={view.route}")
    except Exception as exc:  # noqa: BLE001
        failed = True
        print(f"FAIL {name:10s} -> {type(exc).__name__}: {exc}")

print("ROUTES:", sorted(m.ROUTES))
sys.exit(1 if failed else 0)
