from odoo import models, fields, api,_
from odoo.exceptions import ValidationError,RedirectWarning


class ProductTemplate(models.Model):
    _inherit = 'product.template'


    @api.model_create_multi
    def create(self, values):
        print(self.env.user.has_group('product_request.group_access_restrict'),"---")
        action_id = self.env.ref('product.product_template_form_view').id
        print(action_id,"action_id")
        if not self.env.user.has_group('product_request.group_access_restrict'):
            msg = _("Request Product Creation to Manager!!!!")
            product_id = self.env.context.get('active_id')
            # if product_id:
            product = self.env['product.template'].browse(product_id)
            print(product.id,"product.id")
            raise RedirectWarning(
                message=msg,
                action={
                    'name': _('Warning'),
                    'type': 'ir.actions.act_window',
                    'res_model': 'product.template',
                    'view_mode': 'form',
                    'views': [(action_id, 'form')],
                    'domain': [('id', '=', product.id)],
                    # 'target': 'new',
                },
                button_text=_("See details")

            )
        return super(ProductTemplate, self).create(values)