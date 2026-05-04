from odoo import models, fields,api,_
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def button_confirm(self):
        for record in self:
            record.partner_id.write({'account_receivable':record.partner_id.account_receivable+record.amount_total})
            return super(PurchaseOrder, self).button_confirm()