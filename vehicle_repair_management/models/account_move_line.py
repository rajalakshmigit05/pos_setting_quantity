from datetime import date
from odoo import models, fields,api


class AccountMove(models.Model):
    _inherit = "account.move"

    detail= fields.Many2one(comodel_name='vehicle.repair',readonly=False)
    detail_ids=fields.Char(string='Details',readonly=False)

class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    test_amount=fields.Float(string="Test Amount",readonly=False)





