from odoo import models, fields,api


class ResPartner(models.Model):
    _inherit = 'res.partner'


    sale_order_id=fields.One2many('sale.order','partner_id')
    purchase_order_id=fields.One2many('purchase.order','partner_id')

    def action_view_record_form(self):
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Record Details',
            'res_model': 'sale.order',

            # 'domain': [('partner_id', '=', self.id)],
            'view_mode': 'list',
            # 'target': 'current',
        }
