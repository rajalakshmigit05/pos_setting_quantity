from odoo import models, fields, api


class ProductProduct(models.Model):
    _inherit = 'product.product'

    qty_pos_locations = fields.Float(
        string="POS Location Qty",
        compute="_compute_qty_pos_location"
    )

    pos_location_id = fields.Many2one(
        'stock.location',
        string="POS Location"
    )

    @api.depends('pos_location_id','qty_available')
    def _compute_qty_pos_location(self):
        for product in self:
            location = product.pos_location_id

            if not location:
                product.qty_pos_locations = 0
                continue

            quants = self.env['stock.quant'].search([
                ('product_id', '=', product.id),
                ('location_id', '=', location.id)
            ])

            total = 0
            for q in quants:
                total += q.quantity

            product.qty_pos_locations = total
            product.product_tmpl_id.qty_pos_location=total

    @api.model
    def _load_pos_data_fields(self, config_id):
        fields_list = super()._load_pos_data_fields(config_id)
        fields_list.append('qty_pos_locations')
        return fields_list