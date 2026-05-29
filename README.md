# KKLab Animation

散らばったブロックが「KKLab」のロゴに集合する [Flet](https://flet.dev/) アプリ。公式の Flet animation サンプルを改変したものです。

公開先: https://katzkawai.org/kklab-flet-animation/

---

## ローカルで動かす

```bash
uv run main.py
```

Linux で画面がうまく出ない場合（Wayland 環境など）は X11 を強制すると安定します:

```bash
GDK_BACKEND=x11 LIBGL_ALWAYS_SOFTWARE=1 uv run flet run -d main.py
```

`-d` を付けるとファイル保存時にホットリロードされます。

---

## GitHub Pages で公開する手順（初心者向け）

このリポジトリは GitHub Pages にデプロイされています。同じことを最初からやる手順を順を追って説明します。

### 用意するもの

- [uv](https://docs.astral.sh/uv/) — Python パッケージマネージャ
- [gh](https://cli.github.com/) — GitHub CLI（`gh auth login` で事前ログイン）
- git
- Flet 本体は `uv run` 経由で自動的に入るので別途インストール不要

### 全体の流れ

1. ローカルで git リポジトリを作る
2. GitHub にパブリックリポジトリを作って push する
3. `flet publish` で Web 版（静的ファイル）をビルドする
4. ビルド成果物を `gh-pages` ブランチに置く
5. GitHub Pages を有効にする

---

### ステップ 1: ローカル git リポジトリ

```bash
cd <あなたのプロジェクトフォルダ>
git init
git add .gitignore main.py pyproject.toml uv.lock
git commit -m "Initial commit"
```

`.gitignore` の例:

```
.venv/
build/
dist/
__pycache__/
*.pyc
.DS_Store
```

### ステップ 2: GitHub にリポジトリを作って push

`gh` を使うとブラウザを開かずに完結します。

```bash
gh repo create kklab-flet-animation --public --source=. --push \
  --description "Flet KKLab logo animation"
```

- `--public` を必ず付けます（GitHub Pages を無料で公開するにはパブリックレポジトリが必要）
- `--source=.` で今いるフォルダをそのままリモートに送ります

成功すると `https://github.com/<ユーザー名>/kklab-flet-animation` が作成されます。

### ステップ 3: Web 版をビルド

Flet には 2 種類のビルドコマンドがあります。

| コマンド | 必要なもの | 出力先 |
|---|---|---|
| `flet build web` | Flutter SDK（数 GB） | `build/web/` |
| `flet publish` | なし（Pyodide を使う） | `dist/` |

**初心者は `flet publish` がおすすめ**。Flutter SDK のインストールが不要で、Python コードはブラウザ内の Pyodide で動きます。

```bash
uv run flet publish \
  --base-url kklab-flet-animation \
  --app-name "KKLab Animation" \
  --app-description "Pixel-art KKLab logo animation built with Flet" \
  main.py
```

ポイント:

- **`--base-url kklab-flet-animation` が超重要**。GitHub Pages はあなたのアプリを `https://<ユーザー名>.github.io/<リポ名>/` の **サブパス** で配信します。このオプションを忘れると、JavaScript/WASM ファイルへのパスが壊れて真っ白なページになります。値はリポジトリ名と同じにします。
- 出力は `dist/` フォルダ。サイズは 60〜70MB 程度（Pyodide ランタイム込み）。
- 初回起動はブラウザで数〜十数秒かかります（Python ランタイムをダウンロードして起動するため）。

### ステップ 4: `gh-pages` ブランチを作ってデプロイ

`dist/` の中身を `gh-pages` という専用ブランチのルートに置きます。main ブランチを汚さないために、別フォルダにクローンしてやるのが安全です。

```bash
# 1. リポジトリを別の場所にもう一度クローン
git clone https://github.com/<ユーザー名>/kklab-flet-animation.git /tmp/gh-pages-work
cd /tmp/gh-pages-work

# 2. 履歴のない空のブランチを作る
git checkout --orphan gh-pages

# 3. クローンで持ってきたファイルを全部消す（履歴は残る）
git rm -rf .

# 4. ビルド済みの dist/ の中身をここにコピー
cp -r <元のプロジェクトの絶対パス>/dist/. .

# 5. .nojekyll を置く（GitHub Pages がファイルを Jekyll で加工しないようにする）
touch .nojekyll

# 6. コミットして push
git add -A
git commit -m "Deploy to GitHub Pages"
git push -u origin gh-pages

# 7. 後片付け
cd -
rm -rf /tmp/gh-pages-work
```

`.nojekyll` を忘れるとアンダースコアで始まるファイル（`_app/` など）が無視されることがあるので、おまじないとして必ず置きましょう。

### ステップ 5: GitHub Pages を有効化

`gh-pages` ブランチから配信するように設定します。

```bash
gh api -X POST repos/<ユーザー名>/kklab-flet-animation/pages \
  -f source[branch]=gh-pages \
  -f source[path]=/
```

`409 Conflict (already enabled)` と出た場合は既に有効化済みなので問題ありません。

設定確認と公開 URL の取得:

```bash
gh api repos/<ユーザー名>/kklab-flet-animation/pages
```

`status` が `built` になれば完了。`html_url` が公開 URL です。デフォルトでは `https://<ユーザー名>.github.io/kklab-flet-animation/` になります。

初回は 1〜2 分かかることがあります。

---

## 更新方法（2 回目以降）

コードを編集して main にコミット → ビルド → `gh-pages` へ push、という流れです。

```bash
# 1. main 側の変更をコミット
git add main.py
git commit -m "Update something"
git push

# 2. 再ビルド
uv run flet publish --base-url kklab-flet-animation main.py

# 3. dist/ を gh-pages に反映
git clone https://github.com/<ユーザー名>/kklab-flet-animation.git /tmp/gh-pages-work
cd /tmp/gh-pages-work
git checkout gh-pages
git rm -rf .
cp -r <元のプロジェクトの絶対パス>/dist/. .
touch .nojekyll
git add -A
git commit -m "Redeploy"
git push
cd -
rm -rf /tmp/gh-pages-work
```

毎回 3 つ目を手で打つのが面倒なら、GitHub Actions で自動化するのが次のステップです（main への push をトリガーに `flet publish` → `gh-pages` へ自動デプロイ）。

---

## トラブルシューティング

| 症状 | 原因 / 対処 |
|---|---|
| 公開 URL が真っ白、コンソールに 404 だらけ | `--base-url` を指定し忘れている。リポ名と合わせて再ビルド |
| `flet publish` がエラーで止まる | `uv sync` で依存を入れ直し、`uv run flet doctor` で環境確認 |
| ローカルでウィンドウが出ない | Linux なら `GDK_BACKEND=x11 LIBGL_ALWAYS_SOFTWARE=1` を付ける |
| `gh repo create` が `Name already exists` | 同名リポが既にある。別名を付けるか、既存リポを使う |
| Pages が `building` のまま | 数分待つ。それでも変わらなければ Actions タブでビルドログを確認 |
