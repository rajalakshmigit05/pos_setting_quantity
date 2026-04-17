from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
class EmployeeLoan(models.Model):
    _name = 'employee.loan'

    name = fields.Char(string="Reference", readonly=True, Tracking=True, copy=False,
                            default=lambda self: _('New'))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('repair.repair') or 'New'
        return super().create(vals_list)

    employee_id=fields.Many2one('hr.employee', string="Employee",domain=[('loan_not_allowed','=',False)])
    loan_amount=fields.Float(string="Loan Amount")
    installment_counts=fields.Integer(string="Installment Count")
    line_count=fields.Integer(string="Loan Lines",compute='_compute_installment_count')
    start_date=fields.Date(string="Start Date")
    state = fields.Selection(
        selection=[('draft', 'Draft'), ('approved', 'Approved'), ('ongoing', 'Ongoing'),
                   ('paid', 'Paid')],
        string="State", default='draft', copy=False, tracking=True)
    loan_line_id=fields.One2many('employee.loan.line','loan_id',string="Loan Line")
    installment_amount=fields.Float(string="Installment Amount")
    total_payable=fields.Float(string="Total Payable",compute='_compute_total_payable',store=True)
    # insta_count=fields.Integer(string="Installment Count",)
    paid_amounts=fields.Float(string="Paid Amount",compute='_compute_paid_amount')
    balance_amount=fields.Float(string="Balance Amount",compute='_compute_balance_amount')
    @api.onchange('loan_amount','installment_counts')
    def install_amount_gen(self):
        if self.installment_counts>0:
            self.installment_amount=self.loan_amount // self.installment_counts
        else:
            self.installment_amount=self.loan_amount
    @api.depends('loan_amount')
    def _compute_total_payable(self):
        self.total_payable = self.loan_amount

    def action_approve(self):
        if self.loan_amount > 0:
            self.write({'state': 'approved'})
        else:
            raise ValidationError(
                _("loan amount must be greater than zero!!"))

    @api.onchange('loan_line_id')
    def _compute_installment_count(self):
        self.line_count = len(self.loan_line_id)

    def generate_installments_records(self):
        self.ensure_one()
        self.write({'state': 'ongoing'})
        for i in range(self.installment_counts):
            self.write({
                'loan_line_id': [(0, 0, {
                    'loan_id': self.id,
                    'date': self.start_date,
                    'amount':self.installment_amount,
                  'paid':False,
                })]
            })


    def action_pay(self):
        for line in self.loan_line_id:
            if line.paid== False:
                line.paid=True
                break
        if self.balance_amount == 0:
            self.write({'state': 'paid'})
        else:
            self.write({'state': 'ongoing'})
    @api.onchange('loan_line_id')
    def _compute_paid_amount(self):
        total_paid = 0
        for line in self.loan_line_id:
            if line.paid==True:
                total_paid+=line.amount
        self.paid_amounts = total_paid

    @api.depends('total_payable','paid_amounts')
    def _compute_balance_amount(self):
            self.balance_amount = self.total_payable - self.paid_amounts

    @api.readonly
    def install_ment_recorde(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('emp_loan_manage.loan_line_id')
        domain = [('loan_id', '=', self.id),]
        context = {
            'default_loan_records': self.id,
        }
        action['context'] = context
        action['domain'] = domain
        return action