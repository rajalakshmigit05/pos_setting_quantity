{

    'name': 'Combined Invoice Payment',
    'application': True,
    'depends': ['base','mail','hr','account','product','sale','contacts','purchase'],
    'data':[
            'security/ir.model.access.csv',
            'views/account_payment_views.xml',
        ]
}
