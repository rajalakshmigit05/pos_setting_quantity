from odoo import models, fields, api,_
from odoo.exceptions import  UserError
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    delivery_remark = fields.Text(string="Delivery Remark",copy=False)
    is_urgent_delivery=fields.Boolean(string="Is Urgent Delivery",copy=False)
    preferred_delivery_time = fields.Selection([
        ('morning', 'Morning'),
        ('afternoon', 'Afternoon'),
        ('evening', 'Evening'),
    ], string='Preferred Delivery Time',copy=False)
    discount_approved=fields.Boolean(string="Discount Approved",default=False,copy=False)
    discount_approved_bys=fields.Many2one(
        'res.users',
        string='User',readonly=True,copy=False,
    )

    def action_preferred_time(self):

        for record in self:
            record.discount_approved_bys=self.env.user
            no_discount=0
            if not record.order_line:
                raise ValidationError(
                    _("order line add!!"))

            for line in record.order_line:
                if line.discount<=0:
                    no_discount=1

                else:
                    record.discount_approved=True
                    message = f'Discount approved by {record.discount_approved_bys.name}'
                    return record.message_post(body=message)

            if no_discount:
                raise UserError(_("Discount Not Added!!"))