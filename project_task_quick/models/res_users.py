from odoo import fields,models

class HrEmployee(models.Model):
    _inherit = 'res.users'

    tag_ids=fields.Many2many('project.tags',string="Project Tags")