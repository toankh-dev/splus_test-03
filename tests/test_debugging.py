"""Debuggingクラスの設計仕様を検証します。"""

from SRC.debugging import Debugging


def test_debugging_run_returns_fixed_string() -> None:
    """Debugging.run()が固定文字列を返すことを検証します。"""
    result = Debugging().run()

    assert result == "Debugging"
    assert isinstance(result, str)
