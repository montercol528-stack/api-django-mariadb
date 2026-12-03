# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class ProActividad(models.Model):
    act_id = models.AutoField(primary_key=True, db_comment='Id')
    act_fkarea = models.ForeignKey('ProArea', models.DO_NOTHING, db_column='act_fkarea', db_comment='?rea')
    act_nombre = models.CharField(max_length=255, db_comment='Nombre')
    act_descripcion = models.CharField(max_length=255, db_comment='Descripci?n')

    class Meta:
        managed = False
        db_table = 'pro_actividad'


class ProAlumno(models.Model):
    alu_id = models.AutoField(primary_key=True, db_comment='Id')
    alu_fkcarrera = models.ForeignKey('ProCarrera', models.DO_NOTHING, db_column='alu_fkcarrera', db_comment='Carrera')
    alu_nombre = models.CharField(max_length=255, db_comment='Nombre')
    alu_apellidopaterno = models.CharField(db_column='alu_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    alu_apellidomaterno = models.CharField(db_column='alu_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    alu_matricula = models.CharField(max_length=255, db_comment='Matr?cula')
    alu_telefono = models.CharField(max_length=255, db_comment='Tel?fono')
    alu_correo = models.CharField(max_length=255, db_comment='Correo')
    alu_semestre = models.CharField(max_length=255, db_comment='Semestre')
    alu_turno = models.CharField(max_length=255, db_comment='Turno')

    class Meta:
        managed = False
        db_table = 'pro_alumno'


class ProArea(models.Model):
    are_id = models.AutoField(primary_key=True, db_comment='Id')
    are_nombre = models.CharField(max_length=255, db_comment='Nombre')
    are_descripcion = models.CharField(max_length=255, db_comment='Descripci?n')

    class Meta:
        managed = False
        db_table = 'pro_area'


class ProCarrera(models.Model):
    car_id = models.AutoField(primary_key=True, db_comment='Id')
    car_nombre = models.CharField(max_length=255, db_comment='Nombre')
    car_fkarea = models.ForeignKey(ProArea, models.DO_NOTHING, db_column='car_fkarea', db_comment='?rea')

    class Meta:
        managed = False
        db_table = 'pro_carrera'


class ProEstado(models.Model):
    est_id = models.AutoField(primary_key=True, db_comment='Id')
    est_nombre = models.CharField(max_length=255, db_comment='Nombre')
    est_descripcion = models.CharField(max_length=255, db_comment='Descripci?n')

    class Meta:
        managed = False
        db_table = 'pro_estado'


class ProFalta(models.Model):
    fal_id = models.AutoField(primary_key=True, db_comment='Id')
    fal_fkserviciosocial = models.ForeignKey('ProServicioSocial', models.DO_NOTHING, db_column='fal_fkservicioSocial', db_comment='ServicioSocial')  # Field name made lowercase.
    fal_fktipofalta = models.ForeignKey('ProTipoFalta', models.DO_NOTHING, db_column='fal_fktipoFalta', db_comment='TipoFalta')  # Field name made lowercase.
    fal_fecha = models.DateField(db_comment='Fecha')
    fal_motivo = models.CharField(max_length=255, db_comment='Motivo')

    class Meta:
        managed = False
        db_table = 'pro_falta'


class ProHorario(models.Model):
    hor_id = models.AutoField(primary_key=True, db_comment='Id')
    hor_fkserviciosocial = models.ForeignKey('ProServicioSocial', models.DO_NOTHING, db_column='hor_fkservicioSocial', db_comment='ServicioSocial')  # Field name made lowercase.
    hor_diasemana = models.CharField(db_column='hor_diaSemana', max_length=255, db_comment='DiaSemana')  # Field name made lowercase.
    hor_horaentrada = models.DateTimeField(db_column='hor_horaEntrada', db_comment='HoraEntrada')  # Field name made lowercase.
    hor_horasalida = models.DateTimeField(db_column='hor_horaSalida', db_comment='HoraSalida')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_horario'


class ProInstitucion(models.Model):
    ins_id = models.AutoField(primary_key=True, db_comment='Id')
    ins_nombre = models.CharField(max_length=255, db_comment='Nombre')
    ins_direccion = models.CharField(max_length=255, db_comment='Direcci?n')
    ins_telefono = models.CharField(max_length=255, db_comment='Tel?fono')
    ins_correo = models.CharField(max_length=255, db_comment='Correo')
    ins_fktipoinstitucion = models.ForeignKey('ProTipoInstitucion', models.DO_NOTHING, db_column='ins_fktipoInstitucion', db_comment='TipoInstitucion')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_institucion'


class ProPuesto(models.Model):
    pue_id = models.AutoField(primary_key=True, db_comment='Id')
    pue_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pue_descripcion = models.CharField(max_length=255, db_comment='Descripci?n')

    class Meta:
        managed = False
        db_table = 'pro_puesto'


class ProRegistroActividad(models.Model):
    regact_id = models.AutoField(primary_key=True, db_comment='Id')
    regact_fkserviciosocial = models.ForeignKey('ProServicioSocial', models.DO_NOTHING, db_column='regact_fkservicioSocial', db_comment='ServicioSocial')  # Field name made lowercase.
    regact_fkactividad = models.ForeignKey(ProActividad, models.DO_NOTHING, db_column='regact_fkactividad', db_comment='Actividad')
    regact_fecha = models.DateField(db_comment='Fecha')
    regact_descripcionrealizada = models.CharField(db_column='regact_descripcionRealizada', max_length=255, db_comment='DescripcionRealizada')  # Field name made lowercase.
    regact_observaciones = models.CharField(max_length=255, db_comment='Observaciones')

    class Meta:
        managed = False
        db_table = 'pro_registro_actividad'


class ProRegistroAsistencia(models.Model):
    regasi_id = models.AutoField(primary_key=True, db_comment='Id')
    regasi_fkserviciosocial = models.ForeignKey('ProServicioSocial', models.DO_NOTHING, db_column='regasi_fkservicioSocial', db_comment='ServicioSocial')  # Field name made lowercase.
    regasi_fecha = models.DateField(db_comment='Fecha')
    regasi_horaentrada = models.DateTimeField(db_column='regasi_horaEntrada', db_comment='HoraEntrada')  # Field name made lowercase.
    regasi_horasalida = models.DateTimeField(db_column='regasi_horaSalida', db_comment='HoraSalida')  # Field name made lowercase.
    regasi_observaciones = models.CharField(max_length=255, db_comment='Observaciones')

    class Meta:
        managed = False
        db_table = 'pro_registro_asistencia'


class ProReporteServicio(models.Model):
    repser_id = models.AutoField(primary_key=True, db_comment='Id')
    repser_fkserviciosocial = models.ForeignKey('ProServicioSocial', models.DO_NOTHING, db_column='repser_fkservicioSocial', db_comment='ServicioSocial')  # Field name made lowercase.
    repser_fechaestimadafin = models.DateField(db_column='repser_fechaestimadaFin', db_comment='FechaestimadaFin')  # Field name made lowercase.
    repser_horasacumuladas = models.IntegerField(db_column='repser_horasAcumuladas', db_comment='HorasAcumuladas')  # Field name made lowercase.
    repser_horasfaltantes = models.IntegerField(db_column='repser_horasFaltantes', db_comment='HorasFaltantes')  # Field name made lowercase.
    repser_totalfalta = models.IntegerField(db_column='repser_totalFalta', db_comment='TotalFalta')  # Field name made lowercase.
    repser_porcentajeavance = models.IntegerField(db_column='repser_porcentajeAvance', db_comment='PorcentajeAvance')  # Field name made lowercase.
    repser_fechagenerada = models.DateTimeField(db_column='repser_fechaGenerada', db_comment='FechaGenerada')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_reporte_servicio'


class ProResponsable(models.Model):
    res_id = models.AutoField(primary_key=True, db_comment='Id')
    res_nombre = models.CharField(max_length=255, db_comment='Nombre')
    res_apellidopaterno = models.CharField(db_column='res_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    res_apellidomaterno = models.CharField(db_column='res_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    res_telefono = models.CharField(max_length=255, db_comment='Tel?fono')
    res_correo = models.CharField(max_length=255, db_comment='Correo')
    res_fkpuesto = models.ForeignKey(ProPuesto, models.DO_NOTHING, db_column='res_fkpuesto', db_comment='Puesto')
    res_fkinstitucion = models.ForeignKey(ProInstitucion, models.DO_NOTHING, db_column='res_fkinstitucion', db_comment='Institucion')

    class Meta:
        managed = False
        db_table = 'pro_responsable'


class ProServicioSocial(models.Model):
    sersoc_id = models.AutoField(primary_key=True, db_comment='Id')
    sersoc_fkalumno = models.ForeignKey(ProAlumno, models.DO_NOTHING, db_column='sersoc_fkalumno', db_comment='Alumno')
    sersoc_fkinstitucion = models.ForeignKey(ProInstitucion, models.DO_NOTHING, db_column='sersoc_fkinstitucion', db_comment='Institucion')
    sersoc_fkresponsable = models.ForeignKey(ProResponsable, models.DO_NOTHING, db_column='sersoc_fkresponsable', db_comment='Responsable')
    sersoc_fkestado = models.ForeignKey(ProEstado, models.DO_NOTHING, db_column='sersoc_fkestado', db_comment='Estado')
    sersoc_fechainicio = models.DateField(db_column='sersoc_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    sersoc_fechaprogramafin = models.DateField(db_column='sersoc_fechaprogramaFin', db_comment='FechaprogramaFin')  # Field name made lowercase.
    sersoc_fecharealfin = models.DateField(db_column='sersoc_fecharealFin', db_comment='FecharealFin')  # Field name made lowercase.
    sersoc_horasrequeridas = models.IntegerField(db_column='sersoc_horasRequeridas', db_comment='HorasRequeridas')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_servicio_social'


class ProTipoFalta(models.Model):
    tipfal_id = models.AutoField(primary_key=True, db_comment='Id')
    tipfal_nombre = models.CharField(max_length=255, db_comment='Nombre')
    tipfal_descripicion = models.CharField(max_length=255, db_comment='Descripicion')

    class Meta:
        managed = False
        db_table = 'pro_tipo_falta'


class ProTipoInstitucion(models.Model):
    tipins_id = models.AutoField(primary_key=True, db_comment='Id')
    tipins_nombre = models.CharField(max_length=255, db_comment='Nombre')
    tipins_descripcion = models.CharField(max_length=255, db_comment='Descripci?n')

    class Meta:
        managed = False
        db_table = 'pro_tipo_institucion'
