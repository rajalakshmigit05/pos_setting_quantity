from odoo import api, fields, models, _

class ProductProduct(models.Model):
    _inherit = "product.product"

    average_product_cost = fields.Float(string="Average Product Cost",compute="_compute_avg_cost",store=True,default=0)

    @api.depends('qty_available')
    def _compute_avg_cost(self):
        for record in self:
            avg_cost = 0
            total_price = 0
            total_quantity = 0
            if record.qty_available:
                purchase_orders = self.env['purchase.order'].search([('product_id', '=', self.id), ('state', '=', 'purchase')])
                stock_picking_id=self.env['stock.picking'].search([])

                for records in stock_picking_id:
                    for purchase in purchase_orders:
                        if records.origin and records.origin == purchase.name:
                            total_quantity += records.move_line_ids.quantity
                            total_price += purchase.order_line.product_id.standard_price * records.move_line_ids.quantity
            if total_quantity>0:
                avg_cost = total_price / total_quantity
            else:
                continue
            record.average_product_cost = avg_cost

