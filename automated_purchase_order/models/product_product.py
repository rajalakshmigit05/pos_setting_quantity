from odoo import api, fields, models, _

class ProductProduct(models.Model):
    _inherit = "product.product"



    def action_purchase_product(self):
        self.ensure_one()
        return {
            'name': _('Purchase Product'),
            'type': 'ir.actions.act_window',
            'res_model': 'wizard.purchase',
            'view_mode': 'form',
            'target': 'new',
        }
