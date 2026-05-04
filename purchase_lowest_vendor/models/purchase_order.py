from odoo import fields, models, api,_
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_confirm(self):
        for record in self:
            vendor_records = {}
            for rec in record.order_line:
                min_price_vendor_id = rec.product_id.seller_ids[0]
                for seller in rec.product_id.seller_ids:
                    print(min_price_vendor_id, "min_price_vendor_id")
                    print(seller.price, "seller.price")
                    if seller.price < min_price_vendor_id.price:
                        min_price_vendor_id = seller


                    vendor_id = min_price_vendor_id.partner_id.id
                    material_id = rec.product_id.id

                    if vendor_id not in vendor_records:
                        vendor_records[vendor_id] = {}

                    if material_id not in vendor_records[vendor_id]:
                        vendor_records[vendor_id][material_id] = {
                            'name': rec.product_id.name,
                            'product_id': material_id,
                            'product_uom_qty': rec.product_qty,
                            'price_unit': rec.product_id.standard_price,
                        }
                    else:
                        vendor_records[vendor_id][material_id]['product_uom_qty'] += rec.product_qty

            print(vendor_records, "vendor_records")
            # for rec in record.order_line:
            #     print(rec.product_id.seller_ids,"rec.product_id")
            #     min_price_vendor_id = rec.product_id.seller_ids[0]
            #     for seller in rec.product_id.seller_ids:
            #         print(min_price_vendor_id,"min_price_vendor_id")
            #         print(seller.price,"seller.price")
            #
            #         if seller.price < min_price_vendor_id.price:
            #             min_price_vendor_id = seller
            #     print(min_price_vendor_id.price,"LLLLLLL")
            #     print(min_price_vendor_id.partner_id.id,"LLLLLLL")
            #
            #     vendor_records = {}
            #
            #     # for line in self.material_records_id:
            #     vendor_id = min_price_vendor_id.partner_id.id
            #     material_id = rec.product_id.id
            #
            #     if vendor_id not in vendor_records:
            #         vendor_records[vendor_id] = {}
            #
            #     if material_id not in vendor_records[vendor_id]:
            #         vendor_records[vendor_id][material_id] = {
            #             'name': rec.product_id.name,
            #             'product_id': material_id,
            #             'product_uom_qty': rec.product_qty,
            #             'price_unit': rec.product_id.standard_price,
            #         }
            #     else:
            #         vendor_records[vendor_id][material_id]['product_uom_qty'] += rec.product_qty
            #     print(vendor_records,"vendor_records......")
            #     for vendor_id, products in vendor_records.items():
            #
            #         for vals in products.values():
            #             material_id = vals['product_id']
            #             quantity = vals['product_uom_qty']
            #             # self.env['purchase.order'].create(
            #             #     {'partner_id': vendor_id,
            #             #      'order_line': [(0, 0, {
            #             #          'product_id': material_id,
            #             #          'product_qty': quantity,
            #             #      })]})
            #             purchase_order = self.env['purchase.order'].search(
            #                 [('partner_id', '=', vendor_id)], limit=1)
            #             p_line = purchase_order.order_line.filtered(lambda l: l.product_id.id == material_id)
            #
            #             if p_line:
            #                 p_line[0].product_qty += quantity
            #             else:
            #                 purchase_order.write({'order_line': [(0, 0, {
            #                     'product_id': material_id,
            #                     'product_qty': quantity,
            #                 })]})
            return super(PurchaseOrder, self).button_confirm()
