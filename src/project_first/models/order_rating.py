from odoo import models,fields


class OrderRating(models.Model):
    _name = 'project_first.order_rating'
    _description = 'Order Rating'


    score = fields.Integer(string='Score', required=True)
    comment = fields.Text(string='Comment')
    rating_date = fields.Date(string='Rating Date')
    center_id = fields.Many2one('project_first.center', string="Center")

