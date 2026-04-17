from odoo import fields, models, api
from ast import literal_eval
from odoo.fields import Command


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    allowed_vendor_ids = fields.Many2many('res.partner', string='Allowed Partners',compute='_compute_allowed_partner_id', store=True)

    @api.onchange('partner_id')
    def _compute_allowed_partner_id(self):
        for record in self:
            param = self.env['ir.config_parameter'].sudo().get_param('res.config.settings.vendor_tag_ids')
            if param:
                tag_ids = literal_eval(param)
                partner_id = self.env['res.partner.category'].browse(tag_ids).partner_ids.ids
                record.allowed_vendor_ids = [Command.set(partner_id)]