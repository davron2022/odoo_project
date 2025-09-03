from odoo import models, fields,api


class Center(models.Model):
    _name = "project_first.center"
    _description = 'Center Model'


    name = fields.Char(string="Center Name", required=True)
    country_id = fields.Many2one('project_first.country', string="Country")
    state_id = fields.Many2one('project_first.state', string="State")
    district_id = fields.Many2one('project_first.district', string="District")
    order_ids = fields.One2many('project_first.order', 'center_id', string="Orders")
    payment_ids = fields.One2many('project_first.payment', 'center_id', string="Payments")
    rating_ids = fields.One2many('project_first.order_rating', 'center_id', string="Ratings")
    technician_ids = fields.One2many('project_first.technician', 'center_id', string="Technicians")
    code = fields.Char(string="Center Code", required=True)
    is_active = fields.Boolean(string="Center Active", default=True)
    address = fields.Char(string="Center Address", required=True)
    latitude = fields.Float(string="Center Latitude", required=True)
    longitude = fields.Float(string="Center Longitude", required=True)
    phone = fields.Char(string="Center Phone", required=True)
    email = fields.Char(string="Center Email", required=True)
    manager_name = fields.Char(string="Center Manager Name", required=True)
    capacity_per_day= fields.Float(string="Center Capacity per Day")
    technician_count = fields.Integer(
        string="Technician Count",
        compute="_compute_technician_count",
        store=True
    )

    @api.depends("technician_ids")
    def _compute_technician_count(self):
        for center in self:
            center.technician_count = len(center.technician_ids)

    active_order_ids = fields.One2many(
        "project_first.order",
        compute="_compute_active_order_ids",
        string="Active Orders"
    )

    @api.depends("order_ids.state")  # state o‘zgarsa qayta hisoblanadi
    def _compute_active_order_ids(self):
        for center in self:
            center.active_order_ids = center.order_ids.filtered(
                lambda o: o.state == "received"
            )
