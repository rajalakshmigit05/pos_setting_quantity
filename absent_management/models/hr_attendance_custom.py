from odoo import models, fields, api, _


class HrAttendanceCustom(models.Model):
    _inherit = 'hr.attendance'

    def unlink(self):

        absent_model = self.env['absent.model']
        for attendance in self:

            attendance_date = attendance.check_in.date()

            existing = absent_model.search([
                ('employee_id', '=', attendance.employee_id.id),
                ('absence_date', '=', attendance_date)
            ])

            if not existing:
                absent_model.create({
                    'employee_id': attendance.employee_id.id,
                    'absence_date': attendance_date,
                })

        return super(HrAttendanceCustom, self).unlink()
