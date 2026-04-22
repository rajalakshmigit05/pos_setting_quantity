from odoo import models, fields,api,_

class StockPickingCustom(models.Model):
    _inherit = 'stock.picking'

    # def button_validate(self):
    #     for picking in self:
    #         if picking.origin:
    #             sale_order = self.env['sale.order'].search([('name', '=', picking.origin)])
    #             if sale_order and sale_order.partner_id.tolerance:
    #                 tolerance_value = sale_order.partner_id.tolerance
    #
    #                 for rec in picking.move_ids:
    #                     product_quantity = sale_order.order_line.product_uom_qty
    #                     min_dquantity=abs(product_quantity-tolerance_value)
    #                     max_dquantity=abs(product_quantity+tolerance_value)
    #                     print(min_dquantity,max_dquantity)
    #                     if rec.quantity<min_dquantity or rec.quantity>max_dquantity:
    #                         return {
    #                             'name': _('Tolerance Warning'),
    #                             'type': 'ir.actions.act_window',
    #                             'res_model': 'wizard.warning',
    #                             'view_mode': 'form',
    #                             'target': 'new',
    #                         }
    #
    #     return super(StockPickingCustom, self).button_validate()
