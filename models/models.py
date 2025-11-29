# -*- coding: utf-8 -*-
from odoo import models, fields, api, exceptions
from datetime import date
from dateutil.relativedelta import relativedelta

# ----------------------------
# FUNCION VALIDAR DNI
# ----------------------------
def validar_dni(dni):
    dni = dni.upper().strip()
    if len(dni) != 9:
        return False
    LETRAS_DNI = 'TRWAGMYFPDXBNJZSQVHLCKE'
    cuerpo = dni[:-1]
    letra_introducida = dni[-1]
    if cuerpo[0] in 'XYZ':
        mapeo_nie = {'X': '0', 'Y': '1', 'Z': '2'}
        cuerpo = mapeo_nie[cuerpo[0]] + cuerpo[1:]
    if not cuerpo.isdigit() or len(cuerpo) != 8:
        return False
    numero = int(cuerpo)
    letra_calculada = LETRAS_DNI[numero % 23]
    return letra_introducida == letra_calculada

# ----------------------------
# MODELO ALUMNO
# ----------------------------
class Alumno(models.Model):
    _name = 'excursiones_participantes.alumno'
    _description = 'Alumno participante en excursiones'
    _rec_name = 'nombre_alumno'

    dni_alumno = fields.Char(string='DNI')
    nombre_alumno = fields.Char(string='Nombre del alumno', required=True)
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento', required=True)
    curso = fields.Selection([
        ('ESO1', '1ª ESO'),
        ('ESO2', '2ª ESO'),
        ('ESO3', '3ª ESO'),
        ('ESO4', '4ª ESO'),
        ('Bach1', '1ª Bachillerato'),
        ('Bach2', '2ª Bachillerato')
    ], string='Curso', required=True)
    direccion = fields.Char(string='Dirección')
    
    edad = fields.Integer(string='Edad', compute='_compute_edad', store=True)

    ids_excursion = fields.Many2many('excursiones.excursion', string='Excursiones')
    ids_autorizacion = fields.One2many(
        'excursiones_participantes.autorizacion', 'id_alumno', string='Autorizaciones'
    )

    @api.depends('fecha_nacimiento')
    def _compute_edad(self):
        for alumno in self:
            if alumno.fecha_nacimiento:
                alumno.edad = relativedelta(date.today(), alumno.fecha_nacimiento).years

    @api.constrains('dni_alumno')
    def _check_dni_alumno(self):
        for alumno in self:
            if alumno.dni_alumno and not validar_dni(alumno.dni_alumno):
                raise exceptions.ValidationError("El DNI introducido no es correcto.")

# ----------------------------
# MODELO AUTORIZACION
# ----------------------------
class Autorizacion(models.Model):
    _name = 'excursiones_participantes.autorizacion'
    _description = 'Autorización de alumnos para excursiones'
    _rec_name = 'id_excursion'

    id_excursion = fields.Many2one(
        'excursiones.excursion', string='Excursión', required=True
    )
    id_alumno = fields.Many2one(
        'excursiones_participantes.alumno', string='Alumno', required=True
    )
    fecha_autorizacion = fields.Date(string='Fecha de autorización', default=fields.Date.today)
    estado = fields.Selection([
        ('pendiente','Pendiente'),
        ('autorizado','Autorizado'),
        ('denegado','Denegado')
    ], string='Estado', default='pendiente', required=True)
    observaciones = fields.Text(string='Observaciones')