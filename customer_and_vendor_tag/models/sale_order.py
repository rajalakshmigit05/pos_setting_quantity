from odoo import models, fields, api
from ast import literal_eval
from odoo.fields import Command

class SaleOrder(models.Model):
    _inherit = "sale.order"

    allowed_partner_ids = fields.Many2many('res.partner', string='Allowed Partners', compute='_compute_allowed_partner_id',store=True)
    @api.depends('partner_id')
    def _compute_allowed_partner_id(self):
        for record in self:
            param = self.env['ir.config_parameter'].sudo().get_param('res.config.settings.customer_tag_ids')
            margin=self.env['ir.config_parameter'].sudo().get_param('res.config.settings.margin_thresholds')
            print(margin,"Marrrr")

            if param:
                    tag_ids= literal_eval(param)

                    partner_id=self.env['res.partner.category'].browse(tag_ids).partner_ids.ids
                    record.allowed_partner_ids = [Command.set(partner_id)]