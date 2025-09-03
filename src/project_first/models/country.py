from odoo import models,fields


class Country(models.Model):
    _name = 'project_first.country'
    _description = 'Country Model'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    phone_code = fields.Char(string='Phone Code', required=True)
    is_active = fields.Boolean(string='Active', default=False)
