{

    'name': 'Field Service Management',
    'application': True,
    'depends': ['base','mail','hr','mrp','product','sale','purchase','fleet'],
    'data':[
                'security/ir.model.access.csv',
                'data/ir_sequence_data.xml',
                'views/fleet_service_menus.xml',
                'views/fleet_service_order_views.xml',
                'views/fleet_vehicle_views.xml',
                'views/hr_employee_views.xml'
        ]
}
