from odoo import api, fields, models, _

class VehicleRepairParts(models.Model):
    _name = 'vehicle.repair.parts'
    _description = 'Vehicle Repair Parts'
    r_id = fields.Many2one('vehicle.repair')
    product=fields.Many2one('product.product',string='Product')
    quantity = fields.Float(string='Quantity',default=1)
    unit_price = fields.Float(related="product.standard_price",string='Unit Price',readonly=False,default=lambda self: self.product.standard_price)
    sub_totals = fields.Float(string='Sub Total',compute='_compute_sub_totals',store=True)
    total_sum_field = fields.Float(string='Total Sum', compute='_compute_total_sum')

    @api.depends('sub_totals','r_id')
    def _compute_total_sum(self):
        all_records = self.env['vehicle.repair.parts'].search([])
        records_sum = sum(all_records.mapped('sub_totals'))

        for record in self:
            record.total_sum_field = records_sum
            return record.total_sum_field

    @api.depends('quantity', 'unit_price')
    def _compute_sub_totals(self):
        for record in self:
            record.sub_totals = record.quantity * record.unit_price
            return record.sub_totals




