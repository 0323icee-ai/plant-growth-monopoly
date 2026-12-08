# 植物成長大富翁 — PWA 離線測試版

本專案與原本的 `0323icee-ai/-AR` 完全獨立。

## 已完成（由 GitHub 連接工具提交）

- `manifest.webmanifest` — iOS/Android 加入主畫面
- `sw.js` — 離線快取 Service Worker
- `offline.html` — 尚未快取完成時的提示
- `.github/workflows/deploy-pages.yml` — 自動發布 GitHub Pages
- `scripts/generate_icons.py` — 發布時自動生成所需的 PNG 圖示
- `icons/.gitkeep`、`.nojekyll`

## 唯一尚待上傳的遊戲檔

**請從 `植物成長大富翁_PWA_V29_離線安裝測試包.zip` 解壓縮，只將 `index.html` 上傳到這個儲存庫的根目錄。**

GitHub 網頁操作：儲存庫首頁 → **Add file → Upload files** → 拖入 `index.html` → **Commit changes**。

自動部署工作流程已建立。若首次 Pages 仍未啟用，請至 **Settings → Pages → Build and deployment**，選擇 **GitHub Actions**。完成後網址為：

https://0323icee-ai.github.io/plant-growth-monopoly/

**重要：** 網址必須等 `index.html` 上傳且 Actions 部署成功後才可遊玩。第一次安裝需要網路並下載所有資源；之後可測試飛航模式，但離線快取有可能被手機系統清除。離線相機 QR 掃描和真實 AR 圖卡追蹤仍未完成。
