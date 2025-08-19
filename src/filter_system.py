# Sistema de filtros para candidatos del dataset JSON
# Proyecto: Talentina MVP - Master de IA

import json
from typing import List, Dict, Any, Callable, Optional
from datetime import datetime
from dataclasses import dataclass
from candidate import Candidato
from parser import JSONLParser

@dataclass
class FilterCriteria:
    """Criterios de filtrado configurables"""
    
    # Experiencia
    min_years_experience: Optional[float] = None
    max_years_experience: Optional[float] = None
    required_levels: Optional[List[str]] = None  # ['entry', 'mid', 'senior', 'expert']
    
    # Skills técnicas
    required_skills: Optional[List[str]] = None
    skill_min_level: str = 'beginner'  # Nivel mínimo requerido
    min_skills_count: Optional[int] = None
    
    # Lenguajes de programación específicos
    required_programming_languages: Optional[List[str]] = None
    
    # Industria
    required_industries: Optional[List[str]] = None
    excluded_industries: Optional[List[str]] = None
    
    # Ubicación
    preferred_locations: Optional[List[str]] = None
    
    # Educación
    required_degree_levels: Optional[List[str]] = None  # ['B.E', 'M.E', 'PhD']
    required_fields: Optional[List[str]] = None
    
    # Disponibilidad de contacto
    must_have_email: bool = False
    must_have_phone: bool = False
    must_have_linkedin: bool = False

