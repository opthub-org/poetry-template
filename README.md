# poetry-template

## MAC の環境構築手順

※ Windows の環境構築手順は未対応です。対応の際はぜひ本 README に記載ください。

### 概要

インストール済みの手順は飛ばして進めてください。

1. Homebrew をインストール
2. pyenv をインストール
3. Python をインストール
4. Poetry をインストール
5. Poetry で開発環境を構築

### 手順

本手順は以下の記事を参考に作成しています。

1. [Homebrew→pyenv→Python という流れで Python をインストール（Mac 編）](https://tld.holy.jp/2022/12/07/install-python/)
2. [Poetry をサクッと使い始めてみる](https://qiita.com/ksato9700/items/b893cf1db83605898d8a)
3. [Poetry のインストールと仮想環境作成先の変更](https://medium.com/music-and-technology/poetry%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%A8%E4%BB%AE%E6%83%B3%E7%92%B0%E5%A2%83%E4%BD%9C%E6%88%90%E5%85%88%E3%81%AE%E5%A4%89%E6%9B%B4-96e1bab83725)

---

#### 1. Homebrew をインストール

> Homebrew は macOS（または Linux）用のパッケージマネージャーです。
> コマンドラインからソフトウェアやアプリケーションを簡単にインストール、更新、アンインストールできます。
> 特に、開発環境の構築において、依存関係の解決を自動で行ってくれるため、便利です。

以下のコマンドを実行してインストールしてください。

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

以下を実行してバージョンが表示されたら OK です。

```bash
brew -v
```

---

#### 2. pyenv をインストール

> pyenv とは、Python のバージョンを複数管理できるツールです。
> プロジェクトごとに異なるバージョンの Python を使い分けることができ、開発効率を向上させることができます。

以下のコマンドを実行してインストールしてください。

```bash
brew install pyenv
```

以下を実行してバージョンが表示されたら OK です。

```bash
pyenv --version
```

また、以下のコマンドをコピペして実行してください。
実行すると、pyenv の初期化の設定を `.zshrc` ファイルに書き込むことができます。

```bash
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo 'export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc
```

続いて以下のコマンドをコピペして実行してください。
実行すると、`.zshrc` ファイルの設定を反映させることができます。

```bash
source ~/.zshrc
```

気になる方は以下のコマンドを入力すれば、どのように書き込まれているのか確認できます。

```bash
open ~/.zshrc
```

---

#### 3. pyenv で Python をインストール

本リポジトリでは `.python-version` に記載の通り `Python 3.12.1` を使用します。
以下のコマンドをコピペして実行してください。
※ 実行完了まで 1,2 分かかります

```bash
pyenv install 3.12.1
```

続いて以下のコマンドをコピペして実行し、Python がインストールされたか確認します。

```bash
pyenv versions
```

`*` が付いている行が、現在使用しているバージョンです。
`system` とは、pyenv が管理していない OS 既定（または Homebrew/Anaconda などで既に入っている）Python を指します。

使用するバージョンを変更する場合は `pyenv global x.y.z` か `pyenv local x.y.z` で変更できます。
`global` にすると全体に、`local` にするとそのカレントディレクトリに指定したバージョンが反映されます。

---

#### 4. Poetry をインストール

> Poetry は Python のパッケージマネージャの一つです。
> また、仮想環境の機能も兼ね備えています。
> パッケージのインストールとアップデート、アンインストール、プロジェクトごとの環境構築を一つのツールで行うことができる優れものです。

以下のコマンドを実行します。

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

以下を実行してインストールできたか確認してください。

```bash
poetry --version
```

---

#### 5. Poetry で開発環境を構築

デフォルトだと仮想環境は`~/Library/Caches/pypoetry/virtualenvs/` に作られてしまいます。
リポジトリ配下に `.venv` ファイルを作るために以下を実行します。

```bash
poetry config virtualenvs.in-project true
```

反映されたか否かは以下のコマンドを実行して確認できます。

```bash
poetry config --list
```

以下を実行してパッケージのインストールを行います。

```bash
poetry install
```

以下の手順で、Poetry 環境に接続します。

1. cmd + shift + p でコマンドパレットを立ち上げて `Python: インタープリターを選択` を押下
2. `./.venv/bin/python` と表示されているものを選択
3. `poetry run python pj-name/hello_world.py` を実行
4. fetch した HTML や `Hello World!` が出力されたら OK

---

## トラブルシューティング

※ 随時追加・更新をお願いします。

### `.venv` ファイルが作成されない

以下のコマンドを行う前に仮想環境を作ってしまっていた場合、その環境を削除する必要があります。

```bash
poetry config virtualenvs.in-project true
```

仮想環境の削除方法は以下の通りです。

```bash
poetry env list # 不要な仮想環境を確認
poetry env remove [仮想環境名] # 仮想環境を指定して削除
```

上記を行った上で `poetry install` すれば `.venv` 環境が作成されます。

### Poetry でパッケージを追加/削除したい

各種パッケージを追加する方法は以下のようにします。

```bash
poetry add <PackageName> # <PackageName> の部分にパッケージ名を入れる
poetry add requests      # 例
```

各種パッケージを削除する方法は以下のようにします。

```bash
poetry remove <PackageName> # <PackageName> の部分にパッケージ名を入れる
poetry remove requests      # 例
```

### Poetry で Python のプログラムを実行したい

```bash
poetry run python <python-file>
```

あるいは

```bash
poetry shell
python <python-file>
```

とします。
前者は実行のたびに仮想環境に入り、終わったら元の世界に戻ってくるという実行方法。
後者は一旦仮想世界に入って、行きっぱなしのまま実行するという方法です。

なお、仮想環境では python だけでなく、依存関係で追加したパッケージに含まれるコマンドも実行できます。
例えば、pytest によるユニットテストを実行するには、

```bash
poetry run pytest
```

あるいは

```bash
poetry shell
pytest
```

とすれば良いです。
