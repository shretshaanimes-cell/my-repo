{
    'name': 'Employee Custom',
    'version': '1.0',
    'category': 'Human Resources',
    'summary': 'Extends HR Employee module with custom fields',
    'author': 'Your Company',
    'depends': ['base', 'hr'],
    'data': [
        'views/employee_custom_view.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
