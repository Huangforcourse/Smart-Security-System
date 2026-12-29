# Raspberry Pi 智慧防盜與異常入侵監控系統

## 一、專題簡介

本專題使用 Raspberry Pi 5 建立智慧防盜監控系統，
透過 PIR 人體紅外線感測器偵測人體移動，
當偵測到異常活動時，啟動 LED 與蜂鳴器警報，
並透過 LINE Messaging API 即時通知使用者。

系統使用 SQLite 儲存警報事件，使用者可透過 LINE
遠端開啟或解除防盜監控，以及查詢歷史紀錄。

## 二、系統功能

- PIR 人體移動偵測
- LED 燈光警報
- 蜂鳴器聲音警報
- LINE 即時異常通報
- SQLite 歷史事件紀錄
- LINE 遠端開啟與解除防盜
- LINE 查詢防盜設定狀態
- LINE 查詢最近五筆入侵紀錄
- 30 秒 LINE 警報冷卻機制

## 三、系統架構

```mermaid
flowchart TD
    A[PIR 人體感測器] --> B[Raspberry Pi 5]
    B --> C[LED 警報]
    B --> D[蜂鳴器警報]
    B --> E[(SQLite 資料庫)]
    B --> F[LINE Messaging API]
    F --> G[使用者手機]
    G --> H[LINE Webhook]
    H --> I[ngrok]
    I --> J[Flask Server]
    J --> E
    E --> B
```

## 四、課程技術整合

| 技術類別 | 實作內容 |
|---|---|
| 感測與致動 | PIR、LED、蜂鳴器 |
| 邊緣運算 | 人體移動判斷、警報控制、冷卻機制 |
| 網路通訊 | HTTPS、LINE Messaging API、Webhook、ngrok |
| 資料管理 | SQLite 資料庫 |
| 人機互動與視覺化 | LINE 遠端控制及歷史紀錄查詢 |

本專題共整合五類課程相關技術。

## 五、硬體需求

- Raspberry Pi 5
- PIR 人體紅外線感測器
- LED
- LED 限流電阻（220～330Ω）
- 低電位觸發蜂鳴器模組
- 杜邦線
- 麵包板

### GPIO 接線表

| 元件 | BCM GPIO | Raspberry Pi 實體腳位 |
|---|---|---|
| PIR VCC | 5V | Pin 2 |
| PIR OUT | GPIO17 | Pin 11 |
| PIR GND | GND | Pin 6 |
| LED 正極（串接電阻） | GPIO21 | Pin 40 |
| LED 負極 | GND | Pin 39 |
| 蜂鳴器 VCC | 3.3V | Pin 1 |
| 蜂鳴器訊號 | GPIO5 | Pin 29 |
| 蜂鳴器 GND | GND | Pin 30 |

接線前請關閉電源，並確認感測器及蜂鳴器模組規格。

## 六、軟體需求

- Raspberry Pi OS
- Python 3
- Python venv
- GPIO Zero
- SQLite
- Flask
- Requests
- python-dotenv
- LINE Messaging API
- ngrok
- Visual Studio Code

## 七、檔案說明

| 檔案 | 功能 |
|---|---|
| main.py | 防盜監控主程式 |
| database.py | SQLite 資料庫管理 |
| line_notify.py | LINE 主動通報 |
| line_webhook.py | LINE 遠端控制與查詢 |
| pir_test.py | 人體感測器測試 |
| alarm_test.py | LED 與蜂鳴器測試 |
| requirements.txt | Python 套件需求 |
| .env.example | 環境變數設定範例 |
| .gitignore | 排除機密與暫存檔案 |

## 八、安裝與設定

### 1. 下載專題程式

```bash
git clone https://github.com/Huangforcourse/Smart-Security-System.git
cd Smart-Security-System
```

### 2. 安裝系統套件

```bash
sudo apt update
sudo apt install python3-venv python3-gpiozero python3-lgpio sqlite3
```

### 3. 建立 Python 虛擬環境

```bash
python3 -m venv --system-site-packages venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. 設定 LINE 環境變數

```bash
cp .env.example .env
```

將自己的 LINE Channel Access Token、
Channel Secret 及 User ID 填入 .env。

```text
LINE_CHANNEL_ACCESS_TOKEN=YOUR_ACCESS_TOKEN
LINE_CHANNEL_SECRET=YOUR_CHANNEL_SECRET
LINE_USER_ID=YOUR_USER_ID
```

請勿公開真正的金鑰或權杖。

### 5. 初始化資料庫

```bash
python3 database.py
```

### 6. 啟動防盜系統

在三個終端機中分別執行以下指令。

終端機一：

```bash
./venv/bin/python main.py
```

終端機二：

```bash
./venv/bin/python line_webhook.py
```

終端機三（需事先完成 ngrok 安裝及帳號設定）：

```bash
ngrok http 5000
```

將 ngrok 提供的 HTTPS 網址加上 /callback，
填入 LINE Developers 的 Webhook URL。

開啟 Webhook 並關閉 LINE 官方帳號的預設自動回覆。

## 九、LINE 操作指令

| 指令 | 功能 |
|---|---|
| arm | 開啟防盜監控 |
| disarm | 解除防盜監控 |
| status | 查詢防盜設定狀態 |
| history | 查詢最近五筆入侵紀錄 |
| help | 顯示操作指令 |

## 十、測試與成果展示

| 測試項目 | 測試結果 |
|---|---|
| 人體移動偵測 | 成功 |
| LED 與蜂鳴器警報 | 成功 |
| LINE 即時通知 | 成功 |
| SQLite 資料儲存 | 成功 |
| LINE 歷史紀錄查詢 | 成功 |
| LINE 遠端開啟及解除防盜 | 成功 |
| 30 秒通報冷卻機制 | 成功 |

### 整體硬體接線

![整體硬體接線](整體硬體接線.jfif)

### LINE 異常警報通知

![LINE警報通知](LINE%20警報通知.jpeg)

### LINE 遠端控制

![LINE遠端控制](LINE%20遠端控制.jpeg)

### LINE 歷史紀錄查詢

![LINE歷史紀錄](LINE%20歷史紀錄.jpeg)

## 十一、工程問題與改善

### 問題一：LINE 警報重複傳送

人體持續移動可能造成短時間內多次通報。

改善方式：
加入 30 秒冷卻機制，限制 LINE 通報頻率，
但仍保留本地警報與資料庫紀錄。

### 問題二：遠端控制與主程式狀態同步

LINE Webhook 與防盜主程式為獨立執行的程式。

改善方式：
利用 SQLite settings 資料表共享防盜設定，
讓主程式能依據 LINE 指令調整監控狀態。

## 十二、系統限制

- PIR 感測器只能偵測人體等熱源的移動，無法辨識身分。
- LINE 遠端功能需要網路連線。
- 防盜主程式、Webhook 與 ngrok 需要持續執行。
- status 指令顯示的是防盜設定，而非硬體運作狀態。
- 本系統為課程實作原型，並非商用保全設備。

## 十三、資訊安全

本專題使用環境變數管理 LINE 機密資訊，
並驗證 Webhook 簽章及使用者身分。

公開倉庫不包含真正的金鑰、權杖、個人資料
及實際資料庫紀錄。
