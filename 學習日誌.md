# 簡易網頁計算機 - 學習日誌

## 專案資訊
- **專案名稱**: 簡易網頁計算機
- **技術棧**: Python, Flask
- **開發日期**: 2024
- **專案目標**: 使用 Flask 框架建立一個簡單的網頁計算機，提供加法、乘法和總和功能

---

## 學習歷程

### 1. 環境設置 (Environment Setup)

#### 1.1 建立虛擬環境
```bash
python -m venv venv
```

**學習重點**:
- 虛擬環境的重要性：隔離專案依賴，避免版本衝突
- Windows PowerShell 中激活虛擬環境：`venv\Scripts\Activate.ps1`
- 如果遇到執行策略限制，需要設定：`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

#### 1.2 安裝依賴
```bash
pip install Flask==3.0.0
```

**學習重點**:
- 使用 `requirements.txt` 管理專案依賴
- Flask 3.0.0 版本特性
- 依賴套件自動安裝（Werkzeug, Jinja2, itsdangerous, click, blinker 等）

---

### 2. Flask 基礎概念

#### 2.1 Flask 應用程式結構
```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/path')
def function_name():
    return 'response'
```

**學習重點**:
- `Flask(__name__)` 建立應用程式實例
- `@app.route()` 裝飾器定義路由
- 路由函數處理請求並返回響應

#### 2.2 路由參數
- `<variable>`: 字串參數
- `<int:variable>`: 整數參數
- `<float:variable>`: 浮點數參數
- `<path:variable>`: 路徑參數（可包含斜線）

**遇到的問題**:
- 最初使用 `<float:num1>` 時，路由匹配失敗
- **解決方案**: 改用字串參數 `<num1>`，然後在函數內手動轉換為 `float()`

---

### 3. 功能實現

#### 3.1 加法功能 (`/add/<num1>/<num2>`)
```python
@app.route('/add/<num1>/<num2>')
def add(num1, num2):
    try:
        num1 = float(num1)
        num2 = float(num2)
        result = num1 + num2
        # 格式化輸出
        if num1 == int(num1):
            num1 = int(num1)
        if num2 == int(num2):
            num2 = int(num2)
        if result == int(result):
            result = int(result)
        return f'{num1}+{num2}={result}'
    except ValueError:
        return '不正確的運算子'
```

**學習重點**:
- 錯誤處理：使用 `try-except` 捕獲 `ValueError`
- 數字格式化：整數顯示為整數，浮點數顯示為浮點數
- URL 參數都是字串，需要手動轉換類型

#### 3.2 乘法功能 (`/mul/<num1>/<num2>`)
實現方式與加法類似，使用乘法運算符 `*`

#### 3.3 總和功能 (`/sum/<path:numbers>`)
```python
@app.route('/sum/<path:numbers>')
def sum_numbers(numbers):
    try:
        num_list = [float(x) for x in numbers.split('/')]
        result = sum(num_list)
        return str(result)
    except ValueError:
        return '不正確的運算子'
```

**學習重點**:
- `<path:numbers>` 可以匹配包含斜線的路徑
- 使用 `split('/')` 分割路徑參數
- 列表推導式 `[float(x) for x in ...]` 轉換所有數字
- `sum()` 函數計算總和

#### 3.4 錯誤處理 (`@app.errorhandler(404)`)
```python
@app.errorhandler(404)
def handle_404(e):
    path = request.path.strip('/')
    if path:
        op = path.split('/')[0]
        return f'不正確的運算子 \'{op}\'', 200
    return '不正確的運算子', 200
```

**學習重點**:
- 404 錯誤處理器捕獲所有未匹配的路由
- `request.path` 獲取請求路徑
- 從路徑中提取運算符名稱
- 返回狀態碼 200（雖然是錯誤，但符合需求）

---

### 4. 測試與除錯

#### 4.1 測試方法
使用 PowerShell 的 `Invoke-WebRequest` 測試路由：
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:5000/add/2/3" -UseBasicParsing
```

