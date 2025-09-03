from odoo import models,fields


class Customer(models.Model):
    _name = 'project_first.customer'
    _description = 'Customer'


    name = fields.Char(string='Name')
    code = fields.Char(string='Code')
    phone = fields.Char(string='Phone')
    mobile = fields.Char(string='Mobile')
    email = fields.Char(string='Email')
    address = fields.Char(string='Address')
