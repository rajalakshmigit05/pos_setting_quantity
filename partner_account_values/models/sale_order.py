from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'


    def action_confirm(self):
        for record in self:
            record.partner_id.write({'account_payable':record.partner_id.account_payable+record.amount_total})
            return super(SaleOrder, self).action_confirm()
