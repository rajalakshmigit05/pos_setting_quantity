
from odoo import models, fields,api

class PosConfig(models.Model):
    _inherit = 'pos.config'

    # Add the field here so it's attached to each POS instance
    discount_limit = fields.Float(string="Discount Limit")

    # @api.model
    # def _load_pos_data_fields(self, config_id):
    #     fields_list = super()._load_pos_data_fields(config_id)
    #     fields_list.append('discount_limit')
    #     return fields_list






