from datetime import date
from odoo import models, fields,api
class SaleOrder(models.Model):
   _inherit = 'sale.order'
   sub_date = fields.Integer(string="Days",compute="_compute_sub_date",store=True,readonly=False)

   @api.depends('date_order')
   def _compute_sub_date(self):
      for record in self:
         if record.date_order:
            quot_date=record.date_order.date()
            today=date.today()

            diff=quot_date-today
            record.sub_date = diff.days
         else:
            record.sub_date=0
