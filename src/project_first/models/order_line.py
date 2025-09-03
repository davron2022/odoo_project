from odoo import models,fields


class OrderLine(models.Model):
    _name = 'project_first.order_line'
    _description = 'Order Line'

    name = fields.Char(string='Order Name')
    description = fields.Char(string='Description')
    note = fields.Char(string='Note')


