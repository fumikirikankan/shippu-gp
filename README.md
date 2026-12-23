# 疾風グランプリ

乗り物を選んで走る、アイテムとジャンプのレーシングゲームです。
登録やログインはなく、パスワードやカード番号などの入力を求めることもありません。

遊ぶ: https://fumikirikankan.github.io/shippu-gp/

- `docs/` 公開されるファイル（`build.py` が自動で作るので直接編集しない）
- `src/game/index.html` ゲーム本体
- `src/app/` ホーム画面への追加、オフライン、自動更新
- `tests/app_test.py` オフラインと更新の動作確認

更新の手順: `src/` を直す → `python3 build.py` → `python3 tests/app_test.py` → コミットして push

Dela Gothic One、Zen Kaku Gothic New、Barlow Condensed（いずれも SIL OFL）を使用しています。ライセンス文は `src/vendor/fonts/` にあります。
