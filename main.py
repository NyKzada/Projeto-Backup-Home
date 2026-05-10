from flask import Flask, render_template, request, redirect, send_from_directory
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        file = request.files["file"]

        if file and file.filename != "":

            file.save(os.path.join(UPLOAD_FOLDER, file.filename))

        return redirect("/")

    files = os.listdir(UPLOAD_FOLDER)

    grouped_files = {}

    for file in files:

        extension = file.split(".")[-1].lower()

        if extension not in grouped_files:
            grouped_files[extension] = []

        grouped_files[extension].append(file)

    return render_template(
        "index.html",
        grouped_files=grouped_files
    )

@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)