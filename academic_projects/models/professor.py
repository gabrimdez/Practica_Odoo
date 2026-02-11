from odoo import models, fields

class AcademicProfessor(models.Model):
    _inherit = 'res.users'

    project_ids = fields.One2many(
        'academic.project',
        'professor_id',
        string='Proyectos Dirigidos'
    )
