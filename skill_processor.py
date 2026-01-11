from fuzzywuzzy import fuzz, process
import re
from collections import defaultdict

class SkillProcessor:
    def __init__(self):
        # Skill normalization dictionary
        self.skill_aliases = {
            'python': ['python', 'py', 'python3', 'python programming'],
            'excel': ['excel', 'ms excel', 'microsoft excel', 'spreadsheet'],
            'sql': ['sql', 'mysql', 'postgresql', 'database', 'db'],
            'javascript': ['javascript', 'js', 'ecmascript', 'node.js'],
            'react': ['react', 'reactjs', 'react.js', 'reactjs'],
            'html': ['html', 'html5', 'hypertext markup language'],
            'css': ['css', 'css3', 'cascading style sheets'],
            'java': ['java', 'java programming', 'j2ee'],
            'machine learning': ['machine learning', 'ml', 'ai', 'artificial intelligence'],
            'deep learning': ['deep learning', 'neural networks', 'cnn', 'rnn'],
            'docker': ['docker', 'docker compose', 'containerization'],
            'kubernetes': ['kubernetes', 'k8s', 'container orchestration'],
            'git': ['git', 'version control', 'github', 'gitlab'],
            'linux': ['linux', 'unix', 'bash', 'shell scripting'],
            'tableau': ['tableau', 'data visualization', 'bi tools'],
            'powerpoint': ['powerpoint', 'ppt', 'presentation'],
            'statistics': ['statistics', 'stats', 'statistical analysis'],
            'networking': ['networking', 'tcp/ip', 'dns', 'network protocols'],
            'cybersecurity': ['cybersecurity', 'security', 'infosec'],
            'agile': ['agile', 'scrum', 'kanban', 'agile methodology'],
        }
        
        # Reverse mapping for quick lookup
        self.normalized_skills = {}
        for normalized, aliases in self.skill_aliases.items():
            for alias in aliases:
                self.normalized_skills[alias.lower()] = normalized
        
        # Common skill keywords to extract from text
        self.skill_keywords = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node.js',
            'sql', 'mysql', 'postgresql', 'mongodb', 'database',
            'html', 'css', 'bootstrap', 'tailwind',
            'excel', 'tableau', 'power bi', 'powerpoint',
            'docker', 'kubernetes', 'jenkins', 'git', 'github',
            'linux', 'aws', 'azure', 'gcp', 'cloud',
            'machine learning', 'deep learning', 'ai', 'nlp',
            'cybersecurity', 'networking', 'firewall', 'penetration testing',
            'agile', 'scrum', 'jira', 'confluence',
            'statistics', 'data analysis', 'data science',
            'rest api', 'graphql', 'microservices',
            'verilog', 'vlsi', 'cmos', 'digital electronics'
        ]
    
    def normalize_skill_name(self, skill_name):
        """Normalize skill name using fuzzy matching"""
        skill_lower = skill_name.lower().strip()
        
        # Direct match
        if skill_lower in self.normalized_skills:
            return self.normalized_skills[skill_lower]
        
        # Fuzzy match against known skills
        best_match = process.extractOne(skill_lower, self.normalized_skills.keys(), scorer=fuzz.ratio)
        if best_match and best_match[1] >= 80:  # 80% similarity threshold
            return self.normalized_skills[best_match[0]]
        
        # Return original if no match found
        return skill_lower
    
    def extract_skills_from_text(self, text):
        """Extract skills from resume text"""
        if not text:
            return []
        
        text_lower = text.lower()
        extracted = []
        
        # Find skill mentions
        for keyword in self.skill_keywords:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(keyword) + r'\b'
            if re.search(pattern, text_lower, re.IGNORECASE):
                normalized = self.normalize_skill_name(keyword)
                if normalized not in extracted:
                    extracted.append(normalized)
        
        # Also look for common patterns like "proficient in X", "experience with Y"
        patterns = [
            r'(?:proficient|experienced|skilled|familiar|expert)\s+(?:in|with|at)\s+([a-z\s]+?)(?:\.|,|;|$)',
            r'(?:knowledge|experience|skills?)\s+(?:in|with|of)\s+([a-z\s,]+?)(?:\.|,|;|$)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            for match in matches:
                skills = [s.strip() for s in match.split(',')]
                for skill in skills:
                    normalized = self.normalize_skill_name(skill)
                    if normalized and normalized not in extracted:
                        extracted.append(normalized)
        
        return extracted
    
    def process_skills(self, manual_skills, resume_skills):
        """
        Process and merge skills from manual input and resume
        Returns dict with skill_name -> {level, confidence, source}
        """
        processed = {}
        
        # Process manual skills (higher confidence)
        for skill in manual_skills:
            name = skill.get('name', '').strip()
            level = skill.get('level', 'Beginner').strip()
            if name:
                normalized = self.normalize_skill_name(name)
                if normalized in processed:
                    # Merge: keep higher confidence or higher level
                    existing = processed[normalized]
                    if level == 'Advanced' or (level == 'Intermediate' and existing['level'] == 'Beginner'):
                        processed[normalized] = {
                            'level': level,
                            'confidence': 90,  # Manual input has high confidence
                            'source': 'manual'
                        }
                else:
                    processed[normalized] = {
                        'level': level,
                        'confidence': 90,
                        'source': 'manual'
                    }
        
        # Process resume skills (lower confidence, default to Beginner)
        for skill_name in resume_skills:
            normalized = self.normalize_skill_name(skill_name)
            if normalized not in processed:
                processed[normalized] = {
                    'level': 'Beginner',  # Default from resume
                    'confidence': 60,  # Lower confidence from resume parsing
                    'source': 'resume'
                }
            else:
                # If already exists from manual, keep manual but increase confidence
                if processed[normalized]['source'] == 'manual':
                    processed[normalized]['confidence'] = min(95, processed[normalized]['confidence'] + 5)
        
        return processed
