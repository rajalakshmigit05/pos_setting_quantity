from odoo import models, fields

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    discount_limit = fields.Float(
        related='pos_config_id.discount_limit',
        readonly=False,store=True
    )


