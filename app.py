import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# 暫存最高分（若重啟伺服器會重置）
high_score = 0


@app.route('/')
def index():
    return render_template('index.html', high_score=high_score)


@app.route('/api/score', methods=['POST'])
def update_score():
    global high_score
    data = request.get_json(silent=True) or {}
    try:
        score = int(data.get('score', 0))
    except (TypeError, ValueError):
        score = 0
    if score > high_score:
        high_score = score
    return jsonify({'high_score': high_score})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    # 本機開發用；Render 上由 gunicorn 啟動，不會執行這裡
    app.run(host='0.0.0.0', port=port, debug=True)
