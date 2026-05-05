from flask import Flask, request, render_template
import os
from core.pipeline import run_pipeline

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        file = request.files["image"]

        if file:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)

            result = run_pipeline(path)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)