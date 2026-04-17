import datetime

from odoo import models, fields, api, _
from dateutil.relativedelta import relativedelta
import pytz


class AbsentModel(models.Model):
    _name = 'absent.model'
    _description = 'Absent Employee Records'
    _order = 'absence_date desc'

    employee_id = fields.Many2one('hr.employee', string="Employee", required=True)
    absence_date = fields.Date(string="Absence Date", default=fields.Date.context_today, required=True)
    company_id = fields.Many2one('res.company', string="Company", related='employee_id.company_id')

    @api.model
    def _cron_absence_detection(self):

        today = datetime.date.today()

        checked_in_emp = self.env['hr.attendance'].search([
            ('check_in', '<=', fields.Datetime.to_string(datetime.datetime.combine(today, datetime.time.min))),
            ('check_in', '>=', fields.Datetime.to_string(datetime.datetime.combine(today, datetime.time.max)))
        ]).mapped('employee_id').ids

        absent_employees = self.env['hr.employee'].search([
            ('id', 'in', checked_in_emp),
            ('active', '=', True)
        ])

        absent_vals = []
        for emp in absent_employees:
            absent_vals.append({
                'employee_id': emp.id,
                'absence_date': today,
            })

        if absent_vals:
            self.create(absent_vals)

