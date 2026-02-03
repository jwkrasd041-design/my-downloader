import os
from flask import Flask, request, send_file, render_template_string
import yt_dlp

app = Flask(__name__)
# مسار مؤقت للملفات يتناسب مع السيرفرات السحابية
DOWNLOAD_PATH = "/tmp/video.mp4"

HTML_CODE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>محمل الفيديو الذكي</title>
    <style>
        body { font-family: sans-serif; background: #0f172a; color: white; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .card { background: #1e293b; padding: 2rem; border-radius: 1rem; width: 90%; max-width: 400px; text-align: center; box-shadow: 0 10px 25px rgba(0,0,0,0.3); }
        input { width: 100%; padding: 12px; margin-bottom: 20px; border-radius: 8px; border: none; box-sizing: border-box; }
        button { width: 100%; padding: 12px; background: #38bdf8; color: #0f172a; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; font-size: 16px; }
    </style>
</head>
<body>
    <div class="card">
        <h2>📥 تحميل الفيديوهات</h2>
        <form action="/download" method="post">
            <input type="text" name="url" placeholder="ضع الرابط هنا (يوتيوب، تيك توك...)" required>
            <button type="submit">بدء التحميل الآن</button>
        </form>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_CODE)

@app.route('/download', methods=['POST'])
def download():
    url = request.form['url']
    if os.path.exists(DOWNLOAD_PATH): os.remove(DOWNLOAD_PATH)
    try:
        ydl_opts = {'format': 'best', 'outtmpl': DOWNLOAD_PATH, 'quiet': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return send_file(DOWNLOAD_PATH, as_attachment=True)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    # الربط مع المنفذ الذي يحدده السيرفر تلقائياً
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
