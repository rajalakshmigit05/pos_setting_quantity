# from odoo import models, fields, api
#
#
# class ResPartner(models.Model):
#     _inherit = 'res.partner'
# 
#     most_sold = fields.Many2one('product.product',string="Most Sold Product",compute="_compute_sale_best",store=True)
#     total_sold_quantity = fields.Float(string='Total Sold Quantity',compute="_compute_sale_best",store=True)
#     min_sale_price = fields.Float(string='Min Sold Price',compute="_compute_sale_best",store=True)
#     max_sale_price = fields.Float(string='Max Sale Price',compute="_compute_sale_best",store=True)
#
#     @api.depends('sale_order_ids.order_line.product_id','sale_order_ids.order_line.product_uom_qty','sale_order_ids.order_line.price_unit')
#     def _compute_sale_best(self):
#         for partner in self:
#
#             sale_orders = self.env['sale.order'].search([('partner_id', '=', partner.id),('state', '=', 'sale')])
#             sale_lines = self.env['sale.order.line'].search([('order_id', 'in', sale_orders.ids)])
#             product_records = {}
#
#             for line in sale_lines:
#                 product = line.product_id
#
#                 if product not in product_records:
#                     product_records[product] = 0.0
#
#                 product_records[product] += line.product_uom_qty
#
#             most_sold_product = max(product_records,key=product_records.get)
#
#             product_lines = sale_lines.filtered(lambda l: l.product_id == most_sold_product)
#             prices = product_lines.mapped('price_unit')
#             partner.most_sold = most_sold_product
#             partner.total_sold_quantity = product_records[most_sold_product]
#             partner.min_sale_price = min(prices)
#             partner.max_sale_price = max(prices)