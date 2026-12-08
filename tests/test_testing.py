"""Testing クラスの設計仕様を検証します。"""

from SRC.testing import Testing


def test_testing_run_returns_testing() -> None:
    """run は固定文字列 Testing を返します。"""
    assert Testing().run() == "Testing"
