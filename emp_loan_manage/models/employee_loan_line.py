from odoo import api, fields, models, _

class EmployeeLoanLine(models.Model):
    _name = 'employee.loan.line'

    loan_id=fields.Many2one('employee.loan',string='Loan')
    date=fields.Date(string='Date of Loan')
    amount=fields.Float(string='Amount')
    paid=fields.Boolean(string='Paid',default=False)
