from datetime import date,datetime, timedelta

from dateutil.relativedelta import relativedelta

from odoo.cli.scaffold import template
from odoo.exceptions import UserError
from odoo.tools import date_utils
from odoo import api, fields, models, _
from odoo.exceptions import AccessError

class vehicle_repair(models.Model):
    _name = 'vehicle.repair'
    _description = 'Vehicle Repair'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'veh_model'


    number=fields.Char(string="Reference", readonly=True, Tracking = True,copy=False,
                       default=lambda self: _('New'))

    @api.model_create_multi
    def create(self, vals_list):
        """ Create a sequence for the student model """
        for vals in vals_list:
            if vals.get('number', _('New')) == _('New'):
                vals['number'] = self.env['ir.sequence'].next_by_code('repair.repair') or 'New'
        return super().create(vals_list)

    partner_id = fields.Many2one(comodel_name='res.partner', string='Customer',store=True)
    user_id=fields.Many2one('res.users', string='Service Advisor',store=True)
    vehicle_types=fields.Many2one('fleet.vehicle.model.category',string='Vehicle Type',required=True)
    veh_model=fields.Many2one(comodel_name='fleet.vehicle.model',string='Vehicle Model',domain="[('category_id','=',vehicle_types)]",required=True,store=True)
    veh_num=fields.Char(copy=False,string='Vehicle Number',store=True)
    date_start = fields.Date(string='Start Date',
                             default=date_utils.add(date.today()))
    today_date=fields.Date(string='Today Date', default=date_utils.add(date.today()))
    tomorrow=fields.Date(string='Tomorrow Date', default=date.today() + timedelta(days=1))
    image = fields.Binary(string='Attachment')
    image_name = fields.Char(string='Attachment Filename')
    mobile=fields.Char(related="partner_id.phone",string="Mobile",readonly=False)
    duration_days = fields.Integer(string='Duration (Days)')
    delivery_date = fields.Date(string="Delivery Date" ,compute='_compute_end_date',store=True)
    service_type = fields.Selection([
        ('free', 'Free'),('paid', 'Paid')
    ],store=True)
    estimated_amount=fields.Float(string='Estimated Amount',default=0.0)
    state = fields.Selection(selection=[
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('ready for delivery','Ready for Delivery'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')

    ], string='Status',default='draft', tracking=True)

    customer_complaint=fields.Char(string="Complaint")
    company_id = fields.Many2one('res.company', compute='_compute_company_id',
                                     store=True, default=lambda self: self.env.company, tracking=True)
    repair_tags=fields.Many2one(comodel_name='vehicle.repair.tag',string='Service Tags')
    l_id=fields.One2many('vehicle.repair.parts','r_id',string='Orders')
    line_id = fields.One2many('vehicle.repair.labor', 'repair_id',string='Order')
    active=fields.Boolean(compute='_compute_active',store=True)
    labor_total=fields.Float(string='Labor Total',compute='_compute_labor_total',store=True,default=0.0)

    @api.depends('l_id.sub_totals','line_id.sub_total')
    def _compute_labor_total(self):
        for record in self:
            tot=record.l_id.sub_totals+record.line_id.sub_total
            record.labor_total = float(tot)
            print(record.labor_total)
            return record.labor_total

    print(date.today() - timedelta(days=30))

    @api.depends('partner_id.active','state')
    def _compute_active(self):
        for record in self:
            if record.partner_id.active == False or record.state == 'cancel' or record.date_start < (date.today() - timedelta(days=30)):
                record.active = False
            else:
                record.active = True
            return record.active
    cost_email=fields.Float(compute='_compute_cost_email',string='Cost Email')
    def create_new_invoice(self):
        invoice_lines = []
        for order in self:
            for line in order.line_id:
                invoice_lines.append((0, 0, {
                    'quantity': line.hours_spent,
                    'name': line.details +' '+ line.employee.name,
                    'price_unit':line.hourly_wage,
                    'price_subtotal':line.sub_total,
                }))
            for line in order.l_id:
                invoice_lines.append((0, 0, {
                    'product_id':line.product.id,
                    'quantity': line.quantity,
                    'price_unit':line.unit_price,
                    'price_subtotal':line.sub_totals,
                }))

        invoice_vals = {
            'partner_id': self.partner_id.id,
            'move_type': 'out_invoice',
            'invoice_date': fields.Date.today(),
            'date': fields.Date.today(),
            'currency_id': self.env.user.company_id.currency_id.id,
            'invoice_line_ids': invoice_lines,
            'detail_ids':self.number
        }

        new_invoice = self.env['account.move'].create(invoice_vals)

        for record in self:
            record.write({'state': 'ready for delivery'})
        template = self.env.ref('vehicle_repair_management.email_template')
        template.send_mail(self.id, force_send=True)
        return {
            'name': 'Created Invoice',
            'view_mode': 'form',
            'res_model': 'account.move',
            'res_id': new_invoice.id,
            'type': 'ir.actions.act_window',
            'target': 'current',
        }
    invoice_wid=fields.Many2one('account.move',string='Invoice')
    paid_wid = fields.Boolean(compute='_compute_paid_wid', store=True)
    s_id = fields.Many2one(comodel_name='sale.order', string='Sale Order')

    s_count = fields.Integer(compute='compute_sale_count', store=True, string='Sale Count')
    tot_sale=fields.Float(string='Total Purchased')
    product_temp=fields.Many2one(comodel_name='product.template',string='Product Temp')
    # def archive_product(self):
    #     for record in self:
    #         record.action_in_progress()
    # def action_archive(self):
    #     # records = self.filtered('active')
    #     super().archive_action()
        # We deactivate product templates which are active with no active variants.
        # records.product_tmpl_id.filtered(
        #     lambda product_tmpl: product_tmpl.active and not product_tmpl.product_variant_ids
        # ).action_archive()

    def archive_action(self):
        for record in self:
            record.write({'state': 'in_progress'})
            sale_ids = record.s_id.partner_id.sale_order_ids
            six_months = fields.Datetime.now() - relativedelta(days=90)
            sale_orders=self.env['sale.order'].search([('state','=','sale'),('date_order','>',six_months)])
            products=self.env['product.product'].search([])

            for product in products:
                if product not in sale_orders.order_line.product_id:
                    product.write({'active': False})
    def action_in_progress(self):
        for record in self:
            record.write({'state': 'in_progress'})
            sale_ids = record.s_id.partner_id.sale_order_ids
            six_months = fields.Datetime.now() - relativedelta(days=90)
            sale_orders=self.env['sale.order'].search([('state','=','sale'),('date_order','>',six_months)])
            products=self.env['product.product'].search([])

            for product in products:
                if product not in sale_orders.order_line.product_id:
                    product.write({'active': False})


            # l=[]
            #
            # for i in sale_orders:
            #
            #     l.append(i.order_line.product_id)
            # print(set(l))
            # print(products,"GGGGGG")
            # # print(sale_orders.)
            # print(record.s_id.partner_id.sale_order_count)
            # print(sum(record.s_id.partner_id.sale_order_ids.mapped('amount_total')))
            # product_ids = sale_ids.order_line.product_id
            # print(product_ids)
            # prod_qty = {}
            # for product in product_ids:
            #     total = 0
            #     for line in sale_ids.order_line.filtered(lambda l: l.product_id == product or l.name == '001'): #100 -> 10
            #         if line.product_id.id == product.id:
            #             total += line.product_uom_qty
            #         elif line.name == '001':
            #             print("001")
            #
            #     prod_qty[product.name] = total
            # print(prod_qty)
            #
            # product_tot = {}
            # for product in product_ids:
            #     product_tot[product.name] = sum(sale_ids.order_line.filtered(lambda l: l.product_id == product).mapped('product_uom_qty'))
            #
            # print(product_tot)



    def compute_sale_count(self):
        for record in self:
            print(self.s_id.name,"Sale Order")

            total_s = self.env['sale.order'].search([('name','=',self.s_id.name)])
            record.s_count = self.env['sale.order'].search_count([('partner_id', '=',total_s.partner_id)])
            print(record.s_count,"Sale Count")

            totals = self.env['sale.order'].search([('partner_id', '=',total_s.partner_id)])
            records_sum = sum(totals.mapped('amount_total'))
            record.tot_sale = records_sum
            print(record.tot_sale)

            product_history = self.env['sale.order.line'].read_group(
                domain=[
                    ('order_partner_id', '=', total_s.partner_id),('state', 'in', ['sale', 'done'])],
                fields=['product_id', 'product_uom_qty:sum'],
                groupby=['product_id']
            )


            for line in product_history:
                product_name = line['product_id'][1]
                total_qty = line['product_uom_qty']
                print(f" {product_name} Product , {total_qty} Total Quantity ")

            top_product = self.env['sale.order.line'].read_group(
                domain=[
                    ('order_partner_id', '=', total_s.partner_id),('state', 'in', ['sale', 'done'])],
                fields=['product_id', 'product_uom_qty:sum'],
                groupby=['product_id'],
                orderby='product_uom_qty desc',
                limit=1
            )

            if top_product:
                top_prod = top_product[0]
                product_name = top_prod['product_id'][1]
                total_qty = top_prod['product_uom_qty']

                print(f" {product_name}  Top Product ,{total_qty}  Quantity")

            least_product = self.env['sale.order.line'].read_group(
                domain=[
                    ('order_partner_id', '=', total_s.partner_id), ('state', 'in', ['sale', 'done'])],
                fields=['product_id', 'product_uom_qty:sum'],
                groupby=['product_id'],
                orderby='product_uom_qty asc',
                limit=1
            )
            if least_product:
                least_prod = least_product[0]
                product_name = least_prod['product_id'][1]
                total_qty = least_prod['product_uom_qty']

            print(f" {product_name}  least Product ,{total_qty}  Quantity")
            start_of_month = date.today().replace(day=1)
            total_monthly_sale = self.env['sale.order'].search([('date_order', '>=', start_of_month)])
            sum_monthly = sum(total_monthly_sale.mapped('amount_total'))


            return record.s_count

    @api.depends('s_id')
    def compute_tot_purchased(self):
        for record in self:
            total = self.env['sale.order'].search([])
            records_sum=sum(total.mapped('amount_total'))
            for record in self:
                record.tot_purchased = records_sum
                print(record.tot_purchased)
                return record.tot_purchased


    def action_ready(self):
        for record in self:
            record.write({'state': 'ready for delivery'})
        template = self.env.ref('vehicle_repair_management.email_template')
        template.send_mail(self.id, force_send=True)

    def action_done(self):
        for record in self:
            record.write({'state': 'done'})
    def action_send_email(self):
        template = self.env.ref('vehicle_repair_management.email_template')
        template.send_mail(self.id,force_send=True)
    def _compute_cost_email(self):
        all_records = self.env['account.move'].search([('detail_ids', '=', self.number)])
        for record in self:
            record.cost_email=all_records.amount_total
            return record.cost_email
    def _compute_paid_wid(self):
        all_records = self.env['account.move'].search([('detail_ids', '=', self.number)])
        if (all_records.payment_state == 'paid'):
            print("TRUEEEEEEEEEEEEEEEEEEEEEE")
            for record in self:
                record.paid_wid = True
                return record.paid_wid

    _unique_veh_num = models.Constraint(
        'UNIQUE(veh_num, date_start,partner_id)',
        'This vehical is already enrolled !'
    )

    @api.depends('date_start','duration_days')
    def _compute_end_date(self):
        for record in self:
            if record.date_start:
                record.delivery_date = date_utils.add(record.date_start, days=record.duration_days)
            else:
                record.delivery_date = False

    @api.onchange('vehicle_types')
    def _onchange_vehicle_types(self):
        if not self.vehicle_types:
            self.veh_model=False


    @api.readonly
    def action_view_invoice(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('account.action_move_out_invoice_type')
        domain=['|', ('partner_id', '=', self.id), ('detail_ids', '=', self.number)]
        context = {
            'move_type': 'out_invoice',
        }
        action['context'] = context
        action['domain'] = domain
        return action

    def action_view_record(self):
        self.ensure_one()

        return {
            'type': 'ir.actions.act_window',
            'name': 'Record Details',
            'res_model': 'vehicle.repair',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def unlink(self):
        for record in self:
            if not self.env.user.has_group('vehicle_repair_management.group_repair_manager'):
                raise AccessError(_("You are not allowed to delete this record. Only managers can."))
        return super(vehicle_repair, self).unlink()



