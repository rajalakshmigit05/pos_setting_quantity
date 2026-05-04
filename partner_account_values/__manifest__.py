{

    'name': 'Partner Account Receivable and Payable',
    'application': True,
    'depends': ['base', 'mail', 'hr', 'product', 'sale', 'purchase', 'account'],
    'data': [
        'views/res_partner_views.xml',
    ]
}
