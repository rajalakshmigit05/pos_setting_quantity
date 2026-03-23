from odoo import http
from odoo.http import request
class PurchaseOrderController(http.Controller):
    @http.route('/purchaseorders/<int:order_id>', type="http", auth="public", website=True)
    def display_purchase_orders(self,order_id=None,**kwargs):
        public_categs = request.env[
            'vehicle.repair'].sudo().browse(order_id)

        values = {
            'records': public_categs,
        }
        return request.render("vehicle_repair_management.vehicle_repair_web", values)
