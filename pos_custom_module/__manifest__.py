{

    'name': 'Pos Custom Module',
    'application': True,
    'depends': ['stock_account','web','point_of_sale'],
    'data':[
            'views/product_template.xml',
            'views/res_config_settings_view.xml',
        ],
'assets': {
'point_of_sale._assets_pos': [
            'pos_custom_module/static/src/js/pos_models.js',
            'pos_custom_module/static/src/xml/pos_receipt.xml',
            'pos_custom_module/static/src/js/pos_button.js',
            'pos_custom_module/static/src/xml/pos_button_views.xml',

            'pos_custom_module/static/src/js/pos_discount.js',
            'pos_custom_module/static/src/js/pos_payment.js',
# 'pos_custom_module/static/src/js/pos_remove_line.js',
#             'pos_custom_module/static/src/xml/pos_clear_line.xml',




],
}
}
