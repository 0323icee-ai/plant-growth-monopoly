# 植物成長大富翁

這是《植物成長大富翁》PWA 離線教學遊戲的獨立儲存庫，不影響原本的 `-AR` 專案。

## 上線前剩餘步驟

已完成：`manifest.webmanifest`、`sw.js`、`offline.html`、`.nojekyll`。

**尚需一次性上傳 V2.9 測試包中的遊戲與圖示：**

- 根目錄 `index.html`
- `icons/icon-192.png`
- `icons/icon-512.png`
- `icons/apple-touch-icon.png`

在 GitHub 按 **Add file → Upload files**，上傳 `index.html`，並在 GitHub 的 `icons` 子目錄內上傳三張 PNG 圖示。務必保留正確路徑。

完成後，進入 **Settings → Pages → Deploy from a branch → main / (root) → Save**。網站發布成功後網址為 `https://0323icee-ai.github.io/plant-growth-monopoly/`。

iPhone 首次使用 Safari 連網開啟網站，分享 → 加入主畫面。確認首次快取成功後可測試飛航模式。iOS 可能清除快取，並非永久保證。

目前是測試版，QR 相機掃描與真實 AR 圖卡追蹤尚未完成。
