from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

class TestModel(models.Model):
    _name = 'test.model'

    source_document = fields.Reference(selection=[('sale.order', 'Sale Order'),
                                                  ('purchase.order', 'Purchase Order'),
                                                  ('account.move', 'Invoice')],
                                       string="Source Document")
