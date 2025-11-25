from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from dataclasses import asdict
import uuid

from parsers.document_parser import ParserFactory
from services.llm_service import GeminiProvider, MockLLMProvider
from analyzers.analyzer_engine import AnalysisEngine
from services.report_service import PDFReportGenerator

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
REPORTS_FOLDER = 'reports'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORTS_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['REPORTS_FOLDER'] = REPORTS_FOLDER

# Initialize Services
# Use Mock provider if no API key is present for safety/demo
if os.getenv("GEMINI_API_KEY"):
    llm_provider = GeminiProvider()
else:
    print("No API Key found. Using Mock LLM Provider.")
    llm_provider = MockLLMProvider()

analysis_engine = AnalysisEngine(llm_provider)
report_generator = PDFReportGenerator()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "LexiScan Backend"})

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        try:
            # 1. Parse
            parser = ParserFactory.get_parser(file_path)
            document = parser.parse(file_path)
            
            # 2. Analyze
            result = analysis_engine.analyze_document(document)
            
            # 3. Generate Report
            report_filename = f"report_{uuid.uuid4()}.pdf"
            report_path = os.path.join(app.config['REPORTS_FOLDER'], report_filename)
            report_generator.generate(result, report_path)
            
            # 4. Response
            response_data = asdict(result)
            response_data['report_url'] = f"/reports/{report_filename}"
            
            return jsonify(response_data)
            
        except Exception as e:
            print(f"Processing Error: {e}")
            return jsonify({"error": str(e)}), 500

@app.route('/reports/<filename>')
def download_report(filename):
    return send_from_directory(app.config['REPORTS_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
