from dateutil.relativedelta import relativedelta

from odoo import models, fields,api
from odoo.cli.scaffold import env


class ProductProduct(models.Model):
    _inherit = 'product.product'

    restrict_delivery=fields.Boolean('restrict delivery')
