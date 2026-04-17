{

    'name': 'Customer purchase and sale',
    'version': '1.0',
    'application': True,
    'depends': ['base','mail','hr','product','sale','contacts','purchase'],
    'data':[
            # 'security/ir.model.access.csv',
            'views/res_partner_views.xml',
            'views/sale_order_views.xml',
            # 'views/sale_order_views.xml',
            # 'views/purchase_order_views.xml',
        ]
}
