{

    'name': 'Product Request',
    'application': True,
    'depends': ['base', 'mail', 'hr', 'product', 'sale', 'project','analytic'],
    'data': [
        # 'security/security_groups.xml',
        # 'wizard/wizard_warning_views.xml',
        # 'wizard/stock_partial_check_views.xml',
        'views/res_users_views.xml',
        'views/project_task_views.xml',
    ]
}
