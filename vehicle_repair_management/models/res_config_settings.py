from odoo import models, fields,api

class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    user_type = fields.Selection([('internal', 'Internal'), ('portal', 'Portal'), ('public', 'Public')], string="User Access",
                                    required=True, tracking=True,config_parameter='website.user_type',store=True)




