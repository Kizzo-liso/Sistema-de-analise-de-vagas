from typing import List
import re

class SkillExtractor:
    def __init__(self, skill_patterns: List[str]):
        self.skill_patterns = skill_patterns
        self.skill_regex = re.compile('|'.join(skill_patterns), re.IGNORECASE)

    def extract_skills(self, job_description: str) -> List[str]:
        found_skills = self.skill_regex.findall(job_description)
        return list(set(found_skills))  # Return unique skills

# Example usage
if __name__ == "__main__":
    skill_patterns = [
        r'\bPython\b',
        r'\bJavaScript\b',
        r'\bSQL\b',
        r'\bMachine Learning\b',
        r'\bData Analysis\b',
        r'\bDjango\b',
        r'\bFlask\b',
        r'\bReact\b',
        r'\bNode.js\b',
        r'\bAWS\b',
        r'\bDocker\b',
        r'\bKubernetes\b'
    ]
    
    extractor = SkillExtractor(skill_patterns)
    job_desc = "We are looking for a Python developer with experience in Django and AWS."
    skills = extractor.extract_skills(job_desc)
    print("Extracted Skills:", skills)