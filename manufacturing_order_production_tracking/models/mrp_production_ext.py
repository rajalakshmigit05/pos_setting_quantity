from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from odoo.fields import Command


class MrpProductionExt(models.Model):
    _name = 'mrp.production.ext'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Manufacturing Order Production'
    _rec_name = 'name'
    name = fields.Char(string="Name", readonly=True, Tracking=True, copy=False,
                       default=lambda self: _('New'))
    product_ids=fields.Many2one('product.template',string="Product",domain=[('is_manufacturable','=',True)])
    bom_ids=fields.Many2one('mrp.bom',string="BOM")
    quantity=fields.Float(string="Quantity")
    planned_date=fields.Date(string="Planned Date")
    state = fields.Selection(
        selection=[('draft', 'Draft'), ('confirmed', 'Confirmed'), ('in progress', 'In Progress'), ('done', 'Done'),('cancelled', 'Cancelled')],
        string="State", default='draft', tracking=True)
    material_line_ids=fields.One2many('mrp.production.material.line','production_id',string="Material Lines")
    is_material_available=fields.Boolean(string="Is Material Available",default=True)
    consumed_all = fields.Boolean(string="Consumed All",default=False)
    production_count = fields.Integer(string="Production Count", compute="_compute_production_count",store=True)
    total_consumeds=fields.Float(string="Total Consumed")
    remaining_materials=fields.Float(string="Remaing Material")
    minimum=fields.Float(string="Produced Quantity")


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('repair.repair') or 'New'
        return super().create(vals_list)

    @api.onchange('product_ids','bom_ids','quantity')
    def action_generate_bom_line(self):
        self.material_line_ids=[Command.clear()]
        bom_products=self.env['mrp.bom'].search([('product_tmpl_id','=',self.product_ids.id)],limit=1)
        self.write({'bom_ids': bom_products.id})
        if bom_products:
            for bom in bom_products:
                for lines in bom.bom_line_ids:
                    self.write({
                        'material_line_ids': [(0, 0, {
                            'production_id': self.id,
                            'product_id': lines.product_id.id,
                            'required_qty': bom.product_qty * self.quantity,
                            'avail_qty':lines.product_id.qty_available,

                        })]
                    })

    @api.onchange('product_ids')
    def action_validation(self):
        if self.product_ids and not self.bom_ids:
            raise ValidationError('Bom Not Found!!!')
        else:
            if self.quantity<0:
                raise ValidationError('Quantity less than 0 !!!')


    def action_confirm(self):
        if self.bom_ids and self.quantity>0:
            self.write({'state':'confirmed'})
        else:
            raise ValidationError('Quantity must be greater than 0 !!!')

    def action_start_production(self):
        for line in self.material_line_ids:
            if not line.avail_qty:
                self.is_material_available=False

        if self.is_material_available:
            self.write({'state':'in progress'})
        else:
            raise ValidationError('Material Not Available!!!')


    def action_consume(self):
        total_consumed = 0
        total_remaining = 0
        consumed=0
        for line in self.material_line_ids:
            if line.required_qty<=line.avail_qty:
                line.write({
                        'consumed_qty': line.required_qty,
                    })
                line.product_id.qty_available-=line.required_qty
                line.avail_qty=line.product_id.qty_available
                consumed=1
                total_consumed+=line.required_qty
                total_remaining += (line.avail_qty-line.consumed_qty)

            else:
                total_consumed += line.avail_qty
                total_remaining+=0
                line.write({
                    'consumed_qty': line.required_qty-line.avail_qty,
                })
                consumed=0

        self.total_consumeds = total_consumed
        self.remaining_materials=total_remaining
        if consumed == 1:
            self.consumed_all = True

    @api.readonly
    def action_get_production_record(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('manufacturing_order_production_tracking.mrp_production_line_action')
        action['domain'] = [('production_id', '=', self.id)]
        action['context'] = {'default_production_records': self.id}
        return action


    @api.depends('consumed_all')
    def mark_as_done(self):
        self.write({'state': 'done'})
        self.product_ids.qty_available+=self.quantity

    @api.depends('material_line_ids')
    def _compute_production_count(self):
        self.production_count = len(self.material_line_ids)

    def partially_produce(self):
        self.write({'state': 'in progress'})
        minimum = {}
        for line in self.material_line_ids:
            if not minimum:
                minimum[line.product_id] = line.avail_qty
                continue

            current_min_val = min(minimum.values())

            if line.avail_qty < current_min_val:
                minimum = {line.product_id: line.avail_qty}
            elif line.avail_qty == current_min_val:
                minimum[line.product_id] = line.avail_qty
        self.minimum=min(minimum.values())
        minimum=min(minimum.values())
        total_consumed = 0
        total_remaining = 0

        material_lines = []
        for line in self.material_line_ids:

                total_consumed += minimum
                total_remaining += 0
                line.write({
                    'consumed_qty': minimum,
                })
                line.product_id.qty_available -= minimum
                line.avail_qty = line.product_id.qty_available


                material_lines.append((0, 0, {
                        'production_id': line.production_id,
                        'product_id':line.product_id.id,
                       'required_qty': self.quantity-minimum,
                       'avail_qty': line.avail_qty,
                       'consumed_qty':line.consumed_qty
                       }))
        self.total_consumeds = total_consumed
        self.remaining_materials = total_remaining
        self.product_ids.qty_available+=minimum

        mrp_vals = {
            'name': self.name,
            'product_ids': self.product_ids.id,
            'bom_ids': self.bom_ids.id,
            'quantity': self.quantity-minimum,
            'planned_date': self.planned_date,
            'total_consumeds': self.total_consumeds,
            'remaining_materials': self.remaining_materials,
            'state':'in progress',
            'material_line_ids':material_lines,
        }

        self.write({'state': 'done'})
        self.env['mrp.production.ext'].create(mrp_vals)
    def action_get_backorder_record(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('manufacturing_order_production_tracking.mrp_production_action')
        action['domain'] = [('name', '=', self.name),('state','=','in progress')]
        action['context'] = {'default_mrp_production': self.id}

        return action



