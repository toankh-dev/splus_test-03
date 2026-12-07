#!/usr/bin/env bash
# アプリケーションの最小起動スクリプトです。
set -euo pipefail
cd "$(dirname "$0")"

python - <<'PY'
from SRC.debugging import Debugging
from SRC.testing import Testing

print(Testing().run())
print(Debugging().run())
PY
