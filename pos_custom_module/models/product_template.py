from odoo import models, fields, api

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    owner_id = fields.Many2one('res.partner', string='Owner')
    # config_id=fields.Many2one('pos.config', string='POS Config')
    # discount_limit = fields.Float(related='config_id.discount_limit', string="Discount Limit")

    @api.model
    def _load_pos_data_fields(self, config_id):
        fields_list = super()._load_pos_data_fields(config_id)
        fields_list.append('owner_id')
        # discount_limit = 10000
        # fields_list.append('config_id')
        return fields_list

