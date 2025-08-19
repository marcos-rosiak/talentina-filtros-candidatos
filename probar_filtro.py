# probar_filtro.py
# Script principal para que el equipo de backend pruebe el sistema de filtros
# Proyecto: Talentina MVP - Sistema de Filtros de Candidatos
# Uso: python probar_filtro.py

import sys
import os
from datetime import datetime

# Agregar directorio src al path
sys.path.append('src')

try:
    from filter_system import CandidateFilter, FilterCriteria, filter_python_developers, filter_senior_engineers
    print("* Módulos del sistema de filtros cargados correctamente")
except ImportError as e:
    print(f"ERROR: No se pudo importar el sistema de filtros: {e}")
    print("Asegúrate de estar en el directorio correcto y tener el entorno virtual activado")
    sys.exit(1)

def mostrar_info_proyecto():
    """Mostrar información del proyecto"""
    print("=" * 70)
    print("TALENTINA MVP - SISTEMA DE FILTROS DE CANDIDATOS")
    print("=" * 70)
    print("Equipo: Pasantía profesional - Desarrolladores en formación")
    print("Módulo: Sistema de filtros IA para integración con backend Java")
    print("Dataset: 4,817 candidatos reales")
    print("Fecha:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print()

def prueba_1_desarrolladores_python():
    """Prueba 1: Filtro predefinido - Desarrolladores Python"""
    print("PRUEBA 1: Desarrolladores Python con Experiencia")
    print("-" * 50)
    
    # Usar función predefinida
    candidatos = filter_python_developers(min_years=2, max_results=20)
    
    print(f"Encontrados: {len(candidatos)} desarrolladores Python")
    print(f"Criterios: Python + 2+ años experiencia + email válido")
    
    if candidatos:
        # Exportar resultados
        filter_system = CandidateFilter()
        archivo_salida = "desarrolladores_python.json"
        filter_system.export_filtered_results(candidatos, archivo_salida)
        print(f"Archivo generado: {archivo_salida}")
        
        # Mostrar muestra de candidatos
        print(f"\nMuestra de candidatos encontrados:")
        for i, candidato in enumerate(candidatos[:3], 1):
            print(f"   {i}. {candidato.personal_info.name}")
            print(f"      Email: {candidato.personal_info.email}")
            print(f"      Experiencia: {candidato.total_experience_years:.1f} años")
            print(f"      Nivel: {candidato.current_level}")
            print(f"      Habilidades: {', '.join(candidato.technical_skills[:4])}...")
            print()
    else:
        print("No se encontraron candidatos con estos criterios")
    
    return len(candidatos)

def prueba_2_ingenieros_senior():
    """Prueba 2: Filtro personalizado - Ingenieros Senior"""
    print("PRUEBA 2: Ingenieros Senior con Múltiples Criterios")
    print("-" * 55)
    
    # Crear criterios personalizados
    criterios = FilterCriteria(
        min_years_experience=4,                           # Mínimo 4 años
        required_programming_languages=['Java', 'Python'], # Java Y Python
        required_skills=['Machine Learning'],             # Conoce ML
        skill_min_level='intermediate',                   # Nivel intermedio+
        preferred_locations=['Mumbai', 'Bangalore'],      # Ciudades específicas
        must_have_email=True                              # Email obligatorio
    )
    
    print("Criterios aplicados:")
    print(f"   * Experiencia: 4+ años")
    print(f"   * Lenguajes: Java + Python")
    print(f"   * Habilidades: Machine Learning (intermedio+)")
    print(f"   * Ubicaciones: Mumbai, Bangalore")
    print(f"   * Email: Obligatorio")
    print()
    
    # Aplicar filtro
    filter_system = CandidateFilter()
    candidatos = filter_system.filter_candidates(criterios, max_results=30)
    
    print(f"Encontrados: {len(candidatos)} ingenieros senior")
    
    if candidatos:
        # Exportar resultados
        archivo_salida = "ingenieros_senior.json"
        filter_system.export_filtered_results(candidatos, archivo_salida)
        print(f"Archivo generado: {archivo_salida}")
        
        # Análisis de ubicaciones
        ubicaciones = {}
        for candidato in candidatos:
            if candidato.personal_info.location:
                ciudad = candidato.personal_info.location.split(',')[0].strip()
                ubicaciones[ciudad] = ubicaciones.get(ciudad, 0) + 1
        
        print(f"\nDistribución por ciudades:")
        for ciudad, cantidad in sorted(ubicaciones.items()):
            print(f"   * {ciudad}: {cantidad} candidatos")
        
    else:
        print("No se encontraron candidatos con estos criterios")
        print("Tip: Prueba con criterios menos restrictivos")
    
    return len(candidatos)

def prueba_3_filtro_especifico():
    """Prueba 3: Filtro específico para backend Java"""
    print("PRUEBA 3: Candidatos Específicos para Backend Java")
    print("-" * 52)
    
    # Criterios específicos para backend
    criterios = FilterCriteria(
        min_years_experience=2,                    # Al menos 2 años
        max_years_experience=8,                    # Máximo 8 años
        required_programming_languages=['Java'],   # Java obligatorio
        required_skills=['Spring Boot', 'SQL'],   # Spring Boot y SQL
        must_have_email=True,                      # Email obligatorio
        must_have_linkedin=True                    # LinkedIn obligatorio
    )
    
    print("Criterios para Backend Java:")
    print(f"   * Experiencia: 2-8 años")
    print(f"   * Lenguajes: Java")
    print(f"   * Habilidades: Spring Boot + SQL")
    print(f"   * Contacto: Email + LinkedIn")
    print()
    
    filter_system = CandidateFilter()
    candidatos = filter_system.filter_candidates(criterios, max_results=25)
    
    print(f"Encontrados: {len(candidatos)} candidatos para backend Java")
    
    if candidatos:
        archivo_salida = "candidatos_backend_java.json"
        filter_system.export_filtered_results(candidatos, archivo_salida)
        print(f"Archivo generado: {archivo_salida}")
        
        # Estadísticas de experiencia
        experiencias = [c.total_experience_years for c in candidatos]
        experiencia_promedio = sum(experiencias) / len(experiencias)
        
        print(f"\nEstadísticas de experiencia:")
        print(f"   * Promedio: {experiencia_promedio:.1f} años")
        print(f"   * Mínima: {min(experiencias):.1f} años")
        print(f"   * Máxima: {max(experiencias):.1f} años")
        
        # Mostrar candidato destacado
        if candidatos:
            mejor_candidato = max(candidatos, key=lambda c: c.total_experience_years)
            print(f"\nCandidato destacado:")
            print(f"   * Nombre: {mejor_candidato.personal_info.name}")
            print(f"   * Email: {mejor_candidato.personal_info.email}")
            print(f"   * Experiencia: {mejor_candidato.total_experience_years:.1f} años")
            print(f"   * LinkedIn: {mejor_candidato.personal_info.linkedin}")
            
    else:
        print("No se encontraron candidatos con estos criterios")
    
    return len(candidatos)

def mostrar_instrucciones_modificacion():
    """Mostrar instrucciones para modificar el script"""
    print("\n" + "=" * 70)
    print("COMO MODIFICAR ESTE SCRIPT PARA OTRAS PRUEBAS")
    print("=" * 70)
    print()
    print("1. CAMBIAR CRITERIOS DE FILTRADO:")
    print("   Edita las funciones prueba_1, prueba_2, prueba_3 en este archivo")
    print()
    print("2. EJEMPLO DE MODIFICACIÓN:")
    print("   # Buscar desarrolladores React con experiencia específica")
    print("   criterios = FilterCriteria(")
    print("       min_years_experience=1,")
    print("       required_programming_languages=['JavaScript'],")
    print("       required_skills=['React', 'Node.js'],")
    print("       must_have_email=True")
    print("   )")
    print()
    print("3. FILTROS DISPONIBLES:")
    print("   * min_years_experience / max_years_experience")
    print("   * required_programming_languages: ['Python', 'Java', 'JavaScript']")
    print("   * required_skills: ['Machine Learning', 'Spring Boot', 'React']")
    print("   * preferred_locations: ['Mumbai', 'Bangalore', 'Delhi']")
    print("   * must_have_email / must_have_phone / must_have_linkedin")
    print()
    print("4. EJECUTAR NUEVA PRUEBA:")
    print("   python probar_filtro.py")
    print()

def verificar_archivos_generados():
    """Verificar que los archivos JSON se generaron correctamente"""
    print("VERIFICACIÓN DE ARCHIVOS GENERADOS")
    print("-" * 40)
    
    archivos_esperados = [
        "desarrolladores_python.json",
        "ingenieros_senior.json", 
        "candidatos_backend_java.json"
    ]
    
    for archivo in archivos_esperados:
        if os.path.exists(archivo):
            tamaño = os.path.getsize(archivo)
            print(f"✓ {archivo} - {tamaño:,} bytes")
        else:
            print(f"✗ {archivo} - No encontrado")
    

def main():
    """Función principal para ejecutar todas las pruebas"""
    mostrar_info_proyecto()
    
    try:
        print("INICIANDO PRUEBAS DEL SISTEMA DE FILTROS")
        print("=" * 70)
        print()
        
        # Ejecutar pruebas
        total_1 = prueba_1_desarrolladores_python()
        print()
        
        total_2 = prueba_2_ingenieros_senior()
        print()
        
        total_3 = prueba_3_filtro_especifico()
        print()
        
        # Resumen final
        print("=" * 70)
        print("RESUMEN DE RESULTADOS")
        print("=" * 70)
        print(f"Desarrolladores Python: {total_1} candidatos")
        print(f"Ingenieros Senior: {total_2} candidatos")
        print(f"Backend Java: {total_3} candidatos")
        print(f"Total procesado: {total_1 + total_2 + total_3} candidatos")
        print()
        
        verificar_archivos_generados()
        mostrar_instrucciones_modificacion()
        
        print("PRUEBAS COMPLETADAS EXITOSAMENTE")
        print()
        print("PRÓXIMO PASO PARA BACKEND:")
        print("   Revisar archivos JSON generados")
        
    except Exception as e:
        print(f"ERROR durante las pruebas: {e}")
        print()
        print("SOLUCIONES POSIBLES:")
        print("   1. Verificar que estás en el directorio correcto")
        print("   2. Activar el entorno virtual: venv\\Scripts\\activate")
        print("   3. Verificar que existe el archivo master_resumes.jsonl")
        print("   4. Ejecutar: python test_system.py")
        print()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
