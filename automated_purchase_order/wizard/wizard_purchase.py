from odoo import api, exceptions, fields, models, _


class WizardWarning(models.TransientModel):
    _name = 'wizard.purchase'


    message = fields.Char(string="Message",default="Enter quantity and price to purchase!!!")
    quantity = fields.Float(string="Quantity")
    price = fields.Float(string="Price")
    def action_confirm(self):

        self.ensure_one()
        prod_id = self.env.context.get('active_id')
        if prod_id:
            picking = self.env['product.product'].browse(prod_id)
        for i in picking.seller_ids:
            print(i.partner_id.name,"picking>>>>>")


        for line in picking.seller_ids:
            vendor_id = line.partner_id.id
            material_id = picking.id
            print(vendor_id,"vendor_id.....")
            print(material_id,"material_id.....")

            purchase_order = self.env['purchase.order'].search(
                [('partner_id', '=', vendor_id), ('state', '=', 'draft')], limit=1)

            print(purchase_order.id)
            p_line = purchase_order.order_line.filtered(lambda l: l.product_id.id == material_id)
            print(p_line,"p_line")
            if p_line:
                p_line[0].product_qty += self.quantity
            else:
                self.env['purchase.order'].create(
                    {   'partner_id':vendor_id,
                        'state': 'purchase',
                        'order_line': [(0, 0, {
                    'product_id': picking.id,
                    'product_qty': self.quantity,
                })]})
            break
        return {'type': 'ir.actions.act_window_close'}

    def action_cancel(self):
        return {'type': 'ir.actions.act_window_close'}
