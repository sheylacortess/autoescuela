from odoo import fields, models


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'

    name = fields.Char(string='Nombre', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Teléfono de contacto')

    # Relaciones inversas (se enlazan con autoescuela_id en cada modelo hijo)
    profesor_ids = fields.One2many(
        comodel_name='autoescuela.profesor',
        inverse_name='autoescuela_id',
        string='Profesores',
    )
    alumno_ids = fields.One2many(
        comodel_name='autoescuela.alumno',
        inverse_name='autoescuela_id',
        string='Alumnos',
    )
    examen_ids = fields.Many2many(
        comodel_name='autoescuela.examen',
        string='Exámenes',
    )