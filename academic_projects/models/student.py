from odoo import models, fields

class AcademicStudent(models.Model):
    _inherit = 'res.partner'

    project_ids = fields.Many2many(
        'academic.project',
        'academic_project_student_rel',
        'student_id',
        'project_id',
        string='Proyectos Académicos'
    )
