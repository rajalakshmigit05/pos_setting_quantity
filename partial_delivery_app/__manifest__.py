{

    'name': 'Partial Delivery Control with Approval',
    'application': True,
    'depends': ['base','mail','hr','product','sale','purchase','stock'],
    'data':[
            'security/security_groups.xml',
            'security/ir.model.access.csv',
            'wizard/stock_partial_check_views.xml',
            'views/product_product.xml',
            'views/stock_picking_views.xml',
        ]
}
    