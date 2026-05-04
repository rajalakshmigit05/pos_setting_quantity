{

    'name': 'CRM Quick Task',
    'application': True,
    'depends': ['base','mail','hr','product','sale','contacts','crm'],
    'data':[
            'views/crm_lead_views.xml',
            # 'views/sale_order_views.xml',
        ]
}

