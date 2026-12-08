"""Testingクラスの設計仕様を検証します。"""

from SRC.testing import Testing


def test_testing_run_returns_fixed_string() -> None:
    """Testing.run()が固定文字列を返すことを検証します。"""
    result = Testing().run()

    assert result == "Testing"
    assert isinstance(result, str)
