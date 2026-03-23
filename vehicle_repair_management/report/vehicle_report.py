from odoo import api, models


class VehicleReport(models.AbstractModel):
    _name = 'report.vehicle_repair_management.report_vehicle'
    _description = 'Vehicle Repair Report'

    @api.model
    def _get_report_values(self, docids, data=None):

        return {
            'doc_ids': docids,
            'doc_model': 'vehicle.repair',
            'report_data': data.get('report_data'),
            'form_data': data.get('form'),
        }
