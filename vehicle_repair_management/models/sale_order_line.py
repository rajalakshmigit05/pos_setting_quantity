from odoo import models, fields,api,_


class SaleOrderCustom(models.Model):
   _inherit = 'sale.order.line'

   tolerance = fields.Float(string="Tolerance",readonly=False,digits=(12,4),compute='_compute_tolerance',store=True)
   product_ids = fields.Many2one('product.product', string='Product ID',store=True)

   def _compute_tolerance(self):
      for record in self:
         record.tolerance=record.order_partner_id.tolerance
         return record.tolerance

   @api.onchange('order_id.product_add')
   def _compute_products_line(self):
      for rec in self:
         print("HHHHHHH")
         rec.product_template_id=rec.product_add
         return rec.product_template_id



