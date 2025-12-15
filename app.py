
from flask import Flask, render_template, request, jsonify
import os
import checker
import subprocess

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(os.path.join(UPLOAD_FOLDER, "extracted"), exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, "package.zip")
    file.save(filepath)
    
    extract_path = os.path.join(UPLOAD_FOLDER, "extracted")
    if not checker.extract_zip(filepath, extract_path):
        return jsonify({"errors": ["Invalid Zip File"], "warnings": [], "structure": []})
    
    report = checker.check_structure(extract_path)
    return jsonify(report)

@app.route('/simulate', methods=['POST'])
def run_simulation():
    try:
        subprocess.Popen(["bash", "runner.sh"])
        return jsonify({"message": "✅ Simulation Launched! Check your Gazebo window."})
    except Exception as e:
        return jsonify({"message": f"❌ Error: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
