from odoo import models, fields, api,_
from odoo.exceptions import ValidationError, RedirectWarning
from odoo.fields import Command
import logging


_logger = logging.getLogger(__name__)


class SaleOrder(models.Model):
    _inherit = "sale.order"

    product_id = fields.Many2many(
        'product.product', string='Allowed Product Templates',store=True,compute='_compute_products')
    allowed_product_id = fields.Many2many(
        'product.product',string='Allowed Product Templates',compute='_compute_allowed_product_id')
    state = fields.Selection(selection_add=[
        ('approve', 'Approve'),('sale',)
    ], string='Status', tracking=True,ondelete={'approve':'cascade'},copy=False)

    states = fields.Selection([
            ('open', 'Open'),
            ('close', 'Close'),
        ], string='Status', compute='_compute_order_status', store=True, tracking=True)
    bool_value = fields.Boolean(string='My Order',default=False)
    quantity_add = fields.Float(string='Quantity', store=True)

    def allowed_product_id(self):
        for rec in self:
            rec.bool_value=True
            order_line_products=[]
            for products in rec.order_line.product_id:
                order_line_products.append(products)
            if rec.quantity_add>0:
                for product in rec.product_id:
                    line = rec.order_line.filtered(lambda l: l.product_id == product)
                    if line:
                        new_qty = line.product_uom_qty + rec.quantity_add
                        line.write({'product_uom_qty': new_qty})
                    else:
                        rec.write({
                            'order_line': [(0, 0, {
                                'product_id': product.id,
                                'product_uom_qty': rec.quantity_add,
                            })]
                        })
            else:
                raise ValidationError(
                    _("Quantity should be greater than 0!!"))

            rec.product_id = [Command.clear()]
            rec.quantity_add= 0.0

            return rec.bool_value

    def clear_order_lines(self):
        for rec in self:
            l = []
            for p in rec.order_line.product_id:
                l.append(p)
            if rec.quantity_add>0:
                for i in rec.allowed_product_id:
                    line = rec.order_line.filtered(lambda l: l.product_id == i and l.product_uom_qty == rec.quantity_add)
                    if line:
                        line.unlink()


    @api.depends('order_line.product_uom_qty', 'order_line.qty_delivered',)
    def _compute_order_status(self):
        for rec in self:
            if not rec.order_line:
                rec.states = 'open'
                continue

            pending = rec.order_line.filtered(
                lambda l: l.product_uom_qty != l.qty_delivered
            )

            if pending:
                rec.states = 'open'
            else:
                rec.states = 'close'

    @api.depends('partner_id.allowed_product_id')
    def _compute_products(self):
        for order in self:
            if order.partner_id.allowed_product_id:
                order.product_id = [Command.set(order.partner_id.allowed_product_id.ids)]
            else:
                order.product_id = [Command.clear()]

    @api.depends('partner_id.allowed_product_id')
    def _compute_allowed_product_id(self):
        for order in self:
            if order.partner_id and order.partner_id.allowed_product_id:
                template_ids = order.partner_id.allowed_product_id.mapped('product_tmpl_id').ids
                order.allowed_product_id = [Command.set(template_ids)]
            else:
                temp_all=self.env['product.product'].search([]).ids
                order.allowed_product_id = [Command.set(temp_all)]

    @api.onchange('state')
    def action_validation(self):
        for rec in self:
            if rec.state == 'approve':
                raise ValidationError(
                    _("Order line count should be less than Count value"))