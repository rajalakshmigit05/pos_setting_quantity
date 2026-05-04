from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    state = fields.Selection(selection_add=[
        ('request','Request'),('approve', 'Approve'),('reject','Reject'),('sale',)
    ], string='Status', tracking=True, ondelete={'approve': 'cascade'}, copy=False)
    accepted=fields.Boolean(string='Accepted',default=False)
    def action_confirm(self):
        params = self.env['ir.config_parameter'].sudo().get_param('sale.custom_float_threshold')
        threshold = float(params)
        if self.margin_percent*100 < threshold*100 and self.accepted==False:
            self.write({'state':'request'})
        else:
            return super(SaleOrder, self).action_confirm()


    def accept_sale_order(self):
        self.accepted = True
        self.write({'state': 'draft'})
        self.action_confirm()

    def reject_sale_order(self):
        self.write({'state': 'reject'})