import os

from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()
app = Flask(__name__)
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
flag = os.getenv("flag")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files.get("file")
    if not file:
        return "No file uploaded", 400

    mime = file.mimetype
    contentType = file.content_type

    if mime != "image/png" and contentType != "image/png":
        return render_template("result.html", message="We want png type images")

    filepath = os.path.join(UPLOAD_DIR, file.filename)
    file.save(filepath)

    with open(filepath, "rb") as f:
        header = f.read(4)

    # PDF magic number: %PDF
    if header.startswith(b"%PDF"):
        response = flag
    else:
        response = "Thank you, we don't want this."

    os.remove(filepath)
    return render_template("result.html", message=response)


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
