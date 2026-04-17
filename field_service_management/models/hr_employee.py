from odoo import api, fields, models, _

class HrEmployee(models.Model):
    _inherit = "hr.employee"

    is_available_technician=fields.Boolean(string="Available Technician",default=True)
    vehicle_ids=fields.Many2many('fleet.vehicle',string="Vehicles")
