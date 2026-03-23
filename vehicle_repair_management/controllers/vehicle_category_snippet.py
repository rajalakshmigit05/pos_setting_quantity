# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
class WebsiteProduct(http.Controller):
   @http.route('/get_product_categories', auth="public", type='jsonrpc',
               website=True)
   def get_product_category(self):
       public_categs = request.env[
           'vehicle.repair'].sudo().search_read(
           [('active', '=', True)], fields=['veh_model', 'image', 'id','veh_num','vehicle_types','partner_id','company_id'],limit=10
       )
       values = {
           'categories': public_categs,
       }
       return values
