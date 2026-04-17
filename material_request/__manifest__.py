{

    'name': 'Material Request ',
    'application': True,
    'depends': ['base','mail','hr','product','sale','purchase','stock'],
    'data':[
            'security/security_groups.xml',
            'security/ir.model.access.csv',
            'data/ir_sequence_data.xml',
            'views/material_request_menus.xml',
            # 'views/material_request_views.xml',
        ]
}
