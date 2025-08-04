
from flask import Blueprint, render_template, request, send_file
import PyPDF2
import os
from werkzeug.utils import secure_filename

main = Blueprint('main', __name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@main.route('/')
def home():
    return render_template('index.html')

@main.route('/merge', methods=['POST'])
def merge_pdfs():
    files = request.files.getlist('pdfs')
    merger = PyPDF2.PdfMerger()
    for file in files:
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        merger.append(filepath)
    output_path = os.path.join(UPLOAD_FOLDER, 'merged.pdf')
    merger.write(output_path)
    merger.close()
    return send_file(output_path, as_attachment=True)

@main.route('/split', methods=['POST'])
def split_pdf():
    file = request.files['pdf']
    start = int(request.form['start'])
    end = int(request.form['end'])
    reader = PyPDF2.PdfReader(file)
    writer = PyPDF2.PdfWriter()
    for i in range(start-1, end):
        writer.add_page(reader.pages[i])
    output_path = os.path.join(UPLOAD_FOLDER, 'split.pdf')
    with open(output_path, 'wb') as f:
        writer.write(f)
    return send_file(output_path, as_attachment=True)
