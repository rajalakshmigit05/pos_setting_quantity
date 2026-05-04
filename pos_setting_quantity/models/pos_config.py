
from odoo import models, fields,api

class PosConfig(models.Model):
    _inherit = 'pos.config'

    stock_location_id = fields.Many2one('stock.location',string="Product Location",store=True)



