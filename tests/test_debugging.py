"""Debugging クラスの仕様テスト。"""

from SRC.debugging import Debugging


def test_debugging_run_returns_debugging() -> None:
    """Debugging.run は固定文字列を返す。"""
    assert Debugging().run() == "Debugging"
