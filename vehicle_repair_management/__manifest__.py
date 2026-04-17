{

    'name': 'Vehicle',
    'application': True,
    'depends': ['base','fleet','mail','hr','calendar','hr_hourly_cost','product','account','sale','purchase','stock','hr_attendance','website_sale','point_of_sale','pos_hr'],
    'data':[
            'security/security_groups.xml',
            'security/ir.model.access.csv',
            'data/ir_sequence_data.xml',
            'data/vehicle_type_data.xml',
            'data/vehicle_labor_cost_data.xml',
            'data/ir_cron_data.xml',
            'views/account_move.xml',
            'data/mail_data.xml',
            'views/res_partner_views.xml',
            'views/vehicle_repair_views.xml',
            'views/vehicle_repair_management_menus.xml',
            'views/stock_picking_views.xml',
            'views/sale_order_views.xml',
            'views/purchase_order_views.xml',
            'wizard/sale_wizard_views.xml',
            'wizard/wizard_warning_views.xml',
            'report/vehicle_repair_report.xml',
            'report/vehicle_report.xml',
            'views/res_users_views.xml',
            'views/res_config_settings.xml',
            'views/templates.xml',
            'views/snippet_templates.xml',
            'views/s_vehicle_snippet.xml',
            'views/product_product.xml'
        ],
    'assets': {
            'web.assets_backend': [
                'vehicle_repair_management/static/src/js/action_manager.js',
            ],
            'web.assets_frontend': [
           '/vehicle_repair_management/static/src/xml/carousel_template.xml',
           '/vehicle_repair_management/static/src/js/product_category.js',
            ],

    }
}
