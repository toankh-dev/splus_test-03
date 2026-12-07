# Python code generation project

設計書(設計IR)から生成されたプロジェクトです。実行時依存関係を持たない、テスト用の最小Pythonアプリケーションです。

## セットアップとテスト

```bash
./setup.sh        # 依存関係をインストールしてテストを実行
SETUP_ONLY=1 ./setup.sh   # インストールのみ
bash start.sh              # アプリケーションを起動
```

Windowsでは `./setup.ps1`(インストールのみは `-SetupOnly`)を使います。

## 環境

- 言語: python
- テスト: `pytest`
- 起動: `bash start.sh`

`start.sh` は `Testing.run()` と `Debugging.run()` の結果を1行ずつ標準出力へ表示します。

## 未確定事項

- **ASSUMPTION ASM-001 (high):** 設計では3つの `run()` メソッドのシグネチャのみが指定され、責務・入力・必要な状態・戻り値形式・失敗時の挙動が未定義でした。現時点では、`Testing.run()` は `"Testing"`、`Debugging.run()` は `"Debugging"` を返す副作用のないメソッドとして扱います。残るrunメソッドについても、仕様が提供されるまでは同様に明示された固定文字列の契約を優先します。

## 設計との対応

ソースコード中の `design-id: <ID>` というコメントの `<ID>` は、設計IR(`.design/ir/`)の項目のIDです(クラス、メソッド、API、画面など)。対応表は `.design/generation/trace.json` にあります。
