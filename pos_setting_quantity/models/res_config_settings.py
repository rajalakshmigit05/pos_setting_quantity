from odoo import models, fields, api


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    stock_location_id = fields.Many2one(
        related='pos_config_id.stock_location_id',
        readonly=False,
        store=True
    )

    @api.onchange('stock_location_id')
    def _onchange_stock_location_id(self):
        for config in self:
            products = self.env['product.product'].search([])
            product_tmplt = self.env['product.template'].search([])

            products.write({
                'pos_location_id': config.stock_location_id.id
            })
            product_tmplt.write({
                'pos_location_id': config.stock_location_id.id
            })

            self.env['bus.bus']._sendone("RELOAD_POS", "RELOAD_POS", {"message": "refresh"})
