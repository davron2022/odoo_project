from odoo import models,fields


class District(models.Model):
    _name = 'project_first.district'
    _description = 'Project First District'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    is_active = fields.Boolean(string='Active', default=True)
    population = fields.Integer(string='Population', required=True)
    area = fields.Float(string='Area', required=True)
    latitude = fields.Float(string='Latitude', required=True)
    longitude = fields.Float(string='Longitude', required=True)
