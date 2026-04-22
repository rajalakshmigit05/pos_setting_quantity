from odoo import api, exceptions, fields, models, _


class StockPartialCheck(models.TransientModel):
    _name = 'stock.partial.check'


    message = fields.Char(string="Message",default=" The quantity in the transfer should be between minimum tolerance level and maximum tolerance level"
                                                   " i.e [minimum tolerance=quantity-tolerance% and maximum tolerance=quantity+tolerance%]")

    def action_accept(self):
        picking_id = self.env.context.get('active_id')
        if picking_id:
            picking = self.env['stock.picking'].browse(picking_id)
            picking.write({'state': 'done'})
        return {'type': 'ir.actions.act_window_close'}

    def action_cancel(self):
        return {'type': 'ir.actions.act_window_close'}
