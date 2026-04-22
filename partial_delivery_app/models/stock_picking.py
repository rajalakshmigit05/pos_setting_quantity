from odoo import models, fields,api,_

class StockPickingCustom(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        for picking in self:
            if self.env.user.has_group('.group_request_manager'):
                print("LLLLLLL")
            if picking.origin:
                sale_order = self.env['sale.order'].search([('name', '=', picking.origin)])


                for rec in picking.move_ids:
                    product_quantity = sale_order.order_line.product_uom_qty
                    product_qty_available = rec.product_id.qty_available
                    print(product_qty_available,"product_id,..")
                    print(product_quantity,"product_quantity....")

                    if product_quantity>product_qty_available and rec.product_id.restrict_delivery and self.env.user.has_group('partial_delivery_app.group_request_manager'):
                        return {
                            'name': _('Tolerance Warning'),
                            'type': 'ir.actions.act_window',
                            'res_model': 'stock.partial.check',
                            'view_mode': 'form',
                            'target': 'new',
                        }

        return super(StockPickingCustom, self).button_validate()

    def approve_delivery(self):
        print("approve_delivery")
