from odoo import api, fields, models, _
from odoo.exceptions import UserError


class AccountPayment(models.Model):
    _inherit = "account.payment"

    invoice_record_id=fields.One2many('invoice.record.lines','account_payment_id',string="Invoice Record Lines")

    def action_post(self):
        for payment in self:
            if (
                payment.require_partner_bank_account
                and not payment.partner_bank_id.allow_out_payment
                and payment.payment_type == 'outbound'
            ):
                raise UserError(_(
                    "To record payments with %(method_name)s, the recipient bank account must be manually validated. "
                    "You should go on the partner bank account of %(partner)s in order to validate it.",
                    method_name=self.payment_method_line_id.name,
                    partner=payment.partner_id.display_name,
                ))
        self.filtered(lambda pay: pay.outstanding_account_id.account_type == 'asset_cash').state = 'paid'
        self.filtered(lambda pay: pay.state in {False, 'draft', 'in_process'}).state = 'in_process'
        for lines in self.invoice_record_id:

            if any(m.state != 'posted' for m in lines.invoice_id):
                raise UserError(_("You can only register payment for posted journal entries."))
            if any(m.move_type == 'entry' for m in lines.invoice_id):
                raise UserError(_("You cannot register payments for miscellaneous entries."))
            return lines.invoice_id.line_ids.action_register_payment()
