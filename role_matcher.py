from collections import defaultdict

class RoleMatcher:
    def __init__(self):
        self.roles = self._define_roles()
    
    def _define_roles(self):
        """Define 15 high-demand roles with skill requirements"""
        return {
            'Business Analyst': {
                'core_skills': {
                    'excel': {'weight': 0.25, 'sub_skills': ['pivot tables', 'vlookup', 'macros', 'formulas']},
                    'sql': {'weight': 0.20, 'sub_skills': ['queries', 'joins', 'aggregations']},
                    'powerpoint': {'weight': 0.15, 'sub_skills': ['presentations', 'storytelling']},
                    'tableau': {'weight': 0.20, 'sub_skills': ['dashboards', 'filters', 'visualizations']},
                    'data cleaning': {'weight': 0.10, 'sub_skills': ['data validation', 'data quality']},
                    'business strategy': {'weight': 0.10, 'sub_skills': ['market analysis', 'requirements']}
                },
                'soft_skills': ['communication', 'stakeholder management', 'analytical thinking'],
                'optional_skills': ['python', 'statistics']
            },
            'Data Analyst': {
                'core_skills': {
                    'excel': {'weight': 0.20, 'sub_skills': ['pivot tables', 'vlookup', 'charts']},
                    'python': {'weight': 0.25, 'sub_skills': ['pandas', 'numpy', 'matplotlib']},
                    'sql': {'weight': 0.25, 'sub_skills': ['queries', 'joins', 'cte', 'window functions']},
                    'statistics': {'weight': 0.15, 'sub_skills': ['descriptive stats', 'hypothesis testing']},
                    'data visualization': {'weight': 0.15, 'sub_skills': ['charts', 'dashboards', 'storytelling']}
                },
                'soft_skills': ['analytical thinking', 'communication'],
                'optional_skills': ['tableau', 'power bi', 'r']
            },
            'Data Scientist': {
                'core_skills': {
                    'python': {'weight': 0.25, 'sub_skills': ['pandas', 'numpy', 'matplotlib', 'scikit-learn']},
                    'sql': {'weight': 0.15, 'sub_skills': ['queries', 'joins', 'data extraction']},
                    'statistics': {'weight': 0.20, 'sub_skills': ['probability', 'hypothesis testing', 'regression']},
                    'ml algorithms': {'weight': 0.25, 'sub_skills': ['regression', 'classification', 'clustering']},
                    'data visualization': {'weight': 0.10, 'sub_skills': ['matplotlib', 'seaborn', 'plotly']},
                    'deep learning basics': {'weight': 0.05, 'sub_skills': ['neural networks', 'tensorflow basics']}
                },
                'soft_skills': ['problem solving', 'analytical thinking'],
                'optional_skills': ['r', 'tableau', 'big data']
            },
            'Product Manager': {
                'core_skills': {
                    'roadmaps': {'weight': 0.20, 'sub_skills': ['product planning', 'prioritization']},
                    'market research': {'weight': 0.15, 'sub_skills': ['user research', 'competitive analysis']},
                    'agile': {'weight': 0.20, 'sub_skills': ['scrum', 'sprints', 'backlog management']},
                    'jira': {'weight': 0.15, 'sub_skills': ['ticket management', 'epics', 'user stories']},
                    'analytics': {'weight': 0.15, 'sub_skills': ['metrics', 'kpis', 'data analysis']},
                    'strategy': {'weight': 0.15, 'sub_skills': ['go-to-market', 'product vision']}
                },
                'soft_skills': ['leadership', 'communication', 'stakeholder management'],
                'optional_skills': ['sql', 'excel', 'powerpoint']
            },
            'Machine Learning Engineer': {
                'core_skills': {
                    'python': {'weight': 0.20, 'sub_skills': ['pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch']},
                    'linear algebra': {'weight': 0.10, 'sub_skills': ['matrices', 'vectors', 'calculus']},
                    'ml algorithms': {'weight': 0.25, 'sub_skills': ['regression', 'classification', 'clustering', 'feature engineering']},
                    'feature engineering': {'weight': 0.15, 'sub_skills': ['feature selection', 'feature scaling', 'encoding']},
                    'deep learning': {'weight': 0.20, 'sub_skills': ['neural networks', 'cnn', 'rnn', 'transformers']},
                    'deployment': {'weight': 0.10, 'sub_skills': ['model serving', 'api development', 'mlops']}
                },
                'soft_skills': ['problem solving', 'analytical thinking'],
                'optional_skills': ['docker', 'kubernetes', 'cloud']
            },
            'AI Researcher': {
                'core_skills': {
                    'python': {'weight': 0.25, 'sub_skills': ['numpy', 'scipy', 'tensorflow', 'pytorch']},
                    'math': {'weight': 0.25, 'sub_skills': ['linear algebra', 'calculus', 'probability', 'statistics']},
                    'ml algorithms': {'weight': 0.25, 'sub_skills': ['supervised learning', 'unsupervised learning', 'reinforcement learning']},
                    'data analysis': {'weight': 0.10, 'sub_skills': ['experimental design', 'hypothesis testing']},
                    'novel model development': {'weight': 0.15, 'sub_skills': ['research methodology', 'paper reading', 'implementation']}
                },
                'soft_skills': ['research skills', 'problem solving'],
                'optional_skills': ['r', 'matlab', 'cuda']
            },
            'NLP Engineer': {
                'core_skills': {
                    'python': {'weight': 0.25, 'sub_skills': ['numpy', 'pandas', 'nltk', 'spacy']},
                    'text processing': {'weight': 0.20, 'sub_skills': ['tokenization', 'stemming', 'lemmatization']},
                    'nltk': {'weight': 0.15, 'sub_skills': ['text preprocessing', 'corpus analysis']},
                    'spacy': {'weight': 0.15, 'sub_skills': ['ner', 'pos tagging', 'dependency parsing']},
                    'sentiment analysis': {'weight': 0.15, 'sub_skills': ['classification', 'text classification']},
                    'transformers': {'weight': 0.10, 'sub_skills': ['bert', 'gpt', 'fine-tuning']}
                },
                'soft_skills': ['problem solving', 'analytical thinking'],
                'optional_skills': ['deep learning', 'tensorflow', 'pytorch']
            },
            'Cybersecurity Analyst': {
                'core_skills': {
                    'networking': {'weight': 0.25, 'sub_skills': ['tcp/ip', 'dns', 'network protocols', 'osi model']},
                    'os basics': {'weight': 0.15, 'sub_skills': ['linux', 'windows', 'system administration']},
                    'firewalls': {'weight': 0.15, 'sub_skills': ['firewall rules', 'network security']},
                    'vulnerability scanning': {'weight': 0.20, 'sub_skills': ['nmap', 'nessus', 'vulnerability assessment']},
                    'siem': {'weight': 0.15, 'sub_skills': ['log analysis', 'security monitoring', 'incident detection']},
                    'incident response': {'weight': 0.10, 'sub_skills': ['forensics', 'threat analysis', 'remediation']}
                },
                'soft_skills': ['analytical thinking', 'attention to detail'],
                'optional_skills': ['python', 'scripting', 'malware analysis']
            },
            'Ethical Hacker / Pen Tester': {
                'core_skills': {
                    'networking': {'weight': 0.20, 'sub_skills': ['tcp/ip', 'network protocols', 'subnetting']},
                    'linux': {'weight': 0.20, 'sub_skills': ['bash scripting', 'system commands', 'permissions']},
                    'vulnerability assessment': {'weight': 0.25, 'sub_skills': ['penetration testing', 'security testing']},
                    'metasploit': {'weight': 0.15, 'sub_skills': ['exploit development', 'payload generation']},
                    'exploit development': {'weight': 0.20, 'sub_skills': ['buffer overflow', 'code injection', 'reverse engineering']}
                },
                'soft_skills': ['problem solving', 'ethical mindset'],
                'optional_skills': ['python', 'wireshark', 'burp suite']
            },
            'Security Engineer': {
                'core_skills': {
                    'networking': {'weight': 0.20, 'sub_skills': ['tcp/ip', 'network architecture', 'vpn']},
                    'os': {'weight': 0.15, 'sub_skills': ['linux', 'windows', 'system hardening']},
                    'firewalls': {'weight': 0.20, 'sub_skills': ['firewall configuration', 'network security']},
                    'ids/ips': {'weight': 0.15, 'sub_skills': ['intrusion detection', 'intrusion prevention']},
                    'cloud security': {'weight': 0.30, 'sub_skills': ['aws security', 'azure security', 'iam', 'encryption']}
                },
                'soft_skills': ['problem solving', 'analytical thinking'],
                'optional_skills': ['docker', 'kubernetes', 'python']
            },
            'Backend Developer': {
                'core_skills': {
                    'python': {'weight': 0.30, 'sub_skills': ['flask', 'django', 'fastapi', 'rest apis']},
                    'java': {'weight': 0.25, 'sub_skills': ['spring boot', 'rest apis', 'microservices']},
                    'git': {'weight': 0.10, 'sub_skills': ['version control', 'branching', 'merging']},
                    'rest apis': {'weight': 0.20, 'sub_skills': ['api design', 'http methods', 'authentication']},
                    'databases': {'weight': 0.15, 'sub_skills': ['sql', 'nosql', 'database design', 'orm']}
                },
                'soft_skills': ['problem solving', 'collaboration'],
                'optional_skills': ['docker', 'kubernetes', 'system design']
            },
            'Frontend Developer': {
                'core_skills': {
                    'html': {'weight': 0.15, 'sub_skills': ['html5', 'semantic html', 'accessibility']},
                    'css': {'weight': 0.15, 'sub_skills': ['css3', 'flexbox', 'grid', 'animations']},
                    'javascript': {'weight': 0.25, 'sub_skills': ['es6+', 'dom manipulation', 'async programming']},
                    'react': {'weight': 0.30, 'sub_skills': ['components', 'hooks', 'state management', 'routing']},
                    'responsive design': {'weight': 0.10, 'sub_skills': ['mobile-first', 'media queries', 'cross-browser']},
                    'optimization': {'weight': 0.05, 'sub_skills': ['performance', 'lazy loading', 'code splitting']}
                },
                'soft_skills': ['attention to detail', 'creativity'],
                'optional_skills': ['typescript', 'next.js', 'vue', 'angular']
            },
            'Full Stack Developer': {
                'core_skills': {
                    'html': {'weight': 0.10, 'sub_skills': ['html5', 'semantic html']},
                    'css': {'weight': 0.10, 'sub_skills': ['css3', 'responsive design']},
                    'javascript': {'weight': 0.15, 'sub_skills': ['es6+', 'node.js', 'react']},
                    'python': {'weight': 0.20, 'sub_skills': ['flask', 'django', 'rest apis']},
                    'java': {'weight': 0.15, 'sub_skills': ['spring boot', 'backend development']},
                    'databases': {'weight': 0.15, 'sub_skills': ['sql', 'nosql', 'database design']},
                    'deployment': {'weight': 0.10, 'sub_skills': ['ci/cd', 'cloud deployment', 'docker']},
                    'ci/cd': {'weight': 0.05, 'sub_skills': ['jenkins', 'github actions', 'automated testing']}
                },
                'soft_skills': ['problem solving', 'full-stack thinking'],
                'optional_skills': ['kubernetes', 'aws', 'azure']
            },
            'DevOps Engineer': {
                'core_skills': {
                    'linux': {'weight': 0.15, 'sub_skills': ['bash scripting', 'system administration', 'commands']},
                    'git': {'weight': 0.10, 'sub_skills': ['version control', 'branching strategies']},
                    'docker': {'weight': 0.20, 'sub_skills': ['docker compose', 'images', 'containers', 'dockerfile']},
                    'ci/cd': {'weight': 0.20, 'sub_skills': ['jenkins', 'github actions', 'gitlab ci', 'automated pipelines']},
                    'kubernetes': {'weight': 0.25, 'sub_skills': ['pods', 'services', 'deployments', 'kubectl']},
                    'cloud infrastructure': {'weight': 0.10, 'sub_skills': ['aws', 'azure', 'gcp', 'infrastructure as code']}
                },
                'soft_skills': ['problem solving', 'automation mindset'],
                'optional_skills': ['terraform', 'ansible', 'monitoring']
            },
            'VLSI / ECE Core Engineer': {
                'core_skills': {
                    'digital electronics': {'weight': 0.20, 'sub_skills': ['logic gates', 'boolean algebra', 'combinational circuits']},
                    'semiconductor basics': {'weight': 0.15, 'sub_skills': ['pn junction', 'mosfet', 'cmos']},
                    'verilog': {'weight': 0.25, 'sub_skills': ['hdl', 'rtl design', 'synthesis']},
                    'cmos': {'weight': 0.15, 'sub_skills': ['cmos logic', 'power consumption', 'scaling']},
                    'timing': {'weight': 0.15, 'sub_skills': ['setup time', 'hold time', 'clock domains']},
                    'static timing analysis': {'weight': 0.10, 'sub_skills': ['sta', 'timing constraints', 'path analysis']}
                },
                'soft_skills': ['attention to detail', 'analytical thinking'],
                'optional_skills': ['systemverilog', 'uvm', 'low power design']
            }
        }
    
    def get_all_roles(self):
        """Get list of all available roles"""
        return list(self.roles.keys())
    
    def _calculate_skill_score(self, user_skill_level, required_weight, sub_skill_coverage):
        """Calculate score for a single skill"""
        level_scores = {'Beginner': 0.4, 'Intermediate': 0.7, 'Advanced': 1.0}
        base_score = level_scores.get(user_skill_level, 0.2)
        
        # Adjust for sub-skill coverage
        sub_skill_bonus = sub_skill_coverage * 0.2  # Up to 20% bonus
        
        return (base_score + sub_skill_bonus) * required_weight
    
    def _check_sub_skills(self, user_skills, role_skill, skill_name):
        """Check how many sub-skills the user has"""
        required_sub_skills = role_skill.get('sub_skills', [])
        if not required_sub_skills:
            return 0.5  # Default if no sub-skills defined
        
        # Simple check: if user has the main skill, assume some sub-skill knowledge
        if skill_name in user_skills:
            return 0.6  # Assume 60% sub-skill coverage if main skill exists
        
        return 0.0
    
    def calculate_readiness(self, user_skills, available_months, soft_skills):
        """
        Calculate readiness score for all roles
        Returns dict: role_name -> {readiness_score, confidence, skill_gaps, time_feasible}
        """
        results = {}
        
        for role_name, role_data in self.roles.items():
            core_skills = role_data['core_skills']
            required_soft_skills = role_data.get('soft_skills', [])
            
            total_score = 0.0
            total_weight = 0.0
            skill_gaps = []
            skill_scores = {}
            
            # Calculate scores for core skills
            for skill_name, skill_data in core_skills.items():
                weight = skill_data['weight']
                total_weight += weight
                
                # Check if user has this skill
                user_skill = user_skills.get(skill_name, None)
                
                if user_skill:
                    level = user_skill.get('level', 'Beginner')
                    confidence = user_skill.get('confidence', 50)
                    
                    sub_skill_coverage = self._check_sub_skills(user_skills, skill_data, skill_name)
                    skill_score = self._calculate_skill_score(level, weight, sub_skill_coverage)
                    
                    total_score += skill_score
                    skill_scores[skill_name] = {
                        'score': skill_score / weight if weight > 0 else 0,
                        'level': level,
                        'confidence': confidence
                    }
                else:
                    skill_gaps.append(skill_name)
                    skill_scores[skill_name] = {
                        'score': 0,
                        'level': 'None',
                        'confidence': 0
                    }
            
            # Normalize score
            readiness_score = (total_score / total_weight * 100) if total_weight > 0 else 0
            
            # Add soft skill bonus (up to 10%)
            soft_skill_bonus = 0
            matched_soft_skills = [s for s in soft_skills if s.lower() in [ss.lower() for ss in required_soft_skills]]
            if required_soft_skills:
                soft_skill_bonus = (len(matched_soft_skills) / len(required_soft_skills)) * 10
            
            readiness_score = min(100, readiness_score + soft_skill_bonus)
            
            # Calculate average confidence
            confidences = [s.get('confidence', 0) for s in skill_scores.values()]
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            # Check time feasibility
            time_feasible = self._check_time_feasibility(skill_gaps, available_months)
            
            results[role_name] = {
                'readiness_score': round(readiness_score, 2),
                'confidence': round(avg_confidence, 2),
                'skill_gaps': skill_gaps,
                'skill_scores': skill_scores,
                'time_feasible': time_feasible,
                'soft_skills_match': len(matched_soft_skills)
            }
        
        return results
    
    def _check_time_feasibility(self, skill_gaps, available_months):
        """Check if missing skills can be learned in available time"""
        if not skill_gaps:
            return True
        
        # Rough estimate: each missing core skill takes 2-3 months to learn from scratch
        estimated_months = len(skill_gaps) * 2.5
        
        return estimated_months <= available_months
    
    def get_alternative_roles(self, role_scores, best_fit_role, available_months):
        """Get alternative roles ranked by readiness and feasibility"""
        alternatives = []
        
        for role_name, data in role_scores.items():
            if role_name == best_fit_role:
                continue
            
            alternatives.append({
                'role': role_name,
                'readiness_score': data['readiness_score'],
                'confidence': data['confidence'],
                'time_feasible': data['time_feasible'],
                'skill_gaps_count': len(data['skill_gaps'])
            })
        
        # Sort by readiness score, then by time feasibility
        alternatives.sort(key=lambda x: (x['time_feasible'], x['readiness_score']), reverse=True)
        
        return alternatives[:5]  # Top 5 alternatives
