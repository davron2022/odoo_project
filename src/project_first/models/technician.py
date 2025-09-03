from odoo import models,fields


class Technician(models.Model):
    _name = 'project_first.technician'
    _description = 'Project First Technician'

    name = fields.Char('Technician Name', required=True)
    center_id = fields.Many2one('project_first.center', string="Center")
    code = fields.Char('Technician Code', required=True)
    is_active = fields.Boolean('Technician Active', default=True)
    phone_number = fields.Char('Phone Number', required=True)
    email = fields.Char('Email', required=True)
    specialty = fields.Char('Specialty', required=True)
    hire_date = fields.Date('Hire Date', required=True)
