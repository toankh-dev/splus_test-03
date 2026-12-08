"""Debugging クラスの設計仕様を検証します。"""

from SRC.debugging import Debugging


def test_debugging_run_returns_debugging() -> None:
    """run は固定文字列 Debugging を返します。"""
    assert Debugging().run() == "Debugging"
