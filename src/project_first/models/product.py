from odoo import models,fields


class Product(models.Model):
    _name = "project_first.product"   # endi service bilan
    _description = 'Product Model'


    name = fields.Char('Product Name', required=True)
    price = fields.Float('Product Price', digits=(16, 2))
    description = fields.Text('Product Description')


