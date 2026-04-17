from odoo import models, fields, api,_



class SaleOrder(models.Model):
    _inherit = "sale.order.line"

    # def action_view_record_form(self):
    #     self.ensure_one()
    #
    #     return {
    #         'type': 'ir.actions.act_window',
    #         'name': 'Record Details',
    #         'res_model': 'sale.order',
    #
    #         # 'domain': [('partner_id', '=', self.id)],
    #         'view_mode': 'list',
    #         # 'target': 'current',
    #     }