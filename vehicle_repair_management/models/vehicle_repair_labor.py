from odoo import api, fields, models, _

class VehicleRepairLabor(models.Model):
    _name = 'vehicle.repair.labor'
    _description = 'Vehicle Repair Labor'
    repair_id = fields.Many2one('vehicle.repair')
    details=fields.Char(string='Details')
    employee = fields.Many2one('hr.employee', string='Employee')
    currency_id = fields.Many2one('res.currency', string='Currency')
    hourly_wage = fields.Monetary(related='employee.hourly_cost', string='Hourly Wage', currency_field='currency_id')
    hours_spent=fields.Float(string='Hours Spent')
    sub_total=fields.Float(string='Sub Total',compute='_compute_sub_total',store=True)
    total_sum_fields = fields.Float(string='Total Sum', compute='_compute_total_sum')

    @api.depends('sub_total', 'repair_id')
    def _compute_total_sum(self):
        all_records = self.env['vehicle.repair.labor'].search([])
        records_sum = sum(all_records.mapped('sub_total'))

        for record in self:
            record.total_sum_fields= records_sum
            return record.total_sum_fields

    @api.depends('hourly_wage','hours_spent')
    def _compute_sub_total(self):
            for record in self:
                record.sub_total = record.hourly_wage * record.hours_spent
                return record.sub_total

