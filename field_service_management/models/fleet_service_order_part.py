from odoo import api, fields, models, _

class FleetServiceOrderPart(models.Model):

    _name = 'fleet.service.order.part'

    order_id=fields.Many2one('fleet.service.order',string="Order")

    product_id=fields.Many2one('product.product',string="Product")
    quantity=fields.Float(string="Quantity")
    unit_price=fields.Float(related='product_id.standard_price',string="Unit Price",readonly=False)
