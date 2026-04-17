{

    'name': 'Automated Purchase Order',
    'application': True,
    'depends': ['base','mail','hr','product','sale','contacts'],
    'data':[
            'security/ir.model.access.csv',
            'views/product_product_views.xml',
            'wizard/wizard_purchase_views.xml',
        ]
}
