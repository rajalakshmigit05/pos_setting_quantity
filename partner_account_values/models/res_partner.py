from odoo import models, fields,api

class ResPartner(models.Model):
    _inherit = "res.partner"

    account_receivable=fields.Float(string="Account Receivable")
    account_payable=fields.Float(string="Account Payable")