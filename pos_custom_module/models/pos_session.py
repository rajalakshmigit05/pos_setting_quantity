from odoo import models, fields, api,_


class PosSession(models.Model):
    _inherit = 'pos.session'

    # def _loader_params_pos_config(self):
    #     res = super()._loader_params_pos_config()
    #     res['search_params']['fields'].append('discount_limit')
    #     return res

    # order_ids.lines.discount

    # @api.model
    # def _load_pos_data_fields(self, config_id):
    #     for rec in self:
    #         tot_discount=sum(rec.order_ids.lines.discount)
    #         print(tot_discount)
    #         fields_list = super()._load_pos_data_fields(config_id)
    #         fields_list.append(tot_discount)
    #         # discount_limit = 10000
    #         # fields_list.append('config_id')
    #         return fields_list




