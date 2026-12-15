{
    'name': 'Company HR Leave',
    'version': '1.0.0',
    'summary': 'Reason and manager note on leave requests',
    'category': 'Human Resources',
    'author': 'Ikram',
    'license': 'LGPL-3',
    'depends': ['company_hr', 'hr_holidays'],
    'data': [
        'views/hr_leave_views.xml',
    ],
    'installable': True,
    'application': False,
}