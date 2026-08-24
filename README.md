# ポータブルソフト更新確認

## 初回設定
1. GitHubで空のリポジトリを作成します。ブランチは `main` にします。
2. ZIPを展開し、中身をすべてアップロードします。`.github` フォルダも必要です。
3. `Settings` → `Pages` → `Source` で **GitHub Actions** を選びます。
4. `Settings` → `Actions` → `General` → `Workflow permissions` で **Read and write permissions** を選びます。
5. `Actions` → `更新日一覧を公開` → `Run workflow` を実行します。

## ソフトの追加
`Actions` → `ソフトを追加` → `Run workflow` で、ソフト名と次の形式のURLを入力します。

```text
https://github.com/owner/repository/releases
```

追加後、ページは自動更新されます。毎日午前6時ごろ（日本時間）にも自動確認します。

## 注意
GitHub Releasesを使う公開リポジトリ専用です。最新のAtom項目の日付を表示するため、ベータ版の日付が表示される場合があります。ダウンロードや更新処理は行いません。削除は `software.json` をGitHub上で編集してください。
