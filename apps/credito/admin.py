from django.contrib import admin
from .models import EvaluacionCredito, Modalidad, Configuracion, PrestamoHistorico


@admin.register(Modalidad)
class ModalidadAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tasa_mensual', 'pd_base', 'activa']
    list_editable = ['activa']


@admin.register(Configuracion)
class ConfiguracionAdmin(admin.ModelAdmin):
    pass


@admin.register(EvaluacionCredito)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display = ['fecha_evaluacion', 'cedula', 'nombre_completo', 'monto_solicitado',
                    'score_total', 'clasificacion', 'decision', 'decision_comite', 'anulado']
    list_filter = ['clasificacion', 'decision', 'modalidad', 'anulado', 'tipo_vinculacion']
    search_fields = ['cedula', 'nombre_completo']
    date_hierarchy = 'fecha_evaluacion'
    readonly_fields = [f.name for f in EvaluacionCredito._meta.fields
                       if f.name not in ('decision_comite', 'observaciones', 'edicion_desbloqueada')]
    fieldsets = [
        ('Solicitante', {'fields': [
            'evaluado_por', 'fecha_evaluacion',
            'tipo_documento', 'cedula', 'nombre_completo', 'area', 'cargo',
            'tipo_vinculacion', 'antiguedad_meses', 'salario_bruto',
        ]}),
        ('Centrales de Riesgo', {'fields': [
            'puntaje_datacredito', 'tiene_credito_activo',
            'valor_inicial_credito_activo', 'saldo_credito_activo', 'pct_capital_pagado',
            'es_refinanciacion', 'cuota_credito_refinanciar',
            'cuotas_otras_entidades', 'otras_obligaciones',
        ]}),
        ('Descuentos FONDEINO', {'fields': [
            'cuota_aporte', 'cuota_ahorro', 'cuota_credianticipo',
        ]}),
        ('Garantías', {'fields': [
            'saldo_aportes', 'saldo_ahorros_permanentes', 'saldo_ahorros',
        ]}),
        ('Condiciones del Crédito', {'fields': [
            'modalidad', 'fecha_desembolso', 'monto_solicitado', 'n_cuotas',
            'tipo_credito', 'motivo',
        ]}),
        ('Resultados del Scoring', {'fields': [
            'salario_neto', 'minimo_vital', 'total_cuotas', 'disponible_final',
            'estado_mv', 'pct_endeudamiento',
            'score_datacredito', 'score_antiguedad', 'score_vinculacion',
            'score_capacidad_pago', 'score_garantias', 'score_credito_activo',
            'score_total', 'clasificacion', 'decision',
        ]}),
        ('Decisión del Comité', {'fields': [
            'decision_comite', 'observaciones',
            'fecha_decision_comite', 'registrado_por_comite', 'edicion_desbloqueada',
        ]}),
        ('Anulación', {'classes': ['collapse'], 'fields': [
            'anulado', 'fecha_anulacion', 'anulado_por', 'motivo_anulacion',
        ]}),
    ]


@admin.register(PrestamoHistorico)
class PrestamoHistoricoAdmin(admin.ModelAdmin):
    list_display = ['fecha', 'cedula', 'nombre_completo', 'cargo', 'proceso', 'concepto_prestamo', 'monto']
    list_filter = ['concepto_prestamo', 'proceso']
    search_fields = ['cedula', 'nombre_completo']
    date_hierarchy = 'fecha'
