from odoo import api, fields, models, _

class FleetServiceOrderChecklist(models.Model):

    _name = 'fleet.service.order.checklist'

    order_id=fields.Many2one('fleet.service.order',string='service')
    task_name=fields.Char(string="Task")
    is_done=fields.Boolean(string="Is Done")
    note=fields.Text(string="Note")