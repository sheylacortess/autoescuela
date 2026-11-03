from odoo import fields, models


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Alumno de autoescuela'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI')
    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Número de matrícula')

    autoescuela_id = fields.Many2one(
        comodel_name='autoescuela.autoescuela',
        string='Autoescuela',
        ondelete='set null',
    )
    profesor_id = fields.Many2one(
        comodel_name='autoescuela.profesor',
        string='Profesor',
        ondelete='set null',
    )
    examen_ids = fields.One2many(
        comodel_name='autoescuela.examen',
        inverse_name='alumno_id',
        string='Exámenes',
    )