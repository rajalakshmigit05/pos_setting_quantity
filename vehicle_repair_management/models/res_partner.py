from odoo import models, fields,api


class ResPartner(models.Model):
    _inherit = 'res.partner'
    state = fields.Selection([
            ('non service customer', 'Non Service Customer'),
            ('service customer', 'Service Customer'),
        ], string='Status',default='non service customer', tracking=True)

    vehicle_count = fields.Integer(string="Vehicles", compute='compute_vehicle_count', default=0)
    tolerance=fields.Float(string='Tolerance',store=True, help="Tolerance of the vehicle.")
    product_record=fields.One2many('product.product','partner_id',string="Product",store=True)
    bool_value = fields.Boolean(string="Boolean Value",required=True)
    count_value = fields.Integer(string="Count Value",required=True)
    allowed_product_id = fields.Many2many(
        'product.product', string='Allowed Product Templates',store=True)
    @api.onchange('product_record')
    def onchange_product_rec(self):
        print(self.product_record.ids,"HHH")

    @api.onchange('tolerance')
    def onchange_tolerance(self):
        sale_order = self.env['sale.order']

    def compute_vehicle_count(self):
        for record in self:
            record.vehicle_count = self.env['vehicle.repair'].search_count([('partner_id', '=', self.id)])
            if record.vehicle_count > 0:
                record.write({'state': 'service customer'})
            else:
                record.write({'state': 'non service customer'})

    def action_get_vehicles_record(self):
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Vehicles',
            'view_mode': 'list',
            'res_model': 'vehicle.repair',
            'domain': [('partner_id', '=', self.id)],
            'context': "{'create': False}"
        }

    def action_vehicles_repair(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Vehicles',
            'view_mode': 'form',
            'res_model': 'vehicle.repair',
            'domain': [('partner_id', '=', self.id)],
            'context': "{'create': False}"
        }