#### 4.2 測試案例
1. ✅ `/add/2/3` → `2+3=5`
2. ✅ `/mul/3/4` → `3*4=12`
3. ✅ `/sum/12/23.5/-78.3` → `-42.8`
4. ✅ `/sub/3/4` → `不正確的運算子 'sub'`
5. ✅ `/add/2.5/3.7` → `2.5+3.7=6.2`

#### 4.3 遇到的問題與解決方案

**問題 1**: 路由匹配失敗
- **現象**: `/add/2/3` 和 `/mul/3/4` 返回 404 錯誤
- **原因**: 使用 `<float:num1>` 時，Flask 路由匹配機制出現問題
- **解決方案**: 改用字串參數 `<num1>`，在函數內手動轉換

**問題 2**: 錯誤處理路由優先級
- **現象**: 通用路由 `/<path:operator>` 會匹配所有路徑
- **原因**: Flask 按定義順序匹配路由，通用路由會優先匹配
- **解決方案**: 使用 `@app.errorhandler(404)` 處理未匹配的路由

---

### 5. 關鍵知識點總結

#### 5.1 Flask 路由
- 路由定義順序很重要
- 更具體的路由應該定義在通用路由之前
- 使用錯誤處理器處理未匹配的路由

#### 5.2 Python 類型轉換
- URL 參數都是字串類型
- 需要手動轉換為數字類型（`int()`, `float()`）
- 使用 `try-except` 處理轉換錯誤

#### 5.3 錯誤處理
- `ValueError`: 類型轉換失敗
- `404`: 路由未找到
- 自定義錯誤訊息返回給用戶

#### 5.4 字串格式化
- f-string: `f'{num1}+{num2}={result}'`
- 條件格式化：整數顯示為整數，浮點數顯示為浮點數

---

### 6. 專案結構

```
project_calc/
├── venv/              # 虛擬環境
├── requirements.txt   # 依賴列表
├── 學習日誌.md        # 本文件
└── src/
    ├── calc.py        # Flask 應用程式
    └── ReadMe_simple-Calc.pdf  # 專案說明文件
```

---

### 7. 運行方式

#### 7.1 啟動應用程式
```bash
# 激活虛擬環境
venv\Scripts\Activate.ps1

# 運行應用程式
python src/calc.py
```

#### 7.2 訪問路由
- 加法: `http://127.0.0.1:5000/add/2/3`
- 乘法: `http://127.0.0.1:5000/mul/3/4`
- 總和: `http://127.0.0.1:5000/sum/12/23.5/-78.3`

---

### 8. 未來改進方向

1. **功能擴展**
   - 添加減法 (`sub`) 和除法 (`div`) 功能
   - 支持更多數學運算

2. **用戶體驗**
   - 添加 HTML 模板，美化網頁界面
   - 添加表單輸入功能

3. **錯誤處理**
   - 更詳細的錯誤訊息
   - 輸入驗證和邊界檢查

4. **測試**
   - 編寫單元測試
   - 使用 pytest 進行自動化測試

5. **部署**
   - 學習如何部署 Flask 應用到生產環境
   - 使用 Gunicorn 或 uWSGI

---

### 9. 參考資源

- [Flask 官方文檔](https://flask.palletsprojects.com/)
- [Python 虛擬環境指南](https://docs.python.org/3/tutorial/venv.html)
- [Flask 路由文檔](https://flask.palletsprojects.com/en/3.0.x/quickstart/#routing)

---

## 學習心得

這個專案讓我學習到：
1. Flask 框架的基本使用方式
2. 路由定義和參數處理
3. 錯誤處理機制
4. Python 虛擬環境管理
5. Web 應用程式的基本結構

通過實際編程和除錯過程，加深了對 Flask 框架的理解，也學會了如何解決實際開發中遇到的問題。

---

**最後更新**: 2024
**狀態**: ✅ 完成並測試通過

