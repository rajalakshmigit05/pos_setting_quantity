from odoo import models, fields, api
from ast import literal_eval


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    customer_tag_ids = fields.Many2many(comodel_name='res.partner.category',string='Customer Tag')
    vendor_tag_ids = fields.Many2many(comodel_name='res.partner.category', relation='project_contacts_rel',column1='config_id', column2='partner_id', string='Vendor Tag')
    margin_thresholds = fields.Float(string='Margin Threshold',config_parameter='res.config.settings.margin_threshold')

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        icp_sudo = self.env['ir.config_parameter'].sudo()

        customer_tags = icp_sudo.get_param('res.config.settings.customer_tag_ids')
        vendor_tags=icp_sudo.get_param('res.config.settings.vendor_tag_ids')
        # margin=icp_sudo.get_param('res.config.settings.margin_thresholds')
        res.update(
            customer_tag_ids=[(6, 0, literal_eval(customer_tags))] if customer_tags else False,
        )
        res.update(
            vendor_tag_ids=[(6, 0, literal_eval(vendor_tags))] if vendor_tags else False,
        )
        # res.update(
        #     margin_thresholds=[(6, 0, literal_eval(margin))] if margin else False,
        # )
        return res

    def set_values(self):
        super(ResConfigSettings, self).set_values()
        self.env['ir.config_parameter'].sudo().set_param(
            'res.config.settings.customer_tag_ids',
            self.customer_tag_ids.ids
        )
        self.env['ir.config_parameter'].sudo().set_param(
            'res.config.settings.vendor_tag_ids',
            self.vendor_tag_ids.ids
        )
        # self.env['ir.config_parameter'].sudo().set_param(
        #     'res.config.settings.margin_thresholds',
        #     self.margin_thresholds
        # )
