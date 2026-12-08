# 獨角人網站設計文件

這份文件根據現有的網站 mockup 與 Logo 檔案整理，說明獨角人電子報網站的色彩、字型、版型、元件與頁面架構。內容只來自下列來源，沒有另外發明色票、字級或元件。

## 來源與日期

| 來源 | 路徑 | 檔案日期（Asia/Taipei） |
| --- | --- | --- |
| 網站 mockup（樣式、首頁、單篇頁、網站用圖、截圖） | `styles.css`、`index.html`、`issue.html`、`assets/`、`screenshots/`（原目錄 `/workspace/dujiaoren-redesign/`） | 2026-11-29 |
| 獨角獸 Logo 套件 | `logo/`（原目錄 `/workspace/dujiaoren-unicorn-logo/`） | 2026-12-04 |

CSS 開頭註解寫的是：「獨角人 — redesign. Single accent: orange. Dark theme.」也就是單橙色強調、深色主題。`:root` 裡的色碼在檔案中是小寫（例如 `#0b0b0c`），與先前整理的色票相同，只是大小寫不同。

請注意：網站 mockup 的 `assets/logo-dark.png` 等圖檔，與 12 月 4 日產出的 Logo 套件**不是同一批檔案**（雜湊值不同，512×512 的主標圖約有 17% 像素不同）。網站 HTML 目前引用的是 11 月 29 日那一套。本文件兩者都收錄，並在〈01-品牌與色彩〉標明差異。

## 這包裡有什麼

### 說明文件

| 檔案 | 內容 |
| --- | --- |
| [README.md](README.md) | 總覽、檔案索引、使用方式 |
| [01-品牌與色彩.md](01-品牌與色彩.md) | 色票、CSS 變數、用途、對比計算、Logo 規範 |
| [02-字型與排版.md](02-字型與排版.md) | 字族、字級、行高、字重、字距 |
| [03-版型與網格.md](03-版型與網格.md) | 容器寬度、間距、圓角、斷點與 RWD |
| [04-元件.md](04-元件.md) | 按鈕、導覽、表單、卡片、文章區塊等，附 HTML／CSS 摘錄 |
| [05-頁面架構.md](05-頁面架構.md) | 網站地圖、`index.html` 與 `issue.html` 逐段結構，並連到截圖 |
| [06-待辦與佔位內容.md](06-待辦與佔位內容.md) | mockup 裡仍需替換成真實內容或尚未接上功能的項目 |

### 原始檔與素材（相對路徑，Markdown 圖片可直接預覽）

```
styles.css
index.html
issue.html
assets/
  logo-dark.png
  logo-light.png
  favicon-32.png
  favicon.ico
  apple-touch-icon-180.png
screenshots/
  home-desktop.png      1440 × 3027
  home-mobile.png       780 × 9910
  issue-desktop.png     1440 × 3433
  issue-mobile.png      780 × 8490
logo/
  preview-sheet.png
  main/                 黑底白線
  inverted/             白底黑線
  svg/
  work/                 產出腳本，不是設計規範本身
```

截圖檔名裡的 `mobile` 實際寬度是 780px。依 CSS 斷點，這落在 `max-width: 860px` 與 `max-width: 1080px` 生效、但尚未進入 `max-width: 560px` 的區間。細節見〈05-頁面架構〉。

## 怎麼用

1. 閱讀設計時，從本 README 依序看 01 到 06。色彩與字級以 `styles.css` 的 `:root` 與選擇器為準；本文件是對那份 CSS／HTML 的整理。
2. 要在瀏覽器看 mockup：用本資料夾裡的 `index.html` 與 `issue.html` 直接開啟即可，它們以相對路徑引用 `styles.css` 與 `assets/`。訂閱表單寫了 `onsubmit="return false"`，不會真的送出。
3. HTML **沒有**引入 Google Fonts，也沒有 `@font-face`。畫面會使用裝置上已安裝的 `Noto Sans TC`、`PingFang TC`、`Microsoft JhengHei` 等後備字型。若本機沒有這些字，會再退到 `system-ui`。見〈02-字型與排版〉。
4. 實作或改版時，請對照 `styles.css`，不要只複製本文件的表格；若兩者不一致，以 CSS 檔為準。

## 文件本身沒有、因而無法從檔案判定的事

- 沒有淺色主題、列印樣式或第二套強調色。
- 沒有設計 token 的正式命名體系（例如 spacing-100）；間距是直接寫在各選擇器裡的 px。
- 沒有品牌使用手冊原文；Logo 規則是從檔案本身的色彩與命名整理出來的。
- 電子報實際寄送平台、訂閱後端、網域與上線網址，這些檔案裡都沒有。
- 《一人公司起步指南》在頁面上是訂閱贈品文案；設計檔沒有這本書的完稿或下載檔。

本文件整理日期：2026-12-06（Asia/Taipei）。
