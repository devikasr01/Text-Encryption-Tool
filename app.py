from flask import Flask, render_template, request, send_file
from vigenere import encrypt, decrypt
import os
from io import BytesIO

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    key = request.form.get('key')
    mode = request.form.get('mode')
    output_mode = request.form.get('output_mode')

    result = ""
    input_type = "text"

    if 'text' in request.form and request.form['text'].strip():
        text = request.form['text']
    elif 'file' in request.files and request.files['file']:
        input_type = "file"
        uploaded_file = request.files['file']
        text = uploaded_file.read().decode('utf-8')
    else:
        return "❌ No input provided", 400

    try:
        result = encrypt(text, key) if mode == 'encrypt' else decrypt(text, key)
    except Exception as e:
        return f"❌ Error: {str(e)}", 400

    if input_type == "text" and output_mode == "display":
        return render_template("index.html", result=result)

    # Default: download as file
    output = BytesIO()
    output.write(result.encode('utf-8'))
    output.seek(0)
    return send_file(output, as_attachment=True,
                     download_name=f"{mode}_output.txt",
                     mimetype='text/plain')

if __name__ == '__main__':
    app.run(debug=True)
