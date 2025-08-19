# Parser para convertir master_resumes.jsonl en objetos Candidato
# Proyecto: Talentina MVP - Master de IA

import json
import os
from typing import List, Iterator, Optional
from candidate import Candidato

class JSONLParser:
    """
    Parser optimizado para manejar archivos JSONL grandes
    Convierte datos JSON en objetos Candidato estructurados
    """
    
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.total_lines = None
        self._validate_file()
    
    def _validate_file(self):
        """Valida que el archivo existe y es accesible"""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"No se encuentra el archivo: {self.file_path}")
        
        if not self.file_path.endswith('.jsonl'):
            print(f"Advertencia: El archivo no tiene extensión .jsonl")
    
    def count_candidates(self) -> int:
        """Cuenta el número total de candidatos en el archivo"""
        if self.total_lines is not None:
            return self.total_lines
        
        print("Contando candidatos en el dataset...")
        with open(self.file_path, 'r', encoding='utf-8') as file:
            self.total_lines = sum(1 for line in file if line.strip())
        
        print(f"Total de candidatos: {self.total_lines}")
        return self.total_lines
    
    def parse_candidates_generator(self, max_candidates: Optional[int] = None) -> Iterator[Candidato]:
        """
        Generador que parsea candidatos de forma eficiente
        Útil para datasets grandes para evitar cargar todo en memoria
        """
        print(f"Parseando candidatos desde {self.file_path}...")
        
        processed = 0
        errors = 0
        
        with open(self.file_path, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                line = line.strip()
                if not line:
                    continue
                
                try:
                    # Parsear JSON
                    json_data = json.loads(line)
                    
                    # Crear objeto Candidato
                    candidato = Candidato(json_data)
                    
                    yield candidato
                    processed += 1
                    
                    # Mostrar progreso cada 1000 candidatos
                    if processed % 1000 == 0:
                        print(f"Procesados: {processed} candidatos...")
                    
                    # Limitar si se especifica
                    if max_candidates and processed >= max_candidates:
                        break
                
                except json.JSONDecodeError as e:
                    errors += 1
                    print(f"Error JSON en línea {line_num}: {e}")
                    continue
                
                except Exception as e:
                    errors += 1
                    print(f"Error procesando línea {line_num}: {e}")
                    continue
        
        print(f"Parsing completado: {processed} candidatos procesados, {errors} errores")
    
    def parse_all_candidates(self, max_candidates: Optional[int] = None) -> List[Candidato]:
        """
        Parsea todos los candidatos y retorna una lista
        ADVERTENCIA: Usar con precaución en datasets grandes
        """
        candidatos = []
        
        for candidato in self.parse_candidates_generator(max_candidates):
            candidatos.append(candidato)
        
        return candidatos
    
    def parse_sample(self, sample_size: int = 100) -> List[Candidato]:
        """
        Parsea una muestra pequeña para testing
        """
        print(f"Parseando muestra de {sample_size} candidatos...")
        return self.parse_all_candidates(max_candidates=sample_size)
    
    def get_file_stats(self) -> dict:
        """
        Obtiene estadísticas del archivo
        """
        file_size = os.path.getsize(self.file_path) / (1024 * 1024)  # MB
        total_candidates = self.count_candidates()
        
        return {
            'file_path': self.file_path,
            'file_size_mb': round(file_size, 2),
            'total_candidates': total_candidates,
            'avg_size_per_candidate_kb': round((file_size * 1024) / total_candidates, 2) if total_candidates > 0 else 0
        }
    
    def validate_data_quality(self, sample_size: int = 10) -> dict:
        """
        Valida la calidad de los datos parseando una muestra
        """
        print(f"Validando calidad de datos (muestra de {sample_size})...")
        
        candidatos = self.parse_sample(sample_size)
        
        # Estadísticas de calidad
        with_name = sum(1 for c in candidatos if c.personal_info.name)
        with_email = sum(1 for c in candidatos if c.personal_info.email)
        with_experience = sum(1 for c in candidatos if c.experiences)
        with_skills = sum(1 for c in candidatos if c.technical_skills)
        with_education = sum(1 for c in candidatos if c.education)
        
        quality_stats = {
            'total_sample': len(candidatos),
            'with_name': with_name,
            'with_email': with_email,
            'with_experience': with_experience,
            'with_skills': with_skills,
            'with_education': with_education,
            'completeness_score': round((with_name + with_experience + with_skills) / (len(candidatos) * 3) * 100, 1)
        }
        
        print(f"Calidad de datos:")
        print(f"   Candidatos con nombre: {with_name}/{len(candidatos)}")
        print(f"   Candidatos con experiencia: {with_experience}/{len(candidatos)}")
        print(f"   Candidatos con skills: {with_skills}/{len(candidatos)}")
        print(f"   Score de completitud: {quality_stats['completeness_score']}%")
        
        return quality_stats

# Función de conveniencia
def load_candidates(file_path: str = "master_resumes.jsonl", max_candidates: Optional[int] = None) -> List[Candidato]:
    """
    Función de conveniencia para cargar candidatos rápidamente
    """
    parser = JSONLParser(file_path)
    return parser.parse_all_candidates(max_candidates)

# Función para testing
def quick_test():
    """
    Test rápido del parser
    """
    print("TEST RÁPIDO DEL PARSER")
    print("=" * 40)
    
    try:
        parser = JSONLParser("../master_resumes.jsonl")
        
        # Estadísticas del archivo
        stats = parser.get_file_stats()
        print(f"Estadísticas del archivo:")
        for key, value in stats.items():
            print(f"   {key}: {value}")
        
        # Validar calidad
        quality = parser.validate_data_quality(5)
        
        # Parsear muestra
        candidatos = parser.parse_sample(3)
        
        print(f"\nMUESTRA DE CANDIDATOS:")
        for i, candidato in enumerate(candidatos, 1):
            print(f"\n{i}. {candidato}")
            print(f"   Email: {candidato.personal_info.email}")
            print(f"   Experiencia: {candidato.total_experience_years} años")
            print(f"   Skills: {candidato.technical_skills[:3]}")
            print(f"   Nivel: {candidato.current_level}")
        
        return True
        
    except Exception as e:
        print(f"Error en test: {e}")
        return False

if __name__ == "__main__":
    quick_test()