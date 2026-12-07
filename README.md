# 星際射擊小遊戲

Flask 後端 + HTML Canvas 前端。

## 本機執行
```
pip install -r requirements.txt
python app.py
```
開啟 http://127.0.0.1:5000

## 部署到 Render
1. 推上 GitHub
2. Render → New → Web Service → 選此 repo
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
