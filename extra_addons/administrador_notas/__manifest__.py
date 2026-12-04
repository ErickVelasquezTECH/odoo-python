{
    'name': 'Administrador Curso',
    'version': '18.0.1.1',
    'depends': ['base'],
    'author': 'Erick Jesus Velasquez Mamani',
    'summary': 'Esté es mi primer Modulo de odoo',
    'category': 'Education',
    'license': 'LGPL-3',
    'description': """
            Es un módullo que quiere mostrar como odoo lo muestra en sus aplicaciones.
        """,
    'data': [
        'security/ir.model.access.csv',
        'views/grades_manager_menus.xml'
    ],
    'demo':[],
    'installable': True,
    'application': True,
    'auto_install': False,
}