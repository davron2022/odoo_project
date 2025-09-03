from odoo import models,fields


class Part(models.Model):
    _name = 'project_first.part'
    _description = 'Part Model'


    name = fields.Char(string='Part Name')
    code = fields.Char(string='Part Code')
    is_active = fields.Boolean(string='Is Active',default=True)
    description = fields.Char(string='Description')


