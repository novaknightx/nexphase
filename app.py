from flask import Flask, render_template, request
from mock_ai import generate_learning_content
import PyPDF2

app = Flask(__name__)

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        style = request.form["style"]
        syllabus_text = request.form.get("syllabus")

        pdf = request.files.get("pdf")
        if pdf and pdf.filename != "":
            syllabus_text = extract_text_from_pdf(pdf)

        result = generate_learning_content(syllabus_text, style)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
