from odoo import api, fields, models

class MrpProductionMaterialLine(models.Model):
    _name = 'mrp.production.material.line'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    production_id=fields.Many2one('mrp.production.ext',string="Production")
    product_id=fields.Many2one('product.product',string="Product")
    required_qty=fields.Float(string="Required Qty")
    avail_qty=fields.Float(string="Available Qty")
    consumed_qty=fields.Float(string="Consumed Qty")


