# from odoo import api, exceptions, fields, models, _
#
#
# class WizardWarning(models.TransientModel):
#     _name = 'wizard.warning.access'
#
#
#     message = fields.Char(string="Message",default="Request Product")
#     #
#     def action_accept(self):
#         product_id = self.env.context.get('active_id')
#         if product_id:
#             product = self.env['product.template'].browse(product_id)
#             # picking.write({'state': 'done'})
#             print(product,"product")
#         return {'type': 'ir.actions.act_window_close'}
#
#     def action_cancel(self):
#         return {'type': 'ir.actions.act_window_close'}
