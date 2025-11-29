## Gestion de Participantes y Autorizaciones

Este modulo permite administrar los alumnos participantes en excursiones y sus autorizaciones en Odoo, integrándose con el módulo de excursiones escolares.

## Funcionalidades principales

- Crear y gestionar alumnos participantes.

- Registrar datos personales: DNI, nombre, fecha de nacimiento, curso y dirección.

- Calcular automáticamente la edad del alumno.

- Validación de DNI/NIE de los alumnos.

- Gestionar autorizaciones de los alumnos para cada excursión.

- Registrar estado de la autorización: pendiente, autorizado o denegado.

- Generar reporte PDF de alumnos con sus autorizaciones.

- Menú organizado con acceso a Alumnos y Autorizaciones.

## Modelos incluidos
1. Alumnos (excursiones_participantes.alumno)

- DNI, nombre, fecha de nacimiento, curso y dirección.

- Edad calculada automáticamente.

- Excursiones asignadas (Many2many).

- Autorizaciones asociadas (One2many).

2. Autorizaciones (excursiones_participantes.autorizacion)

- Excursión asociada (Many2one).

- Alumno asociado (Many2one).

- Fecha de autorización (por defecto hoy).

- Estado: pendiente, autorizado, denegado.

- Observaciones.

## Relación con Excursiones

- Cada alumno puede estar inscrito en varias excursiones a través del campo Many2many ids_excursion.

- Cada autorizacion se vincula a una excursion especifica mediante el campo Many2one id_excursion.

- Esto permite consultar que alumnos estan inscritos en cada excursión y cual es su estado de autorización.

- Facilita la generacion de reportes y control de participacion por excursion.

## Vistas

- Formularios y listas para Alumnos y Autorizaciones.

- En el formulario del alumno se muestran pestañas de Excursiones y Autorizaciones.

- Botón para generar reporte PDF desde el formulario del alumno.

## Reporte PDF

- Nombre del alumno

- Curso

- DNI

- Fecha de nacimiento

- Listado de autorizaciones (Excursion, Estado, Fecha, Observaciones)

- Boton “Imprimir Reporte”.

## Menu

- Excursiones Escolares

- Alumnos

- Autorizaciones
