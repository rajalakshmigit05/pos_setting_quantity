from odoo import models, fields,api

class PurchaseOrderCustom(models.Model):
    _inherit = 'purchase.order.line'

    tolerance = fields.Float(string="Tolerance", readonly=False, digits=(12, 4), compute='_compute_tolerance',
                             store=True)


    @api.depends('order_id.origin')
    def _compute_tolerance(self):
        for record in self:
            if record.order_id:
                sale_order = self.env['sale.order'].search([('name', '=', record.order_id.origin)], limit=1)
                record.tolerance = sale_order.partner_id.tolerance
            else:
                record.tolerance = 0.0

