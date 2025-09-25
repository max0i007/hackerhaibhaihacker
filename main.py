import os
from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template_string("""
    <h2>📸 Upload your images</h2>
    <form method="post" action="/upload" enctype="multipart/form-data">
        <input type="file" name="files" multiple>
        <button type="submit">Upload</button>
    </form>
    <p><a href="/links">📃 View Links</a></p>
    """)

@app.route("/upload", methods=["POST"])
def upload():
    files = request.files.getlist("files")
    for i, file in enumerate(files, start=1):
        ext = os.path.splitext(file.filename)[1].lower()
        new_name = f"img{i}{ext}"
        file.save(os.path.join(UPLOAD_FOLDER, new_name))
    return redirect(url_for("links"))

@app.route("/links")
def links():
    files = sorted(os.listdir(UPLOAD_FOLDER))
    domain = request.host_url + UPLOAD_FOLDER + "/"
    links = [domain + f for f in files]

    html = "<h2>✅ Image Links</h2><ul>"
    for link in links:
        html += f'<li><a href="{link}" target="_blank">{link}</a></li>'
    html += "</ul><p><a href='/'>⬅️ Back</a></p>"
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
