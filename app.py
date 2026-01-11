from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
from werkzeug.utils import secure_filename
import pdfplumber
from fuzzywuzzy import fuzz, process
import re

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Import skill processing modules
try:
    from skill_processor import SkillProcessor
except ImportError:
    from skill_processor import SkillProcessor
from role_matcher import RoleMatcher
from roadmap_generator import RoadmapGenerator
from salary_predictor import SalaryPredictor

skill_processor = SkillProcessor()
role_matcher = RoleMatcher()
roadmap_generator = RoadmapGenerator()
salary_predictor = SalaryPredictor()

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/styles.css')
@app.route('/style.css')
def styles():
    # Try both filenames
    if os.path.exists('styles.css'):
        return send_from_directory('.', 'styles.css')
    else:
        return send_from_directory('.', 'style.css')

@app.route('/api/upload-resume', methods=['POST'])
def upload_resume():
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text from PDF
        try:
            text = ""
            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            
            # Extract skills from resume
            extracted_skills = skill_processor.extract_skills_from_text(text)
            
            # Clean up file
            os.remove(filepath)
            
            return jsonify({
                "success": True,
                "extracted_skills": extracted_skills,
                "resume_text": text[:500]  # First 500 chars for preview
            })
        except Exception as e:
            return jsonify({"error": f"Error processing PDF: {str(e)}"}), 500
    
    return jsonify({"error": "Invalid file type"}), 400

@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        
        # Extract user inputs
        manual_skills = data.get('manual_skills', [])
        resume_skills = data.get('resume_skills', [])
        preferred_role = data.get('preferred_role', '')
        available_months = data.get('available_months', 6)
        college_tier = data.get('college_tier', 'Tier 2')
        current_semester = data.get('current_semester', '')
        soft_skills = data.get('soft_skills', [])
        
        # Process and normalize skills
        all_skills = skill_processor.process_skills(manual_skills, resume_skills)
        
        # Match roles
        role_scores = role_matcher.calculate_readiness(all_skills, available_months, soft_skills)
        
        # Generate roadmap for preferred role or best-fit role
        best_fit_role = preferred_role if preferred_role and preferred_role in role_scores else max(role_scores.items(), key=lambda x: x[1]['readiness_score'])[0]
        
        roadmap = roadmap_generator.generate_roadmap(
            all_skills, 
            best_fit_role, 
            available_months,
            role_matcher.roles.get(best_fit_role)
        )
        
        # Get alternative roles
        alternative_roles = role_matcher.get_alternative_roles(role_scores, best_fit_role, available_months)
        
        # Predict career levels and salary
        career_predictions = salary_predictor.predict_career_levels(
            role_scores, 
            college_tier, 
            available_months
        )
        
        return jsonify({
            "success": True,
            "processed_skills": all_skills,
            "role_scores": role_scores,
            "best_fit_role": best_fit_role,
            "roadmap": roadmap,
            "alternative_roles": alternative_roles,
            "career_predictions": career_predictions
        })
    
    except Exception as e:
        return jsonify({"error": f"Analysis error: {str(e)}"}), 500

@app.route('/api/roles', methods=['GET'])
def get_roles():
    return jsonify({
        "roles": role_matcher.get_all_roles()
    })

@app.route('/api/simulate', methods=['POST'])
def simulate():
    """What-if simulation endpoint"""
    try:
        data = request.json
        
        # Extract simulation parameters
        manual_skills = data.get('manual_skills', [])
        resume_skills = data.get('resume_skills', [])
        preferred_role = data.get('preferred_role', '')
        available_months = data.get('available_months', 6)
        college_tier = data.get('college_tier', 'Tier 2')
        soft_skills = data.get('soft_skills', [])
        
        # Process and normalize skills
        all_skills = skill_processor.process_skills(manual_skills, resume_skills)
        
        # Match roles
        role_scores = role_matcher.calculate_readiness(all_skills, available_months, soft_skills)
        
        # Generate roadmap for preferred role or best-fit role
        target_role = preferred_role if preferred_role and preferred_role in role_scores else max(role_scores.items(), key=lambda x: x[1]['readiness_score'])[0]
        
        roadmap = roadmap_generator.generate_roadmap(
            all_skills, 
            target_role, 
            available_months,
            role_matcher.roles.get(target_role)
        )
        
        # Get alternative roles
        alternative_roles = role_matcher.get_alternative_roles(role_scores, target_role, available_months)
        
        # Predict career levels and salary
        career_predictions = salary_predictor.predict_career_levels(
            role_scores, 
            college_tier, 
            available_months
        )
        
        return jsonify({
            "success": True,
            "processed_skills": all_skills,
            "role_scores": role_scores,
            "target_role": target_role,
            "roadmap": roadmap,
            "alternative_roles": alternative_roles,
            "career_predictions": career_predictions
        })
    
    except Exception as e:
        return jsonify({"error": f"Simulation error: {str(e)}"}), 500

if __name__ == '__main__':
    print("🚀 Starting SkillLens server...")
    print("📊 Access the application at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    app.run(host='0.0.0.0', port=5000, debug=True)
