import re

from app.services.skill_extractor import SkillExtractor
from app.services.skill_normalizer import SkillNormalizer


class JobDescriptionProcessor:

    def __init__(self):
        self.skill_extractor = SkillExtractor()
        self.skill_normalizer = SkillNormalizer()

        self.required_headings = [
            "required skills",
            "requirements",
            "technical requirements",
            "must have skills"
        ]

        self.preferred_headings = [
            "preferred skills",
            "good to have",
            "nice to have",
            "preferred qualifications"
        ]

        self.experience_headings = [
            "experience",
            "work experience",
            "years of experience"
        ]

    def process_job_description(self, text: str) -> dict:

        if not isinstance(text, str):
            raise ValueError("Job description must be a string")

        if not text.strip():
            raise ValueError("Job description cannot be empty")

        required_text = []
        preferred_text = []
        current_section = None

        lines = text.splitlines()

        for line in lines:

            line = line.strip()

            if not line:
                continue

            heading = re.sub(r"[:\s]+$", "", line).strip().lower()

            if heading in self.required_headings:
                current_section = "required"
                continue

            if heading in self.preferred_headings:
                current_section = "preferred"
                continue

            if heading in self.experience_headings:
                current_section = "experience"
                continue

            if heading in ["responsibilities", "job description", "about the role"]:
                current_section = None
                continue

            if current_section == "required":
                required_text.append(line)

            elif current_section == "preferred":
                preferred_text.append(line)

        required_result = (
            self.skill_extractor.extract_skills(" ".join(required_text))
            if required_text else {"skills": []}
        )

        preferred_result = (
            self.skill_extractor.extract_skills(" ".join(preferred_text))
            if preferred_text else {"skills": []}
        )

        required_normalized = self.skill_normalizer.normalize_skills(
            required_result["skills"]
        )

        preferred_normalized = self.skill_normalizer.normalize_skills(
            preferred_result["skills"]
        )

        required_skills = required_normalized["skills"]

        preferred_skills = preferred_normalized["skills"]

        # Avoid listing the same skill as both required and preferred.
        preferred_skills = [
            skill for skill in preferred_skills
            if skill not in required_skills
        ]

        # Find an experience value such as "2 years" or "3+ years".
        experience_match = re.search(
            r"(\d+(?:\.\d+)?\+?\s*(?:years?|yrs?))",
            text,
            re.IGNORECASE
        )

        experience = (
            experience_match.group(1)
            if experience_match
            else "Not specified"
        )

        return {
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "experience": experience
        }