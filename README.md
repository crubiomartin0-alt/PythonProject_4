# Propuesta de Proyecto: Análisis Estadístico de Datos Deportivos
**Autora:** Cristina Rubio Martin  
**Institución:** Universitat Oberta de Catalunya (UOC)  
**Fecha:** Junio 2026  

---

## 📁 Estructura y Organización de Carpetas

El proyecto sigue una estructura modular y limpia para facilitar el mantenimiento del código, el testeo y la documentación:

```text
PythonProject_4/
├── doc/                        # Documentación técnica en HTML generada con Pydoc
├── img/                        # Recursos visuales o imágenes del proyecto
├── screenshots/                # Capturas de pantalla obligatorias de la PAC
│   ├── comprobacion_linting.png
│   ├── documentacion.png
│   └── ejercicio_tests.png
├── src/                        # Código fuente del proyecto
│   ├── main.py                 # Script principal y punto de entrada por consola
│   ├── config.py               # Configuración global del proyecto
│   └── exercises/              # Módulos con la lógica de cada ejercicio
│       ├── __init__.py
│       ├── ex1.py
│       ├── ex2.py
│       ├── ex3.py
│       ├── ex4.py
│       ├── ex5.py
│       ├── ex6.py
│       └── ex7.py
├── tests/                      # Pruebas unitarias del sistema
│   ├── __init__.py
│   └── test_ex6.py             # Test de la función fun_total_goals
├── .gitignore                  # Archivos ignorados por Git (como .venv/)
├── .pylintrc                   # Configuración del analizador estático Pylint
├── LICENSE                     # Licencia de distribución del código (MIT)
├── README.md                   # Documentación general del proyecto (este archivo)
└── requirements.txt            # Dependencias de producción del proyecto