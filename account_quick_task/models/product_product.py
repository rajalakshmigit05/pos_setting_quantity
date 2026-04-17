from odoo import models, fields, api

class ProductProduct(models.Model):
    _inherit = "product.product"

    sale_id = fields.Many2one(comodel_name='sale.order', string='Sale Order')
