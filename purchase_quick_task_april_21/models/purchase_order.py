from odoo import fields, models, api,_
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_confirm(self):
        for record in self:
            for rec in self.env['ir.attachment'].search([]):
                if rec.res_model=="purchase.order" and record.id not in self.env['ir.attachment'].search([]).mapped("res_id"):
                    raise ValidationError(
                        _("order line add!!"))

        return super(PurchaseOrder, self).button_confirm()
