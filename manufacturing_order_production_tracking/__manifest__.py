{

    'name': 'Manufacturing Order & Production Tracking',
    'application': True,
    'depends': ['base','mail','hr','mrp','product','sale','purchase','stock'],
    'data':[
            'security/security_groups.xml',
            'security/ir.model.access.csv',
            'data/ir_sequence_data.xml',
            'views/manufacturing_order_production_tracking_menus.xml',
            'views/mrp_production_ext_views.xml',
            'views/product_product_views.xml',
        ]
}
