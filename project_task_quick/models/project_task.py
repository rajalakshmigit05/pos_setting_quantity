from odoo import fields, models, api,_
from odoo.fields import Command
from odoo.exceptions import ValidationError

class ProjectTask(models.Model):
    _inherit = 'project.task'

    allowed_user_ids = fields.Many2many('res.users',  'project_task_allowed_users_rel', string='Allowed Users',
                                        compute='_compute_allowed_user_id', store=True)

    @api.depends('tag_ids')
    def _compute_allowed_user_id(self):
        for record in self:
            if record.tag_ids:
                users = self.env['res.users'].search([('tag_ids', 'in', record.tag_ids.ids)])
                record.allowed_user_ids = [Command.set(users.ids)]
            else:
                record.allowed_user_ids = [Command.clear()]

    @api.onchange('stage_id')
    def onchange_stage_id(self):
        for record in self:
            if record.stage_id.name == 'In Progress':
                for user in record.user_ids:
                    self.write({
                        'timesheet_ids': [(0, 0, {
                        'name': 'Work description',
                        'date': fields.Date.today(),
                        'employee_id': user.partner_id.id,
                        })]
                    })
            for rec in record.timesheet_ids:
                if record.stage_id.name == 'Done' and rec.unit_amount == 0:
                    raise ValidationError(
                        _("Timesheet amount must be greater than 0!!!"))

