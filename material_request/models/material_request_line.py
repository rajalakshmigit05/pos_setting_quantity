from odoo import api, fields, models, _

class MaterialFields(models.Model):
    _name = "material.request.line"

    materials = fields.Many2one('product.product', string="Materials",store=True)
    vendors = fields.Many2one('res.partner', string="Vendors")
    quantity = fields.Float(string="Quantity")
    buy_method = fields.Selection(
        selection=[('purchase order', 'Purchase Order'), ('internal transfer', 'Internal Transfer')],
        string="Buy Method", tracking=True, store=True,default='purchase order')
    material_request=fields.Many2one('material.request',string="Material Request")
    source_id = fields.Many2one('stock.location', string="Source Location")
    destination_id = fields.Many2one('stock.location', string="Destination Location")


