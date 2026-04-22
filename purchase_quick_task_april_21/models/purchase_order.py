from odoo import fields, models, api

class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    project_id = fields.Many2one('project.project',string="Linked Project",compute="_compute_linked_project_id",store=True)
    stage_id = fields.Many2one('project.task',string="Stage")
    @api.depends('order_line.product_id')
    def _compute_linked_project_id(self):
        for product in self.order_line.product_id:
            if product.project_id.id:
                self.project_id=product.project_id.id

                break
            else:
                self.project_id=None


    def _action_create_project(self):
        # print(self.stages)
        # price = self.order_line.price_total
        tot_product=0
        for line in self.order_line:
            tot_product += line.product_qty
            if line.product_id.project_id.id:
                product_id=line.product_id.name


        main_task=self.env['project.task'].create({
            'name': f'Purchase Confirmed - {self.name}',
            'stage_id': 2,
            'project_id': self.project_id.id,
            'description':
                           f'Quantity: {tot_product} \n'
                           f'Amount: {self.amount_total} ',
        })
        self.env['project.task'].create({
            'name': f'Purchase Confirmed - {self.name}',
            'project_id': self.project_id.id,
            'parent_id':main_task.id,
        })
        self.message_post(
            body=f"Project tasks created for product:{product_id}",
            message_type='notification',
            subtype_xmlid='mail.mt_note'
        )
        print("Takk")

