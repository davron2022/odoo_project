from odoo import models,fields


class Order(models.Model):
    _name = 'project_first.order'
    _description = 'Order'

    name = fields.Char(string='Name')
    description = fields.Char(string='Description')
    discount_amount = fields.Float(string='Discount Amount')
    center_id = fields.Many2one('project_first.center', string="Center")
    state = fields.Selection(
        [('draft', 'Draft'),
         ('received', 'Received'),
         ('diagnosed', 'Diagnosed'),
         ('in_progress', 'In_progress'),
         ('done', 'Done'),]
    )