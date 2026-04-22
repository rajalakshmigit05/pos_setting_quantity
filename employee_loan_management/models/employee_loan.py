from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

class EmployeeLoan(models.Model):
    _name = 'employee.loan'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Name", readonly=True, Tracking=True, copy=False,
                         default=lambda self: _('New'))

    @api.model_create_multi
    def create(self, vals_list):
        """ Create a sequence for the student model """
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('repair.repair') or 'New'
        return super().create(vals_list)



    employee_id = fields.Many2one('hr.employee', string="Employee",domain="[('loan_not_allowed', '=', False)]")
    loan_amount = fields.Float(string="Loan Amount")
    installment_count = fields.Integer(string="Installment Count")
    start_date=fields.Date(string="Start Date")
    state = fields.Selection(
        selection=[('draft', 'Draft'), ('approved', 'Approved'), ('ongoing', 'Ongoing'),('paid', 'Paid')],
        string="State",default='draft',tracking=True,store=True)
    loan_line_ids=fields.One2many(
        'employee.loan.line','employee_loan',string="Loan Lines"
    )
    installment_amount=fields.Float(string="Installment amount",store=True)
    total_payable = fields.Float(string="Total Payable",compute="_compute_total_payable")
    loan_count=fields.Integer(string="Installments",compute="_compute_loan_count")
    paid_amount=fields.Float(string="Paid",compute="_compute_paid_amount")
    balance_amount=fields.Integer(string="Balance",compute="_compute_balance_amount")
    source_document = fields.Reference(selection=[('sale.order', 'Sale Order'),
                                                  ('purchase.order', 'Purchase Order'),
                                                  ('account.move', 'Invoice')],
                                       string="Source Document")
    total_amount = fields.Monetary(
        string="Total Amount",
        currency_field='currency_id',
        digits=(12, 2)
    )
    currency_id = fields.Many2one('res.currency', string="Currency")

    @api.onchange('loan_amount','installment_count')
    def _compute_installment_amount(self):
        if self.installment_count!=0:
            self.installment_amount=self.loan_amount / self.installment_count
        else:
            self.installment_amount=self.loan_amount


    @api.onchange('loan_amount')
    def _compute_total_payable(self):
        self.total_payable=self.loan_amount

    @api.depends('loan_amount')
    def action_confirm(self):

        if self.loan_amount > 0:
            self.write({'state':'approved'})
        else:
            raise ValidationError(
                _("Loan amount must be greater than zero!!!"))

    @api.onchange('loan_line_ids')
    def _compute_loan_count(self):
        self.loan_count=len(self.loan_line_ids)


    @api.readonly
    def action_get_installment_record(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('employee_loan_management.employee_loan_line_action')
        action['domain'] = [('employee_loan', '=', self.id)]
        action['context'] = {'default_employee_loan': self.id}

        return action

    def action_generate_installments(self):
        self.write({'state': 'ongoing'})
        for count in range(self.installment_count):
            self.write({
                'loan_line_ids': [(0, 0, {
                    'employee_loan': self.id,
                    'date': self.start_date,
                    'amount': self.installment_amount,
                    'paid': False,
                })]
            })



    @api.onchange('loan_line_ids')
    def _compute_paid_amount(self):
        paid_total = 0
        for record in self.loan_line_ids:

            if record.paid == True:
                paid_total+=record.amount

        self.paid_amount=paid_total

    def _compute_balance_amount(self):
        if self.paid_amount >= self.total_payable:
            self.balance_amount=0
        else:
            self.balance_amount=self.total_payable - self.paid_amount

    def action_pay(self):
        for record in self.loan_line_ids:
            if record.paid == False:
                record.write({'paid': True})
                break
        if self.balance_amount == 0:
            self.write({'state': 'paid'})
        else:
            self.write({'state': 'ongoing'})

    # def action_get_installment_record(self):




