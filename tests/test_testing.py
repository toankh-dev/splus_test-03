"""Testing クラスの仕様テスト。"""

from SRC.testing import Testing


def test_testing_run_returns_testing() -> None:
    """Testing.run は固定文字列を返す。"""
    assert Testing().run() == "Testing"
