# -*- coding: utf-8 -*-
{
    'name': "excursiones_participantes",

    'summary': "Gestión de alumnos y autorizaciones para excursiones escolares",

    'description': """
    Módulo de gestión de participantes y autorizaciones de excursiones escolares.
    Permite registrar los alumnos que asisten a una excursión y controlar sus autorizaciones.
    Este módulo depende de excursiones, donde se gestionan las excursiones, destinos y profesores responsables.
    """,

    'author': "Daniel",
    'website': "https://educamosclm.castillalamancha.es/",

    'category': 'Gestión Escolar',
    'version': '1.0',

    'depends': ['base', 'excursiones'],


    'data': [
        'security/ir.model.access.csv',
        'reports/excursiones_participantes_report.xml',
        'views/views.xml',
    ],

    'application': True,
    'installable': True,
    'auto_install': False,

    'demo': [],
}
