{

    'name': 'Customer and Vendor Tag',
    'version': '1.0',
    'application': True,
    'depends': ['base','mail','hr','product','sale','contacts','purchase'],
    'data':[
            'security/ir.model.access.csv',
            'views/res_config_settings.xml',
            'views/res_config_settings_purchase_views.xml',
            'views/sale_order_views.xml',
            'views/purchase_order_views.xml',
        ]
}
