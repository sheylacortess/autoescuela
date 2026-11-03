from odoo import api, fields, models


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Profesor de autoescuela'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI')
    coche = fields.Char(string='Coche')
    matricula = fields.Char(string='Matrícula')

    autoescuela_id = fields.Many2one(
        comodel_name='autoescuela.autoescuela',
        string='Autoescuela',
        ondelete='set null',
    )
    incorporacion = fields.Date(string='Fecha de incorporación')
    antiguedad = fields.Integer(
        string='Antigüedad (años)',
        compute='_compute_antiguedad',
        store=True,
    )
    alumno_ids = fields.One2many(
        comodel_name='autoescuela.alumno',
        inverse_name='profesor_id',
        string='Alumnos',
    )

    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        hoy = fields.Date.today()
        for record in self:
            if record.incorporacion:
                anios = hoy.year - record.incorporacion.year
                if (hoy.month, hoy.day) < (record.incorporacion.month, record.incorporacion.day):
                    anios -= 1
                record.antiguedad = max(anios, 0)
            else:
                record.antiguedad = 0