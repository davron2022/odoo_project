from odoo import models,fields



class Payment(models.Model):
    _name = 'project_first.payment'
    _description = 'Payment'


    name = fields.Char(string='Name')
    payment_date = fields.Date(string='Payment Date')
    center_id = fields.Many2one('project_first.center', string="Center")
    amount = fields.Float(string='Amount')
    note = fields.Char(string='Note')
    state = fields.Selection(
        selection=[('draft', 'Draft'), ('confirmed', 'Confirmed'),('cancelled', 'Cancelled')],
        default='draft',
    )
    method = fields.Selection(
        selection=[
            ('cash', 'Cash'),
            ('card', 'Card'),
            ('bank', 'Bank'),
        ],
        default='cash',
    )

