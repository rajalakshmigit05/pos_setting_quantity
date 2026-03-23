from odoo import models, fields,api,_


class StockCustom(models.Model):
    _inherit = 'stock.move'

    tolerance = fields.Float(string="Tolerance", readonly=False, digits=(12, 4),compute='_compute_tolerance',store=True)

    @api.depends('origin')
    def _compute_tolerance(self):
        for record in self:
            if record.origin:
                sale_order = self.env['sale.order'].search([('name', '=', record.origin)], limit=1)
                record.tolerance = sale_order.partner_id.tolerance
            else:
                record.tolerance = 0.0
