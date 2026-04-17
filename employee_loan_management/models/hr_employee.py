from odoo import api, fields, models, _

class HrEmployee(models.Model):
    _inherit = "hr.employee"

    loan_not_allowed=fields.Boolean(string="Loan Not Allowed",default=False)
