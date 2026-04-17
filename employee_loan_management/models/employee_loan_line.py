from odoo import api, fields, models, _

class EmployeeLoanLine(models.Model):
    _name = 'employee.loan.line'

    # loan_id = fields.Many2one('employee.loan',string='Employee Loan')

    date = fields.Date(string='Date of Loan')
    amount=fields.Float(string='Amount')
    paid=fields.Boolean(string='Paid Loan',default=False)
    # state = fields.Selection(
    #     selection=[('draft', 'Draft'), ('approved', 'Approved'), ('ongoing', 'Ongoing'),('paid', 'Paid')],
    #     string="State")
    employee_loan=fields.Many2one('employee.loan',string='Employee Loan')