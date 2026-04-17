from dateutil.relativedelta import relativedelta

from odoo import models, fields,api
from odoo.cli.scaffold import env


class ProductProduct(models.Model):
    _inherit = 'product.product'

    partner_id=fields.Many2one('res.partner')

    @api.model
    def _action_archive_products(self):
        six_months = fields.Datetime.now() - relativedelta(days=90)
        sale_orders=self.env['sale.order'].search([('state','=','sale'),('date_order','>',six_months)])
        products=self.env['product.product'].search([])
        for product in products:
            if product not in sale_orders.order_line.product_id:
                product.write({'active': False})