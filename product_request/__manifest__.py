{

    'name': 'Product Request',
    'application': True,
    'depends': ['base', 'mail', 'hr', 'product', 'sale', 'purchase', 'stock'],
    'data': [
        'security/security_groups.xml',
        # 'wizard/wizard_warning_views.xml',
        # 'wizard/stock_partial_check_views.xml',
        # 'views/product_product.xml',
        # 'views/stock_picking_views.xml',
    ]
}
