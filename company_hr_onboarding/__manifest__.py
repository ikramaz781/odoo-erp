{
    'name': 'Company HR Onboarding',
    'version': '1.0.0',
    'summary': 'Onboarding checklists for new employees',
    'category': 'Human Resources',
    'author': 'Ikram',
    'license': 'LGPL-3',
    'depends': ['company_hr', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/hr_onboarding_views.xml',
    ],
    'installable': True,
    'application': False,
}