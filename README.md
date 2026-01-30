# VISIQ Academy LP (Vercel Optimized)

このプロジェクトは、VISIQ AcademyのランディングページをVercelで確実にデプロイできるように最適化したバージョンです。

## 変更点

1. **プロジェクト構造のフラット化**
   - 以前の `client/` ディレクトリの中身をルート直下に移動しました。
   - これにより、Vercelの `Root Directory` 設定が不要になり、デフォルト設定でデプロイ可能になりました。

2. **画像アセットの修正**
   - Base64埋め込みを廃止し、`public/images/` 配下のWebP画像を直接参照するように変更しました。
   - これにより `ReferenceError: logoBase64 is not defined` エラーが解消されました。

3. **ルーティング設定の追加**
   - `vercel.json` を追加し、SPA（Single Page Application）のリロード時に404エラーにならないよう設定しました。

## ローカルでの起動方法

```bash
# 依存関係のインストール
pnpm install

# 開発サーバーの起動
pnpm dev
```

## Vercelへのデプロイ方法

1. このリポジトリをGitHubにプッシュします。
2. Vercelのダッシュボードで「Add New Project」を選択し、このリポジトリをインポートします。
3. **Framework Preset** は `Vite` が自動選択されるはずです。
4. **Root Directory** は空欄（デフォルト）のままでOKです。
5. **Build Command** (`vite build`) と **Output Directory** (`dist`) もデフォルトのままでOKです。
6. 「Deploy」ボタンをクリックします。

## 注意事項

- `server/` ディレクトリにあったバックエンドコードは、今回のフロントエンド公開用構成からは除外されています。
- リンク先が存在しないページについては、プレースホルダー（準備中）として実装されています。
