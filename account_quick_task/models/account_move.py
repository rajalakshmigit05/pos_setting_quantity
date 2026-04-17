from odoo import models, fields, api


class AccountMove(models.Model):
    _inherit = 'account.move'

    sale_id = fields.Many2many('sale.order', string='Sale Order', domain=[('invoice_status', '!=', 'invoiced')])
    quantity_set = fields.Float(string='Quantity')

    @api.onchange('sale_id', 'quantity_set')
    def invoice_add_line(self):
        self.invoice_line_ids = [(5, 0, 0)]

        lines = []
        for rec in self:
            if rec.sale_id:
                for order in rec.sale_id:
                    for line in order.order_line:
                        if line.product_uom_qty == rec.quantity_set:
                            lines.append((0, 0, {
                                'product_id': line.product_id.id,
                                'quantity': line.product_uom_qty,
                                'price_unit': line.price_unit,
                                    }))

                self.invoice_line_ids = lines

