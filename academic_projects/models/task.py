from odoo import models, fields, api
from odoo.exceptions import ValidationError


class AcademicTask(models.Model):
    _name = 'academic.task'
    _description = 'Tarea Académica'

    name = fields.Char(required=True)
    description = fields.Text()

    project_id = fields.Many2one(
        'academic.project',
        required=True,
        ondelete='cascade'
    )

    student_id = fields.Many2one(
        'res.partner',
        string='Estudiante'
    )

    deadline = fields.Datetime()
    is_done = fields.Boolean(string='Completada')
    grade = fields.Float(string='Calificación')

    # 🔒 RESTRICCIÓN 2: no hay nota si no está completada
    @api.constrains('is_done', 'grade')
    def _check_grade_only_if_done(self):
        for task in self:
            if task.grade and not task.is_done:
                raise ValidationError(
                    "No se puede asignar una calificación a una tarea no completada."
                )

    # 🔒 RESTRICCIÓN 3: el estudiante debe pertenecer al proyecto
    @api.constrains('student_id', 'project_id')
    def _check_student_in_project(self):
        for task in self:
            if (
                task.student_id
                and task.project_id
                and task.student_id not in task.project_id.student_ids
            ):
                raise ValidationError(
                    "El estudiante asignado debe formar parte del proyecto."
                )
