from odoo import models, fields,api
from odoo.fields import Command


class CrmLead(models.Model):
    _inherit = "crm.lead"

    allowed_user_ids = fields.Many2many('res.users', string='Allowed Partners')

    @api.onchange('partner_id')
    def onchange_partner_id(self):
        for record in self:
            print(record.partner_id.country_code,"partnercontry")
            print(record.user_id.partner_id.country_code,"usercountry")

            print(self.env['res.users'].search([]).mapped('partner_id.country_code'))
            print(self.env['res.users'].search([]).mapped('partner_id.country_code'))
            if record.partner_id.country_code in self.env['res.users'].search([]).mapped('partner_id.country_code'):
                print(self.env['res.users'].search([]).mapped('partner_id.country_code').ids,"KKKK")
