from odoo import  fields,models,api,_


class WhatsappSendMessage(models.TransientModel):
   """This model is used for sending WhatsApp messages through Odoo."""

   _name = 'whatsapp.send.message'
   _description = "Whatsapp Wizard"

   user_id = fields.Many2one('res.partner', string="Recipient")
   mobile = fields.Char(related='user_id.mobile', required=True)
   message = fields.Text(string="message", required=True)


class ModelWizard(models.TransientModel):
    _name = 'project.pdf.report'
    _description = 'display printed information'

    info = fields.Char()

    def print_report(self):
        print(self.env.context)
        data = {
            'model_id': self.id,
            'form': self.env.context
        }

        return self.env.ref('product_management.action_report_Pdf').report_action(None, data=data)




# =========================================================================

class Customer(models.Model):
    _name = 'customer.customer'

    name=fields.Char()

class ProductTagTesting(models.Model):
    _inherit = 'product.tag'

    extra = fields.Many2many('res.partner')



class MyProduct(models.Model):
    _inherit = 'product.template'


    product_brand = fields.Char()
    product_master_type = fields.Selection([('',''),('branded','branded'),('single','single')])


    @api.onchange('product_brand')
    def _onchange_product_master_type(self):

        if self.product_brand:
            print('if')
            self.product_master_type = 'branded'
        else:
            print('else')
            self.product_master_type = 'single'



class MySaleOrder(models.Model):
    _inherit = 'sale.order'

    product_brand= fields.Char()

    @api.onchange('order_line')
    def _onchange_brand_to_order_line(self):
        for record in self.order_line:
            if record.product_brand:
                self.product_brand = record.product_brand
            elif record.product_brand == False:
                self.product_brand = False




class MySaleOrder(models.Model):

    _inherit = 'sale.order.line'

    product_brand= fields.Char(related='product_id.product_brand')
    product_template_domain = fields.Binary(default=[])


    @api.onchange('product_template_id')
    def _onchange_product_template_id(self):
            if self.order_partner_id.prime_customer:
                self.product_template_domain = ['|',('product_brand', '!=', False),('product_brand', '=', False)]
            else:
                self.product_template_domain = [('product_brand', '=', False)]


class MyCustomer(models.Model):
    _inherit = 'res.partner'

    prime_customer =fields.Boolean()

    def action_send_msg(self):
        """This function is called when the user clicks the
         'Send WhatsApp Message' button on a partner's form view. It opens a
          new wizard to compose and send a WhatsApp message."""
        return {'type': 'ir.actions.act_window',
                'name': _('Whatsapp Message'),
                'res_model': 'whatsapp.send.message',
                'target': 'new',
                'view_mode': 'form',
                'view_type': 'form',
                'context': {'default_user_id': self.id}, }




