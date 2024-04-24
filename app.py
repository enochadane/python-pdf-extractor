from flask import Flask, request, jsonify
import base64
from pdf2image import convert_from_bytes
from pytesseract import image_to_string

app = Flask(__name__)

@app.route('/extract-pdf', methods=['POST'])
def extract_text_from_pdf():
    try:
        base64_data = request.json['base64_data']
        pdf_bytes = base64.b64decode(base64_data)
        # fp = BytesIO(pdf_bytes)

        images = convert_from_bytes(pdf_bytes)

        # text = pytesseract.image_to_string(pdf_bytes)
        # print('text', text)

        text = ''
        for pg, img in enumerate(images):
            text += image_to_string(img)

        return jsonify({'text': text})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
