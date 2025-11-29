# -*- coding: utf-8 -*-
# from odoo import http


# class ExcursionesParticipantes(http.Controller):
#     @http.route('/excursiones_participantes/excursiones_participantes', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/excursiones_participantes/excursiones_participantes/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('excursiones_participantes.listing', {
#             'root': '/excursiones_participantes/excursiones_participantes',
#             'objects': http.request.env['excursiones_participantes.excursiones_participantes'].search([]),
#         })

#     @http.route('/excursiones_participantes/excursiones_participantes/objects/<model("excursiones_participantes.excursiones_participantes"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('excursiones_participantes.object', {
#             'object': obj
#         })

