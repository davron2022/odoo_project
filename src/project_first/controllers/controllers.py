# -*- coding: utf-8 -*-
# from odoo import http


# class ProjectFirst(http.Controller):
#     @http.route('/project_first/project_first', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/project_first/project_first/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('project_first.listing', {
#             'root': '/project_first/project_first',
#             'objects': http.request.env['project_first.project_first'].search([]),
#         })

#     @http.route('/project_first/project_first/objects/<model("project_first.project_first"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('project_first.object', {
#             'object': obj
#         })

