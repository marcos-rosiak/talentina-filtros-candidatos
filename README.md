# Talentina MVP - Sistema de Filtros de Candidatos

Sistema de filtros de candidatos potenciado por IA para el MVP de la startup **Talentina**. Procesa un dataset real de **4,817 candidatos** y permite aplicar filtros inteligentes para encontrar las mejores coincidencias según criterios específicos.

---

## Información del Proyecto

- **Equipo**: Pasantía profesional - Desarrolladores en formación
- **Módulo**: Sistema de filtros de candidatos (IA/Backend integration)
- **Dataset**: 4,817 perfiles reales de candidatos (15.57 MB)
- **Tecnología**: Python 3.8+ (sin dependencias externas)
- **Salida**: JSON estructurado para integración con backend Java/Spring Boot

---

## 📊 Información del Dataset

Este proyecto utiliza el dataset **"Master Resumes"** que contiene una colección de datos reales y sintéticos de currículums en formato JSON.

### Fuente y Créditos del Dataset

- **Curado por**: datasetmaster
- **Licencia**: MIT
- **Idioma**: Inglés
- **Tipo**: Combinación de currículums reales y sintéticos normalizados
- **Propósito**: Entrenamiento de modelos NLP para matching candidato-trabajo
- **Repositorio**: [HuggingFace Datasets](https://huggingface.co/datasets/datasetmaster/resumes)

### Estructura del Dataset

Cada currículum está almacenado en formato JSON anidado con las siguientes secciones:

- **Información Personal**: Nombre, contacto, ubicación, resumen y perfiles sociales
- **Experiencia**: Lista de experiencias laborales con detalles técnicos
- **Educación**: Historial educativo con grados e instituciones
- **Habilidades**: Skills técnicas categorizadas (programación, frameworks, cloud, etc.)
- **Proyectos**: Portfolio de proyectos con tecnologías y roles

### Consideraciones de Privacidad

- Los currículums reales han sido **anonimizados** para remover información personal identificable
- Los currículums sintéticos fueron generados usando la librería Faker
- Todos los datos han sido normalizados a un esquema común

### Cita del Dataset

Si este proyecto es usado con fines académicos, citar como:

```bibtex
@misc{master_resumes_dataset2023,
  author={datasetmaster},
  year={2023},
  title={Master Resumes Dataset},
  howpublished={\url{https://huggingface.co/datasets/datasetmaster/resumes}}
}
```

---

## Inicio Rápido

### 1. Configurar el Entorno

```bash
# 1. Clonar/descargar el proyecto
git clone [URL_REPO]
cd talentina-filtros-ia

# 2. Crear entorno virtual Python
python -m venv venv

# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instalar dependencias (mínimas)
pip install -r requirements.txt

# 5. Verificar instalación
python --version  # Debe ser Python 3.8+
```

### 2. Probar el Sistema

```bash
# Ejecutar script de prueba principal
python probar_filtro.py
```

### 3. Verificar Salida JSON

Después de ejecutar `probar_filtro.py`, verifica que se hayan creado los archivos:

- `desarrolladores_python.json`
- `ingenieros_senior.json`
- `candidatos_backend_java.json`

---

## Cómo Usar el Script probar_filtro.py

### Ejecución Básica

```bash
python probar_filtro.py
```

### Modificar Filtros

Edita el archivo `probar_filtro.py` para probar diferentes combinaciones:

```python
# Ejemplo: Buscar desarrolladores Java
criterios = FilterCriteria(
    min_years_experience=3,                    # Mínimo 3 años
    required_programming_languages=['Java'],   # Sabe Java
    required_skills=['Spring Boot'],           # Conoce Spring Boot
    must_have_email=True                       # Tiene email
)
```

### Opciones de Filtrado Disponibles

| Criterio                         | Tipo      | Descripción                     | Ejemplo                            |
| -------------------------------- | --------- | ------------------------------- | ---------------------------------- |
| `min_years_experience`           | float     | Años mínimos de experiencia     | `2.5`                              |
| `max_years_experience`           | float     | Años máximos de experiencia     | `10.0`                             |
| `required_levels`                | List[str] | Niveles requeridos              | `['senior', 'expert']`             |
| `required_skills`                | List[str] | Habilidades técnicas requeridas | `['Python', 'Machine Learning']`   |
| `skill_min_level`                | str       | Nivel mínimo de habilidad       | `'intermediate'`                   |
| `required_programming_languages` | List[str] | Lenguajes de programación       | `['Java', 'Python', 'JavaScript']` |
| `required_industries`            | List[str] | Industrias requeridas           | `['Software', 'Technology']`       |
| `preferred_locations`            | List[str] | Ubicaciones preferidas          | `['Mumbai', 'Bangalore', 'Delhi']` |
| `required_degree_levels`         | List[str] | Niveles de educación            | `['B.E', 'M.E', 'B.Tech']`         |
| `must_have_email`                | bool      | Requiere email                  | `True`                             |
| `must_have_phone`                | bool      | Requiere teléfono               | `True`                             |
| `must_have_linkedin`             | bool      | Requiere LinkedIn               | `True`                             |

### Niveles Disponibles

- `'entry'` - Nivel principiante
- `'mid'` - Nivel intermedio  
- `'senior'` - Nivel senior
- `'expert'` - Nivel experto

### Habilidades Más Comunes en el Dataset

```python
# Tecnologías populares:
['Python', 'Java', 'JavaScript', 'Machine Learning', 'SQL', 'React', 
 'Node.js', 'AWS', 'Docker', 'Spring Boot', 'Angular', 'MongoDB']

# Ubicaciones comunes:
['Mumbai', 'Bangalore', 'Delhi', 'Hyderabad', 'Chennai', 'Pune']
```

---

## Formato de Salida JSON

El sistema exporta resultados en formato JSON estructurado:

```json
{
  "metadata": {
    "total_candidatos_filtrados": 25,
    "criterios_filtro": {
      "años_experiencia_min": 3,
      "lenguajes_requeridos": ["Python", "Java"],
      "habilidades_requeridas": ["Machine Learning"]
    },
    "timestamp_exportacion": "2024-08-19T10:30:00",
    "fuente_dataset": "master_resumes.jsonl"
  },
  "candidatos": [
    {
      "nombre": "Rajesh Kumar",
      "email": "rajesh.kumar@email.com",
      "telefono": "+91-9876543210",
      "ubicacion": "Mumbai, Maharashtra, India",
      "linkedin": "linkedin.com/in/rajeshkumar",
      "años_experiencia": 5.2,
      "nivel_actual": "senior",
      "skills_tecnicas": ["Python", "Machine Learning", "TensorFlow"],
      "lenguajes_programacion": ["Python", "Java", "SQL"],
      "educacion": {
        "grado": "B.E",
        "campo": "Computer Science"
      },
      "experiencia_reciente": {
        "empresa": "Tech Solutions Pvt Ltd",
        "cargo": "Senior ML Engineer", 
        "tecnologias": ["Python", "AWS", "Docker", "Machine Learning"]
      },
      "industrias_experiencia": ["Software", "Technology", "AI/ML"]
    }
  ]
}
```

---

## Estructura del Proyecto

```
talentina-filtros-ia/
├── src/                           # Código principal
│   ├── candidate.py               # Modelo de datos del candidato
│   ├── parser.py                  # Parser JSONL optimizado
│   └── filter_system.py           # Motor principal de filtros
├── master_resumes.jsonl           # Dataset (4,817 candidatos)
├── probar_filtro.py              # Script principal para pruebas
├── requirements.txt               # Dependencias Python
└── README.md                      # Esta documentación
```

### Descripción de Módulos

#### src/candidate.py

- **Propósito**: Modelo de datos para representar candidatos
- **Función principal**: Convierte JSON complejo del dataset a objeto Python estructurado
- **Características**: Calcula años de experiencia, extrae skills técnicas, determina nivel actual

#### src/parser.py

- **Propósito**: Parser optimizado para datasets grandes en formato JSONL
- **Función principal**: Lee y procesa el archivo master_resumes.jsonl eficientemente
- **Características**: Streaming para no saturar memoria, validación de datos

#### src/filter_system.py

- **Propósito**: Motor principal de filtros con múltiples criterios
- **Función principal**: Aplica filtros complejos y exporta resultados en JSON
- **Características**: Filtros predefinidos, criterios personalizables, exportación para backend

#### master_resumes.jsonl
- **Propósito**: Base de datos del sistema con 4,817 candidatos reales
- **Función principal**: Almacena todos los perfiles de candidatos en formato JSONL
- **Características**: Datos anonimizados, esquema normalizado, 15.57 MB

#### probar_filtro.py

- **Propósito**: Script principal para que el equipo pruebe el sistema
- **Función principal**: Ejecuta 3 casos de prueba y genera archivos JSON de ejemplo
- **Características**: Ejemplos listos para integración Java/Spring Boot

### Esquema de Relaciones

```
parser.py
    ↓ (lee dataset)
candidate.py
    ↓ (crea objetos)
filter_system.py
    ↓ (aplica filtros)
probar_filtro.py
    ↓ (casos de prueba)
JSON de salida → Backend Java
```

---

## Troubleshooting

### Problema: "ModuleNotFoundError"

```bash
# Solución: Verificar que estás en el directorio correcto
cd talentina-filtros-ia
python probar_filtro.py
```

### Problema: "No candidates found"

```bash
# Solución: Usar criterios menos restrictivos
# Ejemplo: Cambiar required_skills=['Python'] en lugar de ['Python', 'React', 'Machine Learning']
```

### Problema: Python no encontrado

```bash
# Verificar instalación Python
python --version
# o
python3 --version

# Verificar entorno virtual activo
which python  # Linux/Mac
where python  # Windows
```

---