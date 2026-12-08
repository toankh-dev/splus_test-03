#!/usr/bin/env bash
# 設計されたアプリケーション層クラスを実行する最小のCLIランチャーです。
set -euo pipefail
cd "$(dirname "$0")"

python - <<'PY'
from SRC.debugging import Debugging
from SRC.mock_test import MockTest
from SRC.testing import Testing

for application in (Testing(), Debugging(), MockTest()):
    print(application.run())
PY
