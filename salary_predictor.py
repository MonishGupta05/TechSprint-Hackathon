class SalaryPredictor:
    def __init__(self):
        # Salary ranges by tier and level (in Lakhs per annum)
        self.salary_ranges = {
            'Tier 1': {
                'Entry-Level': {'min': 6, 'max': 8},
                'Mid-Level': {'min': 10, 'max': 15},
                'Advanced': {'min': 20, 'max': 30}
            },
            'Tier 2': {
                'Entry-Level': {'min': 4, 'max': 6},
                'Mid-Level': {'min': 7, 'max': 10},
                'Advanced': {'min': 12, 'max': 20}
            },
            'Tier 3': {
                'Entry-Level': {'min': 3, 'max': 4},
                'Mid-Level': {'min': 5, 'max': 7},
                'Advanced': {'min': 8, 'max': 12}
            }
        }
        
        # Role-specific multipliers (some roles pay more)
        self.role_multipliers = {
            'Machine Learning Engineer': 1.2,
            'AI Researcher': 1.3,
            'Data Scientist': 1.15,
            'Security Engineer': 1.1,
            'DevOps Engineer': 1.1,
            'Product Manager': 1.25,
            'VLSI / ECE Core Engineer': 1.15
        }
    
    def determine_career_level(self, readiness_score, available_months):
        """Determine career level based on readiness and preparation time"""
        if readiness_score >= 80:
            if available_months >= 12:
                return 'Advanced'
            else:
                return 'Mid-Level'
        elif readiness_score >= 60:
            return 'Mid-Level'
        elif readiness_score >= 40:
            return 'Entry-Level'
        else:
            return 'Entry-Level'
    
    def predict_salary(self, role_name, career_level, college_tier, readiness_score):
        """Predict salary for a role"""
        base_range = self.salary_ranges.get(college_tier, self.salary_ranges['Tier 2'])
        level_range = base_range.get(career_level, base_range['Entry-Level'])
        
        # Adjust based on readiness score
        readiness_factor = readiness_score / 100
        min_salary = level_range['min'] * readiness_factor
        max_salary = level_range['max'] * readiness_factor
        
        # Apply role multiplier
        multiplier = self.role_multipliers.get(role_name, 1.0)
        min_salary *= multiplier
        max_salary *= multiplier
        
        return {
            'min': round(min_salary, 1),
            'max': round(max_salary, 1),
            'estimated': round((min_salary + max_salary) / 2, 1)
        }
    
    def predict_career_levels(self, role_scores, college_tier, available_months):
        """Predict career levels and salaries for all roles"""
        predictions = {}
        
        for role_name, data in role_scores.items():
            readiness_score = data['readiness_score']
            career_level = self.determine_career_level(readiness_score, available_months)
            salary = self.predict_salary(role_name, career_level, college_tier, readiness_score)
            
            # Calculate gap to next level
            next_level = self._get_next_level(career_level)
            gap_to_next = self._calculate_gap_to_next(readiness_score, career_level)
            
            predictions[role_name] = {
                'career_level': career_level,
                'salary_range': salary,
                'readiness_score': readiness_score,
                'next_level': next_level,
                'gap_to_next_level': gap_to_next,
                'time_feasible': data.get('time_feasible', False)
            }
        
        return predictions
    
    def _get_next_level(self, current_level):
        """Get next career level"""
        levels = ['Entry-Level', 'Mid-Level', 'Advanced']
        try:
            idx = levels.index(current_level)
            if idx < len(levels) - 1:
                return levels[idx + 1]
        except:
            pass
        return None
    
    def _calculate_gap_to_next(self, readiness_score, current_level):
        """Calculate percentage gap to next level"""
        if current_level == 'Entry-Level':
            target = 60  # Need 60% for Mid-Level
            gap = max(0, target - readiness_score)
            return round(gap, 1)
        elif current_level == 'Mid-Level':
            target = 80  # Need 80% for Advanced
            gap = max(0, target - readiness_score)
            return round(gap, 1)
        else:
            return 0  # Already at highest level
