"""Mock-test application component that returns its fixed status string."""
from __future__ import annotations



# design-id: CLS-003
class MockTest:
    """モックテストを表す固定文字列を返すアプリケーション層の具象クラスです。"""

    # design-id: CLS-003.MTH-01
    def run(self) -> str:
        """このメソッドの流れは以下になります。
1. 固定文字列「MockTest」を返します。

        戻り値: str
        """
        return "MockTest"
