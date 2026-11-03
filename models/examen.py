from odoo import api, fields, models


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Examen de autoescuela'

    name = fields.Char(
        string='Código',
        readonly=True,
        copy=False,
        default='Nuevo',
    )
    fecha = fields.Date(string='Fecha de realización')
    autoescuela_ids = fields.Many2many(
        comodel_name='autoescuela.autoescuela',
        string='Autoescuelas',
    )
    alumno_id = fields.Many2one(
        comodel_name='autoescuela.alumno',
        string='Alumno',
        ondelete='cascade',
    )
    moneda_id = fields.Many2one(
        comodel_name='res.currency',
        string='Moneda',
        default=lambda self: self.env.ref('base.EUR', raise_if_not_found=False),
    )
    precio = fields.Monetary(
        string='Precio del Examen',
        currency_field='moneda_id',
    )
    clases = fields.Integer(string='Número de clases')
    carnet = fields.Char(
        string='Tipo de carnet',
        help='Valores recomendados: AM, A1, A2, A, B, C, D.',
    )
    aprobado = fields.Boolean(string='Aprobado', default=False)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name') or vals.get('name') == 'Nuevo':
                seq = self.env['ir.sequence'].next_by_code('autoescuela.examen')
                vals['name'] = seq or 'Nuevo'
        return super().create(vals_list)