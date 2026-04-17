from odoo import models, fields, api,_
from odoo.exceptions import ValidationError

class PosOrderLine(models.Model):
    _inherit = 'pos.order'

    #
    #
    # @api.depends('lines.discount')
    # def _validation_discount(self):
    #     print("FFFFFFFF")
    #     for rec in self:
    #         print(sum(rec.lines.discount))
    #         if sum(rec.lines.discount) > rec.lines.discount_limit:
    #             print("HHHHHH")
    #             raise ValidationError(
    #                 _("Limit Exceededdd!!!!"))

