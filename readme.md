# 垃圾分類 AR 挑戰桌遊（MindAR + A-Frame）

一套結合實體桌遊與 WebAR（網頁擴增實境）的垃圾分類互動專案。玩家擲骰走到 AR 挑戰格後，使用手機瀏覽器掃描對應的垃圾圖卡，即可浮現 3D 垃圾模型並彈出單選問答卡片，**免下載 App、無平台授權限制**。

## 專案特色

- **免安裝 App**：純靜態 HTML 網頁（MindAR v1.2.5 + A-Frame v1.5.0），掃描網址即可透過手機瀏覽器遊玩。
- **6 種輕量 3D 模型**：內建 6 個 `.glb` 模型（寶特瓶、鋁罐、紙箱、香蕉皮、破掉的陶瓷杯、玻璃瓶），單檔皆小於 90 KB，手機載入迅速並自動慢速旋轉。
- **防斷線答題介面**：掃描到圖卡後，A/B/C 選擇題面板會固定顯示在螢幕下方；即使手機稍微移開也能安心點擊，作答後立即顯示綠色／紅色回饋與分類說明。
- **實體桌遊配合簡單**：答題不另建複雜計分系統，玩家依題目回饋以紙筆計分即可。

## 檔案結構

```text
ar-board-game/
├── README.md
├── index.html          # AR 場景、3D 模型載入與 6 題互動選擇題網頁
├── targets.mind        # MindAR 編譯後的 6 張圖卡特徵檔（需自行放置）
└── assets/
    ├── bottle.glb      # 卡片 01：寶特瓶
    ├── can.glb         # 卡片 02：鋁罐
    ├── box.glb         # 卡片 03：紙箱
    ├── banana_peel.glb # 卡片 04：香蕉皮
    ├── broken_cup.glb  # 卡片 05：破掉的陶瓷杯
    └── glass_bottle.glb# 卡片 06：玻璃瓶
```