class CandidateFilter:
    """
    Sistema de filtros para candidatos
    Permite múltiples criterios y exportación de resultados
    """
    
    def __init__(self, dataset_path: str = "master_resumes.jsonl"):
        self.dataset_path = dataset_path
        self.parser = JSONLParser(dataset_path)
        self.last_filter_stats = {}
    
    def filter_candidates(self, criteria: FilterCriteria, max_results: Optional[int] = None) -> List[Candidato]:
        """
        Aplica filtros a los candidatos según criterios especificados
        """
        print(f"INICIANDO FILTRADO DE CANDIDATOS")
        print("=" * 50)
        print(f"Dataset: {self.dataset_path}")
        
        # Inicializar estadísticas
        stats = {
            'total_candidates': 0,
            'filtered_candidates': 0,
            'criteria_applied': self._get_criteria_summary(criteria),
            'filter_breakdown': {}
        }
        
        filtered_candidates = []
        
        # Procesar candidatos usando generador (eficiente para datasets grandes)
        for candidato in self.parser.parse_candidates_generator():
            stats['total_candidates'] += 1
            
            # Aplicar todos los filtros
            if self._passes_all_filters(candidato, criteria, stats):
                filtered_candidates.append(candidato)
                stats['filtered_candidates'] += 1
                
                # Limitar resultados si se especifica
                if max_results and len(filtered_candidates) >= max_results:
                    break
            
            # Mostrar progreso cada 1000 candidatos
            if stats['total_candidates'] % 1000 == 0:
                current_rate = (stats['filtered_candidates'] / stats['total_candidates']) * 100
                print(f"Procesados: {stats['total_candidates']}, Filtrados: {stats['filtered_candidates']} ({current_rate:.1f}%)")
        
        # Guardar estadísticas
        self.last_filter_stats = stats
        
        # Mostrar resumen
        self._print_filter_summary(stats)
        
        return filtered_candidates
    
    def _passes_all_filters(self, candidato: Candidato, criteria: FilterCriteria, stats: Dict) -> bool:
        """
        Verifica si un candidato pasa todos los filtros
        """
        filters = [
            ('experience_years', self._filter_by_experience_years),
            ('experience_level', self._filter_by_experience_level),
            ('required_skills', self._filter_by_required_skills),
            ('programming_languages', self._filter_by_programming_languages),
            ('industries', self._filter_by_industries),
            ('location', self._filter_by_location),
            ('education', self._filter_by_education),
            ('contact_info', self._filter_by_contact_info)
        ]
        
        for filter_name, filter_func in filters:
            if not filter_func(candidato, criteria):
                # Incrementar contador de rechazo por este filtro
                stats['filter_breakdown'][filter_name] = stats['filter_breakdown'].get(filter_name, 0) + 1
                return False
        
        return True
    
    def _filter_by_experience_years(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por años de experiencia"""
        if criteria.min_years_experience is not None:
            if candidato.total_experience_years < criteria.min_years_experience:
                return False
        
        if criteria.max_years_experience is not None:
            if candidato.total_experience_years > criteria.max_years_experience:
                return False
        
        return True
    
    def _filter_by_experience_level(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por nivel de experiencia"""
        if criteria.required_levels:
            return candidato.current_level in criteria.required_levels
        return True
    
    def _filter_by_required_skills(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por skills técnicas requeridas"""
        if criteria.required_skills:
            for skill in criteria.required_skills:
                if not candidato.has_skill(skill, criteria.skill_min_level):
                    return False
        
        if criteria.min_skills_count:
            if len(candidato.technical_skills) < criteria.min_skills_count:
                return False
        
        return True
    
    def _filter_by_programming_languages(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por lenguajes de programación específicos"""
        if criteria.required_programming_languages:
            candidate_languages = [lang.lower() for lang in candidato.programming_languages]
            for required_lang in criteria.required_programming_languages:
                if required_lang.lower() not in candidate_languages:
                    return False
        return True
    
    def _filter_by_industries(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por industria"""
        if criteria.required_industries:
            has_required_industry = any(
                candidato.has_experience_in_industry(industry) 
                for industry in criteria.required_industries
            )
            if not has_required_industry:
                return False
        
        if criteria.excluded_industries:
            has_excluded_industry = any(
                candidato.has_experience_in_industry(industry)
                for industry in criteria.excluded_industries
            )
            if has_excluded_industry:
                return False
        
        return True
    
    def _filter_by_location(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por ubicación"""
        if criteria.preferred_locations:
            candidate_location = candidato.personal_info.location.lower()
            return any(
                preferred.lower() in candidate_location 
                for preferred in criteria.preferred_locations
            )
        return True
    
    def _filter_by_education(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por educación"""
        if criteria.required_degree_levels:
            candidate_degrees = [edu.degree_level for edu in candidato.education]
            if not any(degree in candidate_degrees for degree in criteria.required_degree_levels):
                return False
        
        if criteria.required_fields:
            candidate_fields = [edu.field.lower() for edu in candidato.education]
            required_fields_lower = [field.lower() for field in criteria.required_fields]
            if not any(field in candidate_fields for field in required_fields_lower):
                return False
        
        return True
    
    def _filter_by_contact_info(self, candidato: Candidato, criteria: FilterCriteria) -> bool:
        """Filtro por información de contacto disponible"""
        if criteria.must_have_email and not candidato.personal_info.email:
            return False
        
        if criteria.must_have_phone and not candidato.personal_info.phone:
            return False
        
        if criteria.must_have_linkedin and not candidato.personal_info.linkedin:
            return False
        
        return True
    
    def export_filtered_results(self, candidates: List[Candidato], output_file: str = "candidatos_filtrados.json") -> bool:
        """
        Exporta candidatos filtrados a JSON
        """
        print(f"Exportando {len(candidates)} candidatos a {output_file}...")
        
        try:
            export_data = {
                'metadata': {
                    'total_candidatos_filtrados': len(candidates),
                    'criterios_filtro': self.last_filter_stats.get('criteria_applied', {}),
                    'estadisticas_filtro': self.last_filter_stats,
                    'timestamp_exportacion': datetime.now().isoformat(),
                    'fuente_dataset': self.dataset_path
                },
                'candidatos': [candidato.to_dict() for candidato in candidates]
            }
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            print(f"Exportación exitosa: {output_file}")
            print(f"{len(candidates)} candidatos exportados")
            
            return True
            
        except Exception as e:
            print(f"Error exportando: {e}")
            return False
    
    def _get_criteria_summary(self, criteria: FilterCriteria) -> Dict[str, Any]:
        """Genera resumen de criterios aplicados"""
        summary = {}
        
        if criteria.min_years_experience is not None:
            summary['años_experiencia_minimos'] = criteria.min_years_experience
        if criteria.max_years_experience is not None:
            summary['años_experiencia_maximos'] = criteria.max_years_experience
        if criteria.required_levels:
            summary['niveles_requeridos'] = criteria.required_levels
        if criteria.required_skills:
            summary['habilidades_requeridas'] = criteria.required_skills
        if criteria.required_programming_languages:
            summary['lenguajes_programacion_requeridos'] = criteria.required_programming_languages
        if criteria.required_industries:
            summary['industrias_requeridas'] = criteria.required_industries
        if criteria.preferred_locations:
            summary['ubicaciones_preferidas'] = criteria.preferred_locations
        
        return summary
    
    def _print_filter_summary(self, stats: Dict):
        """Imprime resumen de filtrado"""
        print(f"\nRESUMEN DE FILTRADO")
        print("=" * 40)
        print(f"Total candidatos procesados: {stats['total_candidates']}")
        print(f"Candidatos que pasaron filtros: {stats['filtered_candidates']}")
        
        if stats['total_candidates'] > 0:
            success_rate = (stats['filtered_candidates'] / stats['total_candidates']) * 100
            print(f"Tasa de éxito: {success_rate:.2f}%")
        
        if stats['filter_breakdown']:
            print(f"\nRechazos por filtro:")
            for filter_name, count in stats['filter_breakdown'].items():
                print(f"   {filter_name}: {count} candidatos")

# Funciones de conveniencia para casos de uso comunes
def filter_python_developers(min_years: float = 2, max_results: int = 100) -> List[Candidato]:
    """Filtro preconfigurado para desarrolladores Python"""
    criteria = FilterCriteria(
        min_years_experience=min_years,
        required_programming_languages=['Python'],
        required_skills=['Python'],
        skill_min_level='intermediate',
        must_have_email=True
    )
    
    filter_system = CandidateFilter()
    return filter_system.filter_candidates(criteria, max_results)

def filter_senior_engineers(min_years: float = 5, required_skills: List[str] = None) -> List[Candidato]:
    """Filtro preconfigurado para ingenieros senior"""
    if required_skills is None:
        required_skills = ['Python', 'Java', 'JavaScript']
    
    criteria = FilterCriteria(
        min_years_experience=min_years,
        required_levels=['senior', 'expert'],
        required_skills=required_skills,
        skill_min_level='advanced',
        required_degree_levels=['B.E', 'M.E', 'B.S', 'M.S'],
        must_have_email=True
    )
    
    filter_system = CandidateFilter()
    return filter_system.filter_candidates(criteria)

def filter_by_location_and_skills(location: str, skills: List[str], min_years: float = 1) -> List[Candidato]:
    """Filtro por ubicación y skills específicas"""
    criteria = FilterCriteria(
        min_years_experience=min_years,
        required_skills=skills,
        preferred_locations=[location],
        must_have_email=True
    )
    
    filter_system = CandidateFilter()
    return filter_system.filter_candidates(criteria)

# Función principal para testing
def main():
    """
    Función principal para testing del sistema de filtros
    """
    print("SISTEMA DE FILTROS DE CANDIDATOS V2")
    print("Proyecto: Talentina MVP - Master de IA")
    print("=" * 60)
    
    try:
        # Crear sistema de filtros
        filter_system = CandidateFilter()
        
        # Ejemplo 1: Desarrolladores Python con experiencia
        print("\nEJEMPLO 1: Desarrolladores Python (2+ años)")
        python_devs = filter_python_developers(min_years=2, max_results=10)
        
        print(f"Encontrados: {len(python_devs)} desarrolladores Python")
        for i, dev in enumerate(python_devs[:3], 1):
            print(f"  {i}. {dev.personal_info.name} - {dev.total_experience_years} años - {dev.programming_languages}")
        
        # Exportar resultados
        if python_devs:
            filter_system.export_filtered_results(python_devs, "desarrolladores_python.json")
        
        # Ejemplo 2: Ingenieros Senior
        print("\nEJEMPLO 2: Ingenieros Senior (5+ años)")
        senior_engineers = filter_senior_engineers(min_years=5)
        
        print(f"Encontrados: {len(senior_engineers)} ingenieros senior")
        for i, eng in enumerate(senior_engineers[:3], 1):
            print(f"  {i}. {eng.personal_info.name} - {eng.current_level} - {eng.total_experience_years} años")
        
        # Ejemplo 3: Filtro personalizado
        print("\nEJEMPLO 3: Filtro personalizado")
        custom_criteria = FilterCriteria(
            min_years_experience=3,
            required_skills=['Python', 'Machine Learning'],
            required_programming_languages=['Python'],
            skill_min_level='intermediate',
            must_have_email=True,
            required_degree_levels=['B.E', 'M.E', 'B.S', 'M.S']
        )
        
        ml_candidates = filter_system.filter_candidates(custom_criteria, max_results=15)
        print(f"Candidatos ML encontrados: {len(ml_candidates)}")
        
        if ml_candidates:
            filter_system.export_filtered_results(ml_candidates, "candidatos_ml.json")
        
        print(f"\nTesting completado exitosamente!")
        return True
        
    except Exception as e:
        print(f"Error en testing: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    main()