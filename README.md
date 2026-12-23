# 半導體情報站：台積電供應鏈與公司切入點

互動式靜態網站，整理台積電全球產能配置、先進封裝、上下游供應鏈，以及公司在半導體的切入機會，並每日更新情報。不需要任何建置工具，直接放上 GitHub Pages 即可。

## 網站內容

| 分頁 | 互動功能 |
|---|---|
| 總覽 | 結論、關鍵數字、五個重點、最新一期情報 |
| 先進封裝產能地圖 | 可縮放地圖（看台灣／看全球）；依類型（台積電封裝／日月光／矽品／載板廠／公司相關，台積電晶圓廠預設隱藏）、地區、狀態篩選；搜尋；點選看地址、產能與來源；各公司產能一覽表 |
| 先進封裝 | CoWoS 月產能區間圖、客戶配置、CoPoS 進度 |
| 供應鏈 | 可篩選、搜尋、排序的上下游廠商表 |
| 產業價值鏈 | 平面圖／3D 立體圖切換（3D 可旋轉縮放，方塊高度代表切入程度）；上中下游 18 個環節，標出公司切入點與程度；點選看代表廠商與切入理由 |
| 公司切入點 | 可點選的 2×2 評估矩陣、現況盤點、風險、追蹤清單（勾選狀態存在瀏覽器） |
| 技能津貼 | 102 項先進封裝與光電單一技能分 12 大類，主管勾選願意提供津貼加碼的技能，清單沒有的技能可在獨立的「其他」區自行新增；每項附 104 職缺搜尋；匯出 Excel、列印、分享連結（資料只存在瀏覽器，不會存到 GitHub） |
| 每日情報 | 期數切換、分類篩選、跨期搜尋 |
| 資料來源 | 全部來源，依可信度分組 |

支援深淺色模式與手機版面。

## 放上 GitHub

1. 在 GitHub 建立新的 repository（例如 `semiconductor-intel`）。
2. 把這個資料夾的所有檔案（包含 `.github` 與 `.nojekyll`）推上 `main` 分支。
3. 到 repository 的 **Settings → Pages**，Source 選 **GitHub Actions**。
4. 之後每次推送到 `main`，`.github/workflows/pages.yml` 會先檢查資料格式，再自動部署。網址會是 `https://<帳號>.github.io/<repo 名稱>/`。

## 本機預覽

瀏覽器不允許直接雙擊開啟的網頁讀取資料檔，所以請用本機伺服器：

```bash
python3 -m http.server 8000
# 開啟 http://localhost:8000
```

## 怎麼更新內容

所有內容都在 `data/` 的 JSON 檔，改資料不必動程式。

| 檔案 | 內容 |
|---|---|
| `data/meta.json` | 標題、結論、關鍵數字、五個重點、**最後更新日期** |
| `data/sites.json` | 地圖上的每個基地（座標、製程、狀態、產能、來源） |
| `data/capacity.json` | 地圖頁下方的各公司產能一覽（先進封裝、IC 載板） |
| `data/packaging.json` | CoWoS 產能區間、客戶配置、CoPoS 進度 |
| `data/supply-chain.json` | 供應鏈環節與廠商 |
| `data/value-chain.json` | 產業價值鏈的環節、代表廠商、切入點對應（entry 對到 company.json 的 entryPoints id） |
| `data/cpo.json` | CPO 分頁：九個環節、時程、風險；`focus` 是單一廠商焦點圖解（目前為大立光），`routes` 是光路圖、`tracks` 是進度對照、`cards` 是文字說明 |
| `data/company.json` | 公司現況、切入點評分（fit／value 為 0–100）、風險、追蹤清單 |
| `data/skills.json` | 技能津貼頁的大類、單一技能、英文名（en，可省略）、說明與 104 搜尋關鍵字（kw）（技能 id 請勿更改；刪除舊技能時，在 replaced 寫上「舊 id: 新 id」，分享連結與瀏覽器裡的勾選都靠 id 對應） |
| `data/sources.json` | 來源清單，其他檔案用 id 引用 |
| `data/news/` | 每日情報，一期一個檔案，`index.json` 列出所有期數；只保留最新 `keep`（5）期，加上 `pinned` 列出的永久保存期數 |

### 新增一期每日情報

```bash
python3 scripts/new_issue.py 2026-12-07   # 建立空白檔並登記到 index.json
# 編輯 data/news/2026-12-07.json，category 只能是「台積電」「CPO」「供應鏈」「公司」（CPO＝共同封裝光學、矽光子、光引擎、雷射、光纖對位等光互連消息）
# 更新 data/meta.json 的 updated
python3 scripts/check_data.py             # 檢查格式
python3 scripts/prune_news.py   # 只留最新 5 期＋釘選（--dry-run 先看；--pin 日期 釘選）
git add -A data && git commit -m "第 2 期情報" && git push
```

### 新增一個基地到地圖

在 `data/sites.json` 加一筆，`type` 必須是 `台積電封裝`、`日月光`、`矽品`、`載板廠`、`公司相關` 或 `晶圓廠`；`precision` 是 `廠區`（對到廠房）、`門牌`（對到地址附近）或 `大略`（只知道園區或鄉鎮，標點會變虛線），請用實際廠址的座標，不要用鄉鎮中心點；`address` 填地址；`sources` 填 `data/sources.json` 裡的 id。

## 注意

產能數字多為媒體轉述或法人估計，非台積電官方指引；各來源互有出入時列出區間。「與公司的關聯」與切入點位置為分析判斷。地圖座標依官方地址對照 Overture Maps／OpenStreetMap 資料，標「大略位置」者為園區或鄉鎮層級示意。

第三方元件：Leaflet 1.9.4（BSD-2-Clause，`assets/vendor/leaflet`）、three.js r160（MIT，`assets/vendor/three`）；底圖 © OpenStreetMap contributors。
