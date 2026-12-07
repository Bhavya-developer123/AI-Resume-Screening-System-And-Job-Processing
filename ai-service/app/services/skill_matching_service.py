
from app.services.skill_normalizer import SkillNormalizer


class SkillMatchingService:

    def __init__(self):
        self.skill_normalizer = SkillNormalizer()

    def match_skills(
        self,
        resume_skills: list,
        required_skills: list,
        preferred_skills: list
    ) -> dict:

        if not isinstance(resume_skills, list):
            raise ValueError("Resume skills must be a list")

        if not isinstance(required_skills, list):
            raise ValueError("Required skills must be a list")

        if not isinstance(preferred_skills, list):
            raise ValueError("Preferred skills must be a list")

        normalized_resume = self.skill_normalizer.normalize_skills(
            resume_skills
        )["skills"]

        normalized_required = self.skill_normalizer.normalize_skills(
            required_skills
        )["skills"]

        normalized_preferred = self.skill_normalizer.normalize_skills(
            preferred_skills
        )["skills"]

        # Create case-insensitive lookup sets.
        resume_lookup = {
            skill.lower(): skill
            for skill in normalized_resume
        }

        matched_required = []
        missing_required = []

        for skill in normalized_required:
            if skill.lower() in resume_lookup:
                matched_required.append(skill)
            else:
                missing_required.append(skill)

        matched_preferred = []
        missing_preferred = []

        for skill in normalized_preferred:
            if skill.lower() in resume_lookup:
                matched_preferred.append(skill)
            else:
                missing_preferred.append(skill)

        total_required = len(normalized_required)
        total_matched = len(matched_required)

        if total_required > 0:
            coverage = (total_matched / total_required) * 100
        else:
            coverage = 0.0

        return {
            "matched_required_skills": matched_required,
            "missing_required_skills": missing_required,
            "matched_preferred_skills": matched_preferred,
            "missing_preferred_skills": missing_preferred,
            "required_skill_coverage": round(coverage, 2),
            "total_required_skills": total_required,
            "total_matched_required_skills": total_matched
        }
