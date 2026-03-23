from odoo import fields, models


class vehicle_repair_tag(models.Model):
    _name = 'vehicle.repair.tag'
    _description = 'Vehicle Repair Tag'

    name = fields.Char('Tag Name', required=True, translate=True)
    color = fields.Integer('Color')

    _name_uniq = models.Constraint(
        'unique (name)',
        'Tag name already exists!',
    )