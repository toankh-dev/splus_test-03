# /tmp/tmpl4eg8csn

設計書(設計IR)から生成されたプロジェクトです。

## セットアップ、起動とテスト

```bash
./setup.sh                    # 依存関係をインストールしてテストを実行
SETUP_ONLY=1 ./setup.sh       # インストールのみ
bash start.sh                 # 3つのrun()結果を表示
```

HTTP APIや画面は設計されていないため、`bash start.sh`は各アプリケーション層クラスの`run()`を順に実行するCLIエントリーポイントです。実行結果は`Testing`、`Debugging`、`MockTest`を各1行で表示します。

ASM-001 (未解決の設計仮定): 3つの`run()`メソッドは固定文字列を返す仕様だけが定義されています。失敗処理、入力、処理目的、結果形式は設計で未確定のため、現実装では引数なしで固定文字列を返します。

Windowsでは `./setup.ps1`(インストールのみは `-SetupOnly`)を使います。

## 環境

- 言語: python
- テスト: `pytest`

## 設計との対応

ソースコード中の `design-id: <ID>` というコメントの `<ID>` は、設計IR(`.design/ir/`)の項目のIDです(クラス、メソッド、API、画面など)。対応表は `.design/generation/trace.json` にあります。