> **提示**：下載後請確認根目錄已有 `targets.mind`。若你還沒放入自己的辨識檔，請先看下方「[重新編譯辨識檔 `targets.mind`](#重新編譯辨識檔-targetsmind)」。

## 快速開始（本地端執行＋手機相機測試）

手機瀏覽器要求 **`https://` 安全連線**才會允許開啟相機（直接開 `http://192.168.x.x` 會被阻擋），建議照以下步驟在電腦本地跑起來並用手機連線：

### 1. 下載專案

從 GitHub 下載 ZIP 並解壓縮，或使用指令 clone：

```bash
git clone <此專案的-GitHub-網址>
cd ar-board-game
```

### 2. 啟動本地網頁伺服器

在專案資料夾開啟終端機（Windows 的 PowerShell／cmd，或 macOS 的 Terminal），執行：

```bash
# Windows / 預設
python -m http.server 8000

# macOS（若找不到 python）
python3 -m http.server 8000
```

> 若使用 VS Code，也可以安裝 **Live Server** 擴充功能，點擊右下角 **Go Live**（預設埠號通常為 `5500`）。**請保持此視窗開啟，不要關閉。**

### 3. 建立臨時 HTTPS 網址給手機連線

再**另開一個終端機視窗**，使用免費免註冊的 [Cloudflare Tunnel](https://www.google.com/search?q=https%3A%2F%2Fdevelopers.cloudflare.com%2Fcloudflare-one%2Fconnections%2Fconnect-networks%2Fdownloads%2F)（`cloudflared`）：

```bash
# 安裝（只需執行一次）
# Windows (PowerShell):
winget install Cloudflare.cloudflared
# macOS (Homebrew):
brew install cloudflared

# 啟動臨時 HTTPS 通道（若用 VS Code Live Server，請將 8000 改為 5500）
cloudflared tunnel --url http://localhost:8000
```

終端機會顯示一串 `https://xxxx-xxxx.trycloudflare.com` 網址。

### 4. 用手機掃描遊玩

1. 用手機開啟上述 `https://...trycloudflare.com` 網址（iPhone 建議使用 **Safari**，Android 建議使用 **Chrome**）。
2. 允許網站使用相機權限。
3. 將鏡頭對準對應的 AR 挑戰卡，即可看到 3D 模型與下方跳出的選擇題。

## 免架設伺服器：直接用 GitHub Pages 部署（推薦）

若不想每次都在電腦開終端機，可直接啟用 GitHub Pages 取得永久 `https://` 網址：

1. 確認倉庫根目錄已包含 `index.html`、`targets.mind` 與 `assets/`。
2. 進入此 GitHub 倉庫的 **Settings → Pages**。
3. 在 **Source** 選擇 **Deploy from a branch**，分支選 `main`、資料夾選 `/ (root)`，點擊 **Save**。
4. 等待 1～2 分鐘取得 `https://<帳號>.github.io/<倉庫名稱>/` 網址，即可將該網址轉成 QR Code 印在桌遊地圖上。

## 重新編譯辨識檔 `targets.mind`

如果你更換了 6 張實體圖卡，請打開 [MindAR Image Targets Compiler](https://hiukim.github.io/mind-ar-js-doc/tools/compile)，**嚴格依照下列順序**拖入 6 張 RGB JPG／PNG 圖片，點擊 **Start** 並下載 `targets.mind` 覆蓋到專案根目錄：

| `targetIndex` | 卡片名稱 | 對應 3D 模型 | 正確分類 |
| :---: | :--- | :--- | :--- |
| `0` | 卡片 01：寶特瓶 | `assets/bottle.glb` | 塑膠類回收 |
| `1` | 卡片 02：鋁罐 | `assets/can.glb` | 金屬類回收 |
| `2` | 卡片 03：紙箱 | `assets/box.glb` | 紙類回收 |
| `3` | 卡片 04：香蕉皮 | `assets/banana_peel.glb` | 廚餘分類 |
| `4` | 卡片 05：破掉的陶瓷杯 | `assets/broken_cup.glb` | 一般垃圾（依當地規定） |
| `5` | 卡片 06：玻璃瓶 | `assets/glass_bottle.glb` | 玻璃類回收 |

**圖卡製作建議**：選擇高對比、細節豐富的滿版圖面，避免大面積純白底與 6 張相似排版；印刷時建議選用**霧面紙張／不上亮膜**，避免燈光反光影響辨識。

## 自訂題目與 3D 模型大小

所有可調整設定都在 `index.html` 中：

- **修改題目／選項／解說**：編輯 `<script>` 區塊內的 `QUIZ_DATA` 陣列（`answerIndex` 為正解索引：`0` = A、`1` = B、`2` = C）。
- **調整 3D 模型位置或大小**：編輯對應 `<a-entity id="target-X">` 內 `<a-gltf-model>` 的 `position="X Y Z"` 與 `scale="X Y Z"`。

## 桌遊搭配規則簡述

- **地圖規格**：A3 大小、共 20 格（起點 1、一般格 8、AR 挑戰格 6、獎勵格 2、懲罰格 2、終點 1）。
- **道具**：一顆六面骰子、2～4 個棋子、6 張 AR 挑戰卡、紙筆計分。
- **流程**：輪流擲骰移動；停在 AR 挑戰格時掃描指定圖卡，答對得 **1 分**。最先抵達終點者額外得 **2 分**，遊戲結束後總分最高者獲勝。

## 常見問題排解

| 問題現象 | 原因與解法 |
| :--- | :--- |
| 畫面顯示「無法啟動 AR 相機」 | 確認手機是使用 `https://` 網址開啟並已允許相機權限，且根目錄確實存在 `targets.mind`。 |
| 掃描圖卡沒有反應 | 確認 `targets.mind` 編譯順序是否與上表一致、環境光線充足、卡片無反光，並保持適當距離讓整張圖卡進入鏡頭。 |
| 掃到卡片 A 卻跳出卡片 B | 兩張圖卡視覺特徵過於相似，建議拉開圖卡配色與背景紋理差異後重新編譯 `targets.mind`。 |
| 3D 模型太暗或比例過大 | 調整 `index.html` 內的 `<a-light>` 亮度與 `<a-gltf-model>` 的 `scale` 數值，儲存後重新整理手機網頁即可。 |
