from odoo import http
from odoo.http import request

class AcademicProjectsController(http.Controller):

    @http.route('/academic_projects/dashboard', type='json', auth='user')
    def dashboard(self):
        user = request.env.user
        projects = request.env['academic.project'].search([
            ('professor_id', '=', user.id)
        ])
        return {
            'total_projects': len(projects),
            'projects': projects.mapped('name')
        }
