from odoo import models, fields, api
from odoo.exceptions import ValidationError


class AcademicProject(models.Model):
    _name = 'academic.project'
    _description = 'Proyecto Académico'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=True, tracking=True)
    description = fields.Text()
    active = fields.Boolean(default=True)

    professor_id = fields.Many2one(
        'res.users',
        string='Profesor',
        required=True,
        tracking=True
    )

    student_ids = fields.Many2many(
        'res.partner',
        'academic_project_student_rel',
        'project_id',
        'student_id',
        string='Estudiantes'
    )

    task_ids = fields.One2many(
        'academic.task',
        'project_id',
        string='Tareas'
    )

    progress = fields.Float(
        string='Progreso (%)',
        compute='_compute_progress',
        store=True
    )

    @api.depends('task_ids.is_done')
    def _compute_progress(self):
        for project in self:
            total = len(project.task_ids)
            done = len(project.task_ids.filtered('is_done'))
            project.progress = (done / total * 100) if total else 0.0

    # 🔒 RESTRICCIÓN 1: progreso siempre válido
    @api.constrains('progress')
    def _check_progress_range(self):
        for project in self:
            if project.progress < 0 or project.progress > 100:
                raise ValidationError(
                    "El progreso del proyecto debe estar entre 0 y 100."
                )
