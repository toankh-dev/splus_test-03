# Python 固定文字列サンプル

設計書から生成された、標準ライブラリだけで動作する小さな Python プロジェクトです。`SRC` パッケージには `Testing`、`Debugging`、`MockTest` の独立したアプリケーション層クラスがあります。

## セットアップとテスト

```bash
SETUP_ONLY=1 bash setup.sh  # 依存関係のインストールだけ
bash setup.sh               # インストール後にテストを実行
bash start.sh               # 3つのクラスをCLIから実行
```

## 環境

- 言語: Python
- テスト: pytest
- 実行時依存関係: なし（`requirements.txt` は空です）
- 設定: 実行時環境変数は不要です。

## 設計との対応

ソースコード中の `design-id: <ID>` コメントは、設計IRのクラス・メソッド項目との対応を示します。テストは設計された固定文字列の戻り値を検証します。
