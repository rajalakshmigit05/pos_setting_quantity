from odoo import models, fields, api


class CustomModuleModel(models.Model):
    _name = 'custom.module.model'
    _description = 'Custom Module Model'

    # ... other fields for your custom model ...
    name = fields.Char(string='Reference', required=True)
    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    product_id = fields.Many2one('product.product', string='Product')
    quantity = fields.Float(string='Quantity', default=1.0)
    price_unit = fields.Float(string='Unit Price')

    def create_custom_invoice(self):
        """
        Creates an invoice from the current record's data.
        """
        self.ensure_one()
        invoice_vals = {
            'move_type': 'out_invoice',  # Specifies it as a customer invoice
            'partner_id': self.partner_id.id,
            'invoice_date': fields.Date.today(),
            'currency_id': self.env.company.currency_id.id,
            'journal_id': self.env['account.journal'].search([('type', '=', 'sale')], limit=1).id,
            'invoice_line_ids': [
                (0, 0, {
                    'name': self.product_id.name,
                    'product_id': self.product_id.id,
                    'quantity': self.quantity,
                    'price_unit': self.price_unit,
                    # Add tax logic here if needed
                }),
            ],
        }

        new_invoice = self.env['account.move'].create(invoice_vals)

        # Return an action to open the newly created invoice's form view
        return {
            'name': 'Created Invoice',
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': new_invoice.id,
            'view_mode': 'form',
            'target': 'current',
        }

