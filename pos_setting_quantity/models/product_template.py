from odoo import models, api,fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    pos_location_id = fields.Many2one(
        'stock.location',
        string="POS Location"
    )
    qty_pos_location = fields.Float(
        string="POS Location Qty"
    )

    @api.model
    def _load_pos_data_fields(self, config_id):
        fields_list = super()._load_pos_data_fields(config_id)
        fields_list.append('qty_pos_location')
        return fields_list

    # def write(self, vals):
    #     return {
    #         'type': 'ir.actions.client',
    #         'tag': 'reload',
    #     }


