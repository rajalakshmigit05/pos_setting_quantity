{

    'name': 'Pos Setting Quantity',
    'depends': ['stock_account','web','product','point_of_sale','stock'],
    'data':[
            'views/res_config_settings_view.xml',
            'views/product_product.xml',
            'views/product_template.xml',

    ],
'assets': {
'point_of_sale._assets_pos': [

            'pos_setting_quantity/static/src/js/pos_discount.js',
            'pos_setting_quantity/static/src/js/pos_product_card.js',
            'pos_setting_quantity/static/src/xml/pos_product_card.xml',




],
}
}
