# SkillLens - AI-Powered Career Path Analyzer

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

### 3. Access the Application
Open your browser and navigate to: **http://localhost:5000**

## 📁 Project Structure

```
SkillLens/
├── app.py                 # Flask backend server
├── skill_processor.py     # Skill extraction and normalization
├── role_matcher.py        # Role matching and scoring
├── roadmap_generator.py   # Learning roadmap generation
├── salary_predictor.py    # Career level and salary prediction
├── requirements.txt       # Python dependencies
├── static/
│   ├── index.html        # Frontend HTML (with autocomplete)
│   └── styles.css        # Modern CSS styling
└── README.md             # This file
```

## ✨ Features

### Frontend
- ✅ **Modern UI** with Google Fonts (Poppins & Inter)
- ✅ **Autocomplete** for skill input (50+ popular skills)
- ✅ **Gradient backgrounds** and smooth animations
- ✅ **Responsive design** for all devices
- ✅ **Interactive visualizations** (Charts.js)

### Backend
- ✅ **Resume PDF parsing** with skill extraction
- ✅ **15 high-demand job roles** with detailed skill mappings
- ✅ **Weighted scoring system** with confidence metrics
- ✅ **Time-aware feasibility** calculation
- ✅ **Learning roadmap** with dependencies
- ✅ **Career level & salary** prediction
- ✅ **What-if simulation** functionality

## 🎯 How to Use

1. **Upload Resume** (optional) - PDF file upload
2. **Add Skills Manually** - Type skills with autocomplete suggestions
3. **Select Preferences** - Role, time, college tier
4. **Analyze** - Get comprehensive career path analysis
5. **Simulate** - Adjust parameters and see updated results

## 📊 15 Job Roles Supported

- Business Analyst
- Data Analyst
- Data Scientist
- Product Manager
- Machine Learning Engineer
- AI Researcher
- NLP Engineer
- Cybersecurity Analyst
- Ethical Hacker / Pen Tester
- Security Engineer
- Backend Developer
- Frontend Developer
- Full Stack Developer
- DevOps Engineer
- VLSI / ECE Core Engineer

## 🛠️ Technologies

- **Backend**: Python, Flask, Flask-CORS
- **Frontend**: HTML5, CSS3, JavaScript
- **Libraries**: Chart.js, pdfplumber, fuzzywuzzy
- **Fonts**: Google Fonts (Poppins, Inter)

## 📝 Notes

- The application runs on `http://localhost:5000` by default
- PDF uploads are temporarily stored in `uploads/` folder
- All dependencies are listed in `requirements.txt`

## ⚠️ Disclaimer

Scores, roadmap, and salary expectations are guidance-based and not absolute hiring decisions. Actual outcomes may vary based on market conditions, interview performance, and other factors.
