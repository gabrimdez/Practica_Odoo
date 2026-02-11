{
    'name': 'Gestión de Proyectos Académicos',
    'version': '1.0.0',
    'category': 'Education',
    'summary': 'Gestión académica de proyectos, estudiantes y tareas',
    'description': """
Gestión de Proyectos Académicos
===============================

Permite a profesores crear proyectos académicos, asignar tareas a estudiantes,
realizar seguimiento del progreso y analizar el rendimiento.

Incluye:
- Gestión de proyectos académicos
- Asignación de estudiantes y profesores
- Seguimiento del progreso
- Vistas Kanban, Gráficas y Pivot
- Datos demo para pruebas y presentación
""",
    'author': 'Academic Team',
    'website': 'https://example.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'mail',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/project_views.xml',
        'views/student_views.xml',
        'views/professor_views.xml',
        'views/task_views.xml',
        'views/menu.xml',
    ],
    'demo': [
        'demo/demo_data.xml',
    ],
    'installable': True,
    'application': True,
}
