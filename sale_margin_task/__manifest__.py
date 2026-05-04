{

    'name': 'Sale Margin Task',
    'version': '1.0',
    'application': True,
    'depends': ['base','mail','hr','product','sale','contacts','purchase'],
    'data':[
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'views/res_config_settings.xml',
        'views/sale_order_views.xml',

    ]
}
