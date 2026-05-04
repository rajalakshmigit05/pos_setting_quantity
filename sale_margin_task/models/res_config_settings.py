from odoo import models, fields, api


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    custom_float_threshold = fields.Float(string='Margin Threshold',config_parameter='sale.custom_float_threshold')


