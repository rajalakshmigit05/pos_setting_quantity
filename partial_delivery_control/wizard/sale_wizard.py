from odoo import api, exceptions, fields, models, _


class SaleWizard(models.TransientModel):
    _name = 'sale.wizard'


    message = fields.Char(string="Message",default="amount greater than 1000!!!")

    def action_accept(self):
        return {'type': 'ir.actions.act_window_close'}
