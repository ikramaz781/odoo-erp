{
    'name': 'Company HR Management',
    'version': '1.0.0',
    'summary': 'Human Resources Management Module',
    'description': 'HR management module for Company ERP.',
    'category': 'Human Resources',
    'author': 'Ikram',
    'license': 'LGPL-3',
    'depends': ['hr', 'hr_holidays'],
    'data': [
        'views/hr_employee_views.xml',
    ],
    'installable': True,
    'application': True,
}