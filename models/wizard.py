 # -*- coding: utf-8 -*-
from odoo import models, fields

class FindCourseWizard(models.TransientModel):  # Class Structure
    _name = "find.course.wizard"
    _description = "find course wizard"

    customer_ids = fields.Many2many('res.partner', string="Customers")
    product_ids = fields.Many2many('product.product', string="Products")

    def print_pdf(self):
        data = {
            'customer_ids': self.customer_ids.ids,
            'product_ids': self.product_ids.ids,
        }

        print('from button',data)
        return self.env.ref('product_management.action_report_pdf_wizard').report_action(self, data=data)
#__________________________________________________________________________
    # models/report_wizard.py
    # from odoo import models, fields
    #
    # class ReportWizard(models.TransientModel):
    #     _name = 'report.wizard'
    #     _description = 'Custom Product-Customer Report'
    #
    #     customer_ids = fields.Many2many('res.partner', string="Customers")
    #     product_ids = fields.Many2many('product.product', string="Products")
    #
    #     def print_pdf(self):
    #         data = {
    #             'customer_ids': self.customer_ids.ids,
    #             'product_ids': self.product_ids.ids,
    #         }
    #         return self.env.ref('your_module.action_report_pdf_wizard').report_action(self, data=data)

    # models/report_pdf.py

    class ReportPdfWizard(models.AbstractModel):
        _name = 'report.product_management.report_template_pdf'
        _description = 'PDF Report with M2M filters'

        def _get_report_values(self, docids, data=None):
            print('abstract')
            customer_ids = data.get('customer_ids', [])
            product_ids = data.get('product_ids', [])
            print('custo',customer_ids)
            print('pro',product_ids)

            # Prevent empty query
            # if not customer_ids or not product_ids:
            #     return {
            #         'doc_ids': docids,
            #         'doc_model': 'report.wizard',
            #         'records': [],
            #     }

            # query = """
            #     SELECT so.name AS order_name, rp.name AS customer, pp.name AS product, sol.product_uom_qty AS quantity
            #     FROM sale_order_line sol
            #     JOIN sale_order so ON sol.order_id = so.id
            #     JOIN res_partner rp ON so.partner_id = rp.id
            #     JOIN product_product pp ON sol.product_id = pp.id
            #     WHERE rp.id = ANY(%s) AND pp.id = ANY(%s)
            #     ORDER BY so.name
            # """
            # self.env.cr.execute(query, (customer_ids, product_ids))
            # result = self.env.cr.dictfetchall()
            #
            #



            self.env.cr.execute("SELECT id, name as customer  FROM res_partner")
            result = self.env.cr.dictfetchall()
            print('result',result)

            return {
                'doc_ids': docids,
                'doc_model': 'report.wizard',
                'data': data,
                'records': result,
            }

