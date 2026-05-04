from flask import Flask, request, send_file
from docx import Document
from docxtpl import DocxTemplate
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def extract_data(file_path):
    doc = Document(file_path)
    text = "\n".join([p.text for p in doc.paragraphs])

    # Basic extraction (can improve later)
    case_no = "SLP (C) 10906/2025"
    case_title = "Sample Extracted Case Title"

    return case_no, case_title


@app.route('/')
def home():
    return '''
    <h2>PSL Invoice Generator</h2>
    <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="file"/>
        <button type="submit">Generate Invoice</button>
    </form>
    '''


@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    case_no, case_title = extract_data(file_path)

    doc = DocxTemplate("template.docx")

    context = {
        "case_no": case_no,
        "case_title": case_title,
        "appearance_date": "21.01.2026",
        "conference_date": "20.01.2026",
        "appearance_fee": "40,000/-",
        "conference_fee": "60,000/-",
        "clerkage": "4,000/-",
        "total": "1,04,000/-",
        "amount_words": "Indian Rupee One Lakh Four Thousand Only"
    }

    output_file = os.path.join(OUTPUT_FOLDER, "invoice.docx")
    doc.render(context)
    doc.save(output_file)

    return send_file(output_file, as_attachment=True)


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)