from flask import Flask, render_template, request, send_from_directory
import os
from steganography import hide_message, extract_message

app = Flask(__name__)
UPLOAD_FOLDER = 'static/stego_images'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/hide', methods=['POST'])
def hide():
    image = request.files['image']
    message = request.form['message']
    password = request.form['password']

    image_path = os.path.join(UPLOAD_FOLDER, image.filename)
    stego_path = os.path.join(UPLOAD_FOLDER, 'stego_' + image.filename)
    image.save(image_path)

    hide_message(image_path, message, password, stego_path)
    return render_template('index.html', download_url=f'/download/{os.path.basename(stego_path)}')

@app.route('/extract', methods=['POST'])
def extract():
    image = request.files['stego_image']
    password = request.form['password']

    image_path = os.path.join(UPLOAD_FOLDER, image.filename)
    image.save(image_path)

    secret = extract_message(image_path, password)
    return render_template('index.html', secret_message=secret)

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)

