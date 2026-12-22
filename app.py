import os
from flask import Flask, render_template, request
from mock_ai import generate_learning_content
import PyPDF2

app = Flask(__name__)


def extract_text_from_pdf(pdf_file) -> str:
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text() or ""
        text += extracted + "\n"
    return text


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    selected_style = "reading"
    syllabus_input = ""

    if request.method == "POST":
        selected_style = request.form.get("style", "reading")
        syllabus_input = request.form.get("syllabus", "")

        pdf = request.files.get("pdf")
        if pdf and pdf.filename:
            syllabus_input = extract_text_from_pdf(pdf)

        result = generate_learning_content(syllabus_input, selected_style)

    return render_template(
        "index.html",
        result=result,
        selected_style=selected_style,
        syllabus_input=syllabus_input,
    )


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode)
