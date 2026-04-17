from odoo import api, fields, models, _

class InvoiceRecordLines(models.Model):
    _name = "invoice.record.lines"

    account_payment_id = fields.Many2one('account.payment', string="Account")
    invoice_id = fields.Many2one('account.move', string="Invoice",domain=[('state','=','posted')])
    amount = fields.Float(string="Amount")
