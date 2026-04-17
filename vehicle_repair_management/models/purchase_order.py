from odoo import models, fields,api,_
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    line_count=fields.Integer(string="Line Count Value",compute="_compute_line_count",store=True)

    @api.depends('order_line')
    def _compute_line_count(self):
        for record in self:
            record.line_count = len(record.order_line)
            return record.line_count

    @api.onchange('line_count')
    def _check_order_line(self):
        for rec in self:


            if rec.partner_id and rec.partner_id.bool_value:
                if rec.partner_id.count_value<rec.line_count:
                    raise ValidationError(
                    _("Order line count should be less than Count value"))


