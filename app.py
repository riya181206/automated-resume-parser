from flask import Flask, render_template, request
from parser import parse_resume
from database import create_table, save_resume
import os


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return render_template(
            "index.html",
            error="Please select a resume."
        )

    file = request.files["resume"]

    if file.filename == "":
        return render_template(
            "index.html",
            error="Please select a resume."
        )

    allowed_extensions = [".pdf", ".docx"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        return render_template(
            "index.html",
            error="Only PDF and DOCX files are supported."
        )

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(file_path)

    try:

        data = parse_resume(file_path)

        save_resume(data)

        return render_template(
            "index.html",
            result=data
        )

    except Exception as error:

        return render_template(
            "index.html",
            error=f"Error processing resume: {error}"
        )


if __name__ == "__main__":
    app.run(debug=True) 
