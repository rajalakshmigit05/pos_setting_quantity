{

    'name': 'Partial Delivery Control with Approval',
    'application': True,
    'depends': ['base','mail','hr','product','sale','purchase','stock'],
    'data':[
            'security/ir.model.access.csv',
            'wizard/stock_partial_check_views.xml',
            # 'views/material_request_menus.xml',
            # # 'views/material_request_views.xml',
        ]
}
