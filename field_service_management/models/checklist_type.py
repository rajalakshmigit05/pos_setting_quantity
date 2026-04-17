from odoo import api, fields, models, _

class ChecklistType(models.Model):
    name = fields.Char(string="Name")