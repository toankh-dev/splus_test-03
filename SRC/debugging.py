"""Debugging application component that returns its fixed status string."""
from __future__ import annotations



# design-id: CLS-002
class Debugging:
    """デバッグを表す固定文字列を返す独立した具象クラスです。永続化や他クラスへの依存を持たず、呼び出しごとに同じ文字列を返します。"""

    # design-id: CLS-002.MTH-01
    def run(self) -> str:
        """このメソッドの流れは以下になります。
1. 固定文字列「Debugging」を返します。

        戻り値: str
        """
        return "Debugging"
