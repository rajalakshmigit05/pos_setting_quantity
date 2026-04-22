from datetime import date, datetime

import txt
from dateutil.rrule import rrule, DAILY

from odoo import api, fields, models, _
import io
import xlsxwriter
from odoo import models
from odoo.exceptions import UserError, ValidationError
import json

from odoo.tools import json_default





class VehicleRepairReporting(models.Model):
    _name = 'vehicle.repair.reporting'
    _description = 'Vehicle Repair Reporting'

    start_date = fields.Date(string="Start Date",store=True)
    end_date = fields.Date(string="End Date",store=True)
    partner_id = fields.Many2many('res.partner', string="Customer",store=True)
    user_id = fields.Many2many('res.users', string='Service Advisor')
    def print_report(self):
        query = """
        select vr.veh_model, vr.veh_num, vr.date_start, vr.delivery_date, 
               vr.state,vr.service_type, 
               vr.estimated_amount, vr.labor_total, p.name as partner_name,
                f.name as model_name,
                up.name as user_name,
                vt.name as vehicle_type
            from
                vehicle_repair AS vr
            left join
                res_partner as p on vr.partner_id = p.id
            left join
                fleet_vehicle_model as f on vr.veh_model = f.id
            left join
                res_users as u on vr.user_id = u.id
            left join
                res_partner as up on u.partner_id = up.id 
            left join
                fleet_vehicle_model_category as vt on vt.id = vr.vehicle_types
            where
                1=1
        """
        params = []
        if self.start_date:
            query += " and vr.date_start = %s"
            params.append(self.start_date)
        if self.end_date:
            query += " and vr.delivery_date = %s"
            params.append(self.end_date)
        if self.partner_id:
            query += " and vr.partner_id IN %s"
            params.append(tuple(self.partner_id.ids))
        if self.user_id:
            query += " and vr.user_id IN %s"
            params.append(tuple(self.user_id.ids))

        self.env.cr.execute(query, tuple(params))
        report_data = self.env.cr.dictfetchall()
        print(report_data)
        if not report_data:
            raise UserError(_("No records found."))

        data = {
            'report_data': report_data,
            'form': self.read()[0],
        }
        return self.env.ref('vehicle_repair_management.vehicle_repair_report_id').report_action(self, data=data)

    def action_print_xlsx(self):
        query = """
                select vr.veh_model, vr.veh_num, vr.date_start, vr.delivery_date, 
                       vr.state,vr.service_type, 
                       vr.estimated_amount, vr.labor_total, p.name as partner_name,
                        f.name as model_name,
                        up.name as user_name,
                        vt.name as vehicle_type
                    from
                        vehicle_repair AS vr
                    left join
                        res_partner as p on vr.partner_id = p.id
                    left join
                        fleet_vehicle_model as f on vr.veh_model = f.id
                    left join
                        res_users as u on vr.user_id = u.id
                    left join
                        res_partner as up on u.partner_id = up.id 
                    left join
                        fleet_vehicle_model_category as vt on vt.id = vr.vehicle_types
                    where
                        1=1
                """
        params = []
        if self.start_date:
            query += " and vr.date_start = %s"
            params.append(self.start_date)
        if self.end_date:
            query += " and vr.delivery_date = %s"
            params.append(self.end_date)
        if self.partner_id:
            query += " and vr.partner_id IN %s"
            params.append(tuple(self.partner_id.ids))
        if self.user_id:
            query += " and vr.user_id IN %s"
            params.append(tuple(self.user_id.ids))

        self.env.cr.execute(query, tuple(params))
        report_datas = self.env.cr.dictfetchall()
        print(report_datas)
        data = {
            'report_datas': report_datas,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'partner_id': self.partner_id.ids,
            'user_id':self.user_id.ids,
        }

        if self.start_date and self.end_date and self.partner_id and self.user_id:
            return {
                'type': 'ir.actions.report',
                'data': {'model': 'vehicle.repair.reporting',
                         'options': json.dumps(data, default=json_default),
                         'output_format': 'xlsx',
                         'report_name': 'Vehicle Repair Report',
                         },
                'report_type': 'xlsx',
            }

    def get_xlsx_report(self, data, response):
        """
        Print the XLSX report
        Returns: None
        """
        query = """
                select vr.veh_model, vr.veh_num, vr.date_start, vr.delivery_date, 
                       vr.state,vr.service_type, 
                       vr.estimated_amount, vr.labor_total, p.name as partner_name,
                        f.name as model_name,
                        up.name as user_name,
                        vt.name as vehicle_type
                    from
                        vehicle_repair AS vr
                    left join
                        res_partner as p on vr.partner_id = p.id
                    left join
                        fleet_vehicle_model as f on vr.veh_model = f.id
                    left join
                        res_users as u on vr.user_id = u.id
                    left join
                        res_partner as up on u.partner_id = up.id 
                    left join
                        fleet_vehicle_model_category as vt on vt.id = vr.vehicle_types
                    where
                        1=1
                """
        params = []
        if self.start_date:
            query += " and vr.date_start = %s"
            params.append(self.start_date)
        if self.end_date:
            query += " and vr.delivery_date = %s"
            params.append(self.end_date)
        if self.partner_id:
            query += " and vr.partner_id IN %s"
            params.append(tuple(self.partner_id.ids))
        if self.user_id:
            query += " and vr.user_id IN %s"
            params.append(tuple(self.user_id.ids))

        self.env.cr.execute(query, tuple(params))
        report_datas = self.env.cr.dictfetchall()
        print(report_datas)

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('report_datas')

        sheet.set_column(1, 1, 15)
        sheet.set_column(2, 2, 15)
        border = workbook.add_format({'border': 1})
        size = workbook.add_format(
            {'font_size': 12, 'bold': True, 'align': 'center'})
        head = workbook.add_format(
            {'bold': True, 'font_size': 30, 'align': 'center'})

        sheet.merge_range('C3:K6', 'Vehicle Repair Report', head)
        sheet.write('C9','Start Date',size)
        sheet.write('C10','End Date',size)



        sheet.write('D9',data['start_date'],size)
        sheet.write('D10',data['end_date'],size)
        # sheet.write('D11',str(data['partner_id']),size)
        # sheet.write('D12',str(data['user_id']),size)
        print(len(data['partner_id']))
        print(len(data['user_id']))
        print(max(len(data['partner_id']),len(data['user_id'])))
        max_len=max(len(data['partner_id']),len(data['user_id']))

        if len(data['partner_id']) > 1:
            sheet.merge_range('B15:B16', 'Vehicle Model', border)
            sheet.merge_range('C15:C16', 'Vehicle Number', border)
            sheet.merge_range('D15:D16', 'Customer', border)
            sheet.merge_range('E15:E16', 'Service Advisors', border)
            sheet.merge_range('F15:F16', 'Start Date', border)
            sheet.merge_range('G15:G16', 'End Date', border)
            sheet.merge_range('H15:H16', 'State', border)
            sheet.merge_range('I15:I16', 'Vehicle Type', border)
            sheet.merge_range('J15:J16', 'Service Type', border)
            sheet.merge_range('K15:K16', 'Estimated Amount', border)
            sheet.merge_range('L15:L16', 'Total Amount', border)

            row = 16
            for line in data['report_datas']:
                sheet.write(row, 1, line.get('model_name'), border)
                sheet.write(row, 2, line.get('veh_num'), border)
                sheet.write(row, 3, line.get('partner_name'), border)
                sheet.write(row, 4, line.get('user_name'), border)
                sheet.write(row, 5, str(line['date_start']), border)
                sheet.write(row, 6, str(line['delivery_date']), border)
                if line.get('state') == 'draft':
                    sheet.write(row, 7, 'Draft', border)
                elif line.get('state') == 'in_progress':
                    sheet.write(row, 7, 'In Progress', border)
                elif line.get('state') == 'ready for delivery':
                    sheet.write(row, 7, 'Ready For Delivery', border)
                elif line.get('state') == 'done':
                    sheet.write(row, 7, 'Done', border)
                elif line.get('state') == 'cancel':
                    sheet.write(row, 7, 'Cancel', border)
                else:
                    sheet.write(row, 7, '', border)
                sheet.write(row, 8, line.get('vehicle_type'), border)
                if line.get('service_type') == 'free':
                    sheet.write(row, 9, 'Free', border)
                elif line.get('service_type') == 'paid':
                    sheet.write(row, 9, 'Paid', border)
                else:
                    sheet.write(row, 9, '', border)
                sheet.write(row, 10, line.get('estimated_amount'), border)
                sheet.write(row, 11, line.get('labor_total'), border)
                row += 1
        else:
            sheet.write('C11','Customer',size)
            sheet.write('C12', 'Service Advisor', size)
            sheet.merge_range('B15:B16', 'Vehicle Model', border)
            sheet.merge_range('C15:C16', 'Vehicle Number', border)
            sheet.merge_range('D15:D16', 'Start Date', border)
            sheet.merge_range('E15:E16', 'End Date', border)
            sheet.merge_range('F15:F16', 'State', border)
            sheet.merge_range('G15:G16', 'Vehicle Type', border)
            sheet.merge_range('H15:H16', 'Service Type', border)
            sheet.merge_range('I15:I16', 'Estimated Amount', border)
            sheet.merge_range('J15:J16', 'Total Amount', border)

            row = 16
            for line in data['report_datas']:
                sheet.write('D11', line.get('partner_name'), size)
                sheet.write('D12', line.get('user_name'), size)

                sheet.write(row, 1, line.get('model_name'), border)
                sheet.write(row, 2, line.get('veh_num'), border)
                sheet.write(row, 3, str(line['date_start']), border)
                sheet.write(row, 4, str(line['delivery_date']), border)
                if line.get('state')=='draft':
                    sheet.write(row, 5,'Draft', border)
                elif line.get('state')=='in_progress':
                    sheet.write(row, 5,'In Progress', border)
                elif line.get('state')=='ready for delivery':
                    sheet.write(row, 5,'Ready For Delivery', border)
                elif line.get('state')=='done':
                    sheet.write(row, 5,'Done', border)
                elif line.get('state')=='cancel':
                    sheet.write(row, 5,'Cancel', border)
                else:
                    sheet.write(row, 5,'', border)
                sheet.write(row, 6, line.get('vehicle_type'), border)
                if line.get('service_type') == 'free':
                    sheet.write(row, 7, 'Free', border)
                elif line.get('service_type') == 'paid':
                    sheet.write(row, 7, 'Paid', border)
                else:
                    sheet.write(row, 7, '', border)
                sheet.write(row, 8, line.get('estimated_amount'), border)
                sheet.write(row, 9, line.get('labor_total'), border)
                row += 1



        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()

