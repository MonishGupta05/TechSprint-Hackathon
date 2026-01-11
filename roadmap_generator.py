from collections import defaultdict

class RoadmapGenerator:
    def __init__(self):
        self.learning_durations = {
            'Beginner': {'to_Intermediate': 5, 'to_Advanced': 13},  # weeks
            'Intermediate': {'to_Advanced': 10},  # weeks
            'Advanced': {'mastery': 18}  # weeks
        }
        
        # Skill dependencies
        self.dependencies = {
            'deep learning': ['machine learning', 'python', 'linear algebra'],
            'ml algorithms': ['python', 'statistics'],
            'react': ['javascript', 'html', 'css'],
            'kubernetes': ['docker', 'linux'],
            'docker': ['linux'],
            'data visualization': ['python', 'statistics'],
            'feature engineering': ['python', 'ml algorithms'],
            'deployment': ['python', 'docker'],
            'ci/cd': ['git', 'linux'],
            'transformers': ['deep learning', 'python'],
            'metasploit': ['linux', 'networking'],
            'exploit development': ['linux', 'networking', 'programming'],
            'siem': ['networking', 'os basics'],
            'vulnerability scanning': ['networking', 'linux'],
            'tableau': ['sql', 'data analysis'],
            'static timing analysis': ['verilog', 'timing'],
            'timing': ['digital electronics', 'cmos']
        }
    
    def generate_roadmap(self, user_skills, target_role, available_months, role_data=None):
        """
        Generate step-by-step learning roadmap
        Returns: {
            'phases': [...],
            'total_duration_weeks': ...,
            'parallel_learning': [...],
            'skill_gaps': [...]
        }
        """
        if role_data is None:
            from role_matcher import RoleMatcher
            role_matcher = RoleMatcher()
            if target_role not in role_matcher.roles:
                return {'error': 'Invalid role'}
            role_data = role_matcher.roles[target_role]
        
        if not role_data:
            return {'error': 'Invalid role'}
        
        core_skills = role_data['core_skills']
        
        # Identify skill gaps
        skill_gaps = []
        skill_improvements = []
        
        for skill_name, skill_data in core_skills.items():
            user_skill = user_skills.get(skill_name, None)
            
            if not user_skill:
                skill_gaps.append({
                    'skill': skill_name,
                    'current_level': 'None',
                    'target_level': 'Intermediate',
                    'sub_skills': skill_data.get('sub_skills', []),
                    'weight': skill_data.get('weight', 0.1)
                })
            else:
                current_level = user_skill.get('level', 'Beginner')
                if current_level == 'Beginner':
                    skill_improvements.append({
                        'skill': skill_name,
                        'current_level': current_level,
                        'target_level': 'Intermediate',
                        'sub_skills': skill_data.get('sub_skills', []),
                        'weight': skill_data.get('weight', 0.1)
                    })
                elif current_level == 'Intermediate':
                    skill_improvements.append({
                        'skill': skill_name,
                        'current_level': current_level,
                        'target_level': 'Advanced',
                        'sub_skills': skill_data.get('sub_skills', []),
                        'weight': skill_data.get('weight', 0.1)
                    })
        
        # Sort by weight (priority) and dependencies
        all_skills_to_learn = skill_gaps + skill_improvements
        all_skills_to_learn.sort(key=lambda x: x['weight'], reverse=True)
        
        # Build dependency graph and create phases
        phases = []
        completed_skills = set()
        available_weeks = available_months * 4
        
        current_week = 0
        phase_num = 1
        
        while all_skills_to_learn and current_week < available_weeks:
            phase_skills = []
            phase_duration = 0
            
            # Find skills that can be learned in parallel (no dependencies or dependencies met)
            for skill_item in all_skills_to_learn[:]:
                skill_name = skill_item['skill']
                
                # Check dependencies
                deps = self.dependencies.get(skill_name, [])
                deps_met = all(dep in completed_skills or dep in user_skills for dep in deps)
                
                if deps_met:
                    # Calculate duration
                    if skill_item['current_level'] == 'None':
                        duration = self.learning_durations['Beginner']['to_Intermediate']
                    elif skill_item['current_level'] == 'Beginner':
                        duration = self.learning_durations['Beginner']['to_Intermediate']
                    else:  # Intermediate to Advanced
                        duration = self.learning_durations['Intermediate']['to_Advanced']
                    
                    phase_skills.append({
                        'skill': skill_name,
                        'duration_weeks': duration,
                        'current_level': skill_item['current_level'],
                        'target_level': skill_item['target_level'],
                        'sub_skills': skill_item.get('sub_skills', [])[:3]  # Top 3 sub-skills
                    })
                    
                    phase_duration = max(phase_duration, duration)
                    completed_skills.add(skill_name)
                    all_skills_to_learn.remove(skill_item)
            
            if phase_skills:
                phases.append({
                    'phase': phase_num,
                    'skills': phase_skills,
                    'duration_weeks': phase_duration,
                    'start_week': current_week,
                    'end_week': current_week + phase_duration
                })
                current_week += phase_duration
                phase_num += 1
            else:
                # If no skills can be learned (circular dependencies), break
                break
        
        # Identify parallel learning opportunities
        parallel_learning = []
        for phase in phases:
            if len(phase['skills']) > 1:
                parallel_learning.append({
                    'phase': phase['phase'],
                    'skills': [s['skill'] for s in phase['skills']],
                    'duration_weeks': phase['duration_weeks']
                })
        
        total_duration_weeks = sum(p['duration_weeks'] for p in phases)
        
        return {
            'phases': phases,
            'total_duration_weeks': total_duration_weeks,
            'total_duration_months': round(total_duration_weeks / 4, 1),
            'parallel_learning': parallel_learning,
            'skill_gaps': [s['skill'] for s in skill_gaps],
            'feasible': total_duration_weeks <= available_weeks
        }
