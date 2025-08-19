# Clase Candidato para el dataset master_resumes.jsonl
# Proyecto: Talentina MVP - Master de IA

from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import re

@dataclass
class PersonalInfo:
    """Información personal del candidato"""
    name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin: str = ""
    github: str = ""

@dataclass
class Experience:
    """Experiencia laboral individual"""
    company: str = ""
    title: str = ""
    level: str = ""  # entry, mid, senior, expert
    employment_type: str = ""  # full-time, part-time, contract
    start_date: str = ""
    end_date: str = ""
    duration: str = ""
    responsibilities: List[str] = None
    technologies: List[str] = None
    industry: str = ""
    
    def __post_init__(self):
        if self.responsibilities is None:
            self.responsibilities = []
        if self.technologies is None:
            self.technologies = []

@dataclass
class Education:
    """Educación del candidato"""
    degree_level: str = ""  # B.E, M.E, PhD, etc.
    field: str = ""
    institution: str = ""
    location: str = ""
    graduation_year: str = ""
    gpa: Optional[float] = None

@dataclass
class Skill:
    """Skill individual con nivel"""
    name: str = ""
    level: str = ""  # beginner, intermediate, advanced, expert
    category: str = ""  # programming_languages, frameworks, databases, etc.

class Candidato:
    """
    Clase principal para representar un candidato
    Parsea el JSON complejo y extrae información estructurada
    """
    
    def __init__(self, json_data: Dict[str, Any]):
        """
        Inicializa candidato desde datos JSON
        """
        self.raw_data = json_data
        self.personal_info = self._parse_personal_info(json_data.get('personal_info', {}))
        self.experiences = self._parse_experience(json_data.get('experience', []))
        self.education = self._parse_education(json_data.get('education', []))
        self.skills = self._parse_skills(json_data.get('skills', {}))
        self.projects = json_data.get('projects', [])
        self.certifications = json_data.get('certifications', [])
        
        # Campos calculados para filtrado
        self.total_experience_years = self._calculate_total_experience()
        self.technical_skills = self._extract_technical_skills()
        self.programming_languages = self._extract_programming_languages()
        self.current_level = self._determine_current_level()
        self.industries = self._extract_industries()
    
    def _parse_personal_info(self, personal_data: Dict) -> PersonalInfo:
        """Extrae información personal"""
        return PersonalInfo(
            name=personal_data.get('name', ''),
            email=personal_data.get('email', ''),
            phone=personal_data.get('phone', ''),
            location=personal_data.get('location', ''),
            linkedin=personal_data.get('linkedin', ''),
            github=personal_data.get('github', '')
        )
    
    def _parse_experience(self, exp_data: List[Dict]) -> List[Experience]:
        """Parsea experiencia laboral"""
        experiences = []
        
        for exp in exp_data:
            # Extraer tecnologías del entorno técnico
            tech_env = exp.get('technical_environment', {})
            technologies = tech_env.get('technologies', [])
            
            # Obtener info de la empresa
            company_info = exp.get('company_info', {})
            
            experience = Experience(
                company=exp.get('company', ''),
                title=exp.get('title', ''),
                level=exp.get('level', ''),
                employment_type=exp.get('employment_type', ''),
                start_date=exp.get('dates', {}).get('start', ''),
                end_date=exp.get('dates', {}).get('end', ''),
                duration=exp.get('dates', {}).get('duration', ''),
                responsibilities=exp.get('responsibilities', []),
                technologies=technologies,
                industry=company_info.get('industry', '')
            )
            experiences.append(experience)
        
        return experiences
    
    def _parse_education(self, edu_data: List[Dict]) -> List[Education]:
        """Parsea educación"""
        education = []
        
        for edu in edu_data:
            degree_info = edu.get('degree', {})
            institution_info = edu.get('institution', {})
            dates_info = edu.get('dates', {})
            achievements = edu.get('achievements', {})
            
            education_item = Education(
                degree_level=degree_info.get('level', ''),
                field=degree_info.get('field', ''),
                institution=institution_info.get('name', ''),
                location=institution_info.get('location', ''),
                graduation_year=dates_info.get('expected_graduation', ''),
                gpa=achievements.get('gpa')
            )
            education.append(education_item)
        
        return education
    
    def _parse_skills(self, skills_data: Dict) -> List[Skill]:
        """Parsea skills técnicos"""
        skills = []
        
        technical = skills_data.get('technical', {})
        
        # Iterar por categorías técnicas
        for category, skill_list in technical.items():
            if isinstance(skill_list, list):
                for skill_item in skill_list:
                    if isinstance(skill_item, dict):
                        skill = Skill(
                            name=skill_item.get('name', ''),
                            level=skill_item.get('level', ''),
                            category=category
                        )
                        skills.append(skill)
        
        return skills
    
    def _calculate_total_experience(self) -> float:
        """Calcula años totales de experiencia"""
        total_years = 0.0
        
        for exp in self.experiences:
            duration = exp.duration.lower()
            
            # Parsear duración (ej: "3 years", "1 year 6 months", "6 months")
            years_match = re.search(r'(\d+)\s*years?', duration)
            months_match = re.search(r'(\d+)\s*months?', duration)
            
            years = int(years_match.group(1)) if years_match else 0
            months = int(months_match.group(1)) if months_match else 0
            
            total_years += years + (months / 12)
        
        return round(total_years, 1)
    
    def _extract_technical_skills(self) -> List[str]:
        """Extrae lista de todas las skills técnicas"""
        return [skill.name for skill in self.skills if skill.name != 'Unknown']
    
    def _extract_programming_languages(self) -> List[str]:
        """Extrae solo lenguajes de programación"""
        return [
            skill.name for skill in self.skills 
            if skill.category == 'programming_languages' and skill.name != 'Unknown'
        ]
    
    def _determine_current_level(self) -> str:
        """Determina el nivel actual basado en experiencia"""
        if not self.experiences:
            return 'entry'
        
        # Tomar el nivel del trabajo más reciente
        latest_exp = self.experiences[0]  # Asumiendo que están ordenados
        return latest_exp.level
    
    def _extract_industries(self) -> List[str]:
        """Extrae industrias en las que ha trabajado"""
        industries = set()
        for exp in self.experiences:
            if exp.industry and exp.industry != 'Unknown':
                industries.add(exp.industry)
        return list(industries)
    
    def has_skill(self, skill_name: str, min_level: str = 'beginner') -> bool:
        """
        Verifica si tiene una skill específica con nivel mínimo
        """
        level_hierarchy = {'beginner': 1, 'intermediate': 2, 'advanced': 3, 'expert': 4}
        min_level_value = level_hierarchy.get(min_level, 1)
        
        for skill in self.skills:
            if skill.name.lower() == skill_name.lower():
                skill_level_value = level_hierarchy.get(skill.level, 1)
                return skill_level_value >= min_level_value
        
        return False
    
    def has_experience_in_industry(self, industry: str) -> bool:
        """Verifica si tiene experiencia en una industria específica"""
        return industry.lower() in [ind.lower() for ind in self.industries]
    
    def meets_experience_requirement(self, min_years: float) -> bool:
        """Verifica si cumple con requisito mínimo de experiencia"""
        return self.total_experience_years >= min_years
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte a diccionario para exportación"""
        return {
            'nombre': self.personal_info.name,
            'email': self.personal_info.email,
            'ubicacion': self.personal_info.location,
            'telefono': self.personal_info.phone,
            'linkedin': self.personal_info.linkedin,
            'años_experiencia': self.total_experience_years,
            'nivel_actual': self.current_level,
            'skills_tecnicas': self.technical_skills,
            'lenguajes_programacion': self.programming_languages,
            'industrias': self.industries,
            'educacion': [
                {
                    'titulo': edu.degree_level,
                    'campo': edu.field,
                    'institucion': edu.institution,
                    'año_graduacion': edu.graduation_year
                }
                for edu in self.education
            ],
            'experiencia_reciente': {
                'empresa': self.experiences[0].company if self.experiences else '',
                'cargo': self.experiences[0].title if self.experiences else '',
                'tecnologias': self.experiences[0].technologies if self.experiences else []
            }
        }
    
    def __str__(self) -> str:
        """Representación string del candidato"""
        return f"Candidato({self.personal_info.name}, {self.total_experience_years} años exp, {len(self.technical_skills)} skills)"
    
    def __repr__(self) -> str:
        return self.__str__()
