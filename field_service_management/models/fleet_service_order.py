
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from odoo.fields import Command


class FleetServiceOrder(models.Model):
    _name = "fleet.service.order"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Name", readonly=True, Tracking=True, copy=False,
                       default=lambda self: _('New'))

    @api.model_create_multi
    def create(self, vals_list):
        """ Create a sequence for the student model """
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('repair.repair') or 'New'
        return super().create(vals_list)

    allowed_product = fields.Many2many(
        'fleet.vehicle', string='Allowed Product Templates', compute='_compute_allowed_vehicles', store=True)
    vehicle_id=fields.Many2one('fleet.vehicle',string="Vehicle")
    technician_id=fields.Many2one('hr.employee',string="Technician",domain=[('is_available_technician','=',True)])
    # vehicle_id = fields.Many2one('fleet.vehicle', string="Vehicle",domain=[('id','in',technician_id.vehicle_ids)])
    # vehicle_service=fields.Many2one('fleet.service.order',string="Vehicle Service")
    service_date=fields.Date(string="Service Date")
    state = fields.Selection(
        selection=[('draft', 'Draft'), ('confirmed', 'Confirmed'), ('in progress', 'In Progress'), ('done', 'Done'),('cancelled', 'Cancelled')],
        string="State", default='draft', tracking=True, store=True)
    part_ids=fields.One2many('fleet.service.order.part','order_id',string="Parts")
    checklist_ids=fields.One2many('fleet.service.order.checklist','order_id',string="Checklists")
    parts_total=fields.Float(string="Total Parts",compute='_compute_parts_total')
    labour_cost=fields.Float(string="Labour Cost")
    grand_total=fields.Float(string="Grand Total",compute='_compute_grand_total')
    checklist_progresss=fields.Float(string="Checklist Progress",compute='_compute_checklist_progress',store=True)
    type_ids=fields.Many2many('checklist.type',string="Type")

    @api.onchange('allowed_product')
    def _compute_vehicle_id(self):
        for record in self:
            # vehicles = self.env['hr.employee'].search([]).mapped('vehicle_ids')
            # print(vehicles.ids)
            # if vehicles:
            #     order.vehicle_id = [Command.set(vehicles.ids)]
            print(record.allowed_product,"ONCHANGEE")
            for vehicles in record.allowed_product:
                print(vehicles.id.origin)
            for order in self:
                vehicles = self.env['hr.employee'].search([]).mapped('vehicle_ids')
                print(vehicles.ids, "HHHHHHHH")
                if vehicles:
                    order.vehicle_id = [Command.set(vehicles.ids)]

    def _compute_allowed_vehicles(self):
        for order in self:
            vehicles = self.env['hr.employee'].search([]).mapped('vehicle_ids')
            print(vehicles.ids,"HHHHHHHH")
            if vehicles:
                order.allowed_product = [Command.set(vehicles.ids)]
            print(order.allowed_product.ids,"FFFF")

            # else:
            #     temp_all = self.env['product.template'].search([]).ids
            #     order.allowed_product = [Command.set(temp_all)]


    # def _compute_vehicle_id(self):
    #     for record in self:
    #         record.

    @api.onchange('part_ids')
    def _compute_parts_total(self):

        for record in self:
            total_p = 0
            for records in record.part_ids:

                total_p += records.quantity * records.unit_price

            record.parts_total=total_p

    @api.onchange('parts_total','labour_cost')
    def _compute_grand_total(self):
        for record in self:
            record.grand_total=record.parts_total+record.labour_cost

    @api.depends('checklist_ids')
    def _compute_checklist_progress(self):
        count=0

        for record in self:
            for checklist in record.checklist_ids:
                if checklist.is_done:
                    count+=1
            if len(record.checklist_ids)>0:
                record.checklist_progresss=(count/len(record.checklist_ids))*100



    def action_confirm(self):
        vehicles = self.env['hr.employee'].search([]).mapped('vehicle_ids')
        # print(vehicles)

        for record in self:
            if len(record.part_ids)>0:
                record.write({'state':'confirmed'})
            else:
                raise ValidationError(
                        _("Atleast one part to be selected!!!"))
    def action_start_service(self):
        for record in self:
            if record.technician_id:
                record.write({'state': 'in progress'})
            else:
                raise ValidationError(
                    _("Atleast one Technician to be selected!!!"))
    def action_cancel(self):
        for record in self:
            record.write({'state': 'cancelled'})

    def action_checklist(self):

        for record in self:
            record.ensure_one()
            for line in record.type_ids:
                print(line,"line")
                for rec in record.checklist_ids:
                    print(rec,"rec")
                    print(line.name,",",rec.task_name)
                    if line.name in rec.task_name:
                        return {
                            'type': 'ir.actions.client',
                            'tag': 'display_notification',
                            'params': {
                                'type': 'danger',
                                'message': _("Do not duplicate!!!"),
                            }
                        }

                record.write({
                    'checklist_ids': [(0, 0, {
                        'order_id': record.id,
                        'task_name': line.name,
                        'is_done': False,
                        'note': "",
                    })]
                })
    @api.onchange('checklist_progresss')
    def _onchange_progress(self):
        for record in self:
            if record.checklist_progresss == 100 and record.state=='in progress':
                record.write({'state': 'done'})

