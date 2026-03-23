from odoo import api, fields, models

class IrUiMenu(models.Model):
#     """
#     Model to restrict the menu for specific users.
#     """
    _inherit = 'ir.ui.menu'

    menu_id=fields.Many2one('res.users')