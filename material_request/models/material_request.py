from odoo import api, fields, models, _
from odoo.cli.scaffold import env


class MaterialRequest(models.Model):
    _name = "material.request"
    _description = "Material Request"

    reference = fields.Char(string="Reference", readonly=True, Tracking=True, copy=False,
                       default=lambda self: _('New'))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('reference', _('New')) == _('New'):
                vals['reference'] = self.env['ir.sequence'].next_by_code('repair.repair') or 'New'
        return super().create(vals_list)
    state = fields.Selection(
        selection=[('draft', 'Draft'), ('requested manager', 'Requested Manager'), ('requested head', 'Requested Head'), ('accepted', 'Accepted')],
        string="State",default='draft',copy=False, tracking=True)
    material_records_id=fields.One2many('material.request.line',"material_request",string="Materials")
    buy_method = fields.Selection(
        selection=[('purchase order', 'Purchase Order'), ('internal transfer', 'Internal Transfer')],
        string="Buy Method", tracking=True, store=True,default='purchase order')

    def action_request_manager(self):
        self.write({'state':'requested head'})

    def action_request_head(self):

        if self.buy_method == 'internal transfer':
            self.ensure_one()

            picking_type = self.env['stock.picking.type'].search([('code', '=', 'internal')], limit=1)

            transfer_record = {}

            for record in self.material_records_id:
                keys = (record.source_id.id, record.destination_id.id)
                material_id = record.materials.id

                if keys not in transfer_record:
                    transfer_record[keys] = {}

                if material_id not in transfer_record[keys]:
                    transfer_record[keys][material_id] = {
                        'product_id': material_id,
                        'quantity': record.quantity,
                    }
                else:
                    transfer_record[keys][material_id]['quantity'] += record.quantity
            for (source, dest), products in transfer_record.items():
                move_lines = [(0, 0, vals) for vals in products.values()]
                transfer_vals = {
                    'picking_type_id': picking_type.id,
                    'location_id': source,
                    'location_dest_id': dest,
                    'scheduled_date': fields.Date.today(),
                    'move_line_ids': move_lines,
                }

                self.env['stock.picking'].create(transfer_vals)

        elif self.buy_method == 'purchase order':
            self.ensure_one()

            vendor_records = {}

            for line in self.material_records_id:
                vendor_id = line.vendors.id
                material_id = line.materials.id

                if vendor_id not in vendor_records:
                    vendor_records[vendor_id] = {}

                if material_id not in vendor_records[vendor_id]:
                    vendor_records[vendor_id][material_id] = {
                        'name': line.materials.name,
                        'product_id': material_id,
                        'product_uom_qty': line.quantity,
                        'price_unit': line.materials.standard_price,
                    }
                else:
                    vendor_records[vendor_id][material_id]['product_uom_qty'] += line.quantity
            for vendor_id, products in vendor_records.items():
                purchase_order = self.env['purchase.order'].search([('partner_id', '=', vendor_id),('state', '=', 'draft')], limit=1)
                for vals in products.values():
                    material_id = vals['product_id']
                    quantity = vals['product_uom_qty']

                    p_line = purchase_order.order_line.filtered(lambda l: l.product_id.id == material_id)

                    if p_line:
                        p_line[0].product_qty += quantity
                    else:
                        purchase_order.write({'order_line': [(0, 0, {
                            'product_id': material_id,
                            'product_qty': quantity,
                        })]})

        self.write({'state':'accepted'})

    def action_request(self):
        self.write({'state':'requested manager'})

    def action_reject(self):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'message': 'Request Rejected!!!!',
                'type': 'danger',
                'sticky': False,
            }
        }
