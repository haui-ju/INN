#!/usr/bin/env python3
"""Genera ds-extra.html: la vista extra del dashboard para cerrar las metas de KPI-02 y KPI-06 (y solo esos dos KPI).

  python3 scripts/generar_ds_extra.py [--run project/09-dashboard/<corrida>] [--raiz .]

Escribe materiales/ds-extra.html (con cajas «Cómo construir», diálogos y las secciones de datos y fórmulas que cambian) y
materiales/ds-extra-datos/ con los CSV de dKpi y fMetaKpi ya con las metas. No toca data/limpio ni el informe.
"""
import argparse
import copy
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / ".claude" / "skills" / "_shared"))
import brief as BR  # noqa: E402
import dashboard_ref as R  # noqa: E402
import html_tpl as H  # noqa: E402

METAS = {"KPI-02": dict(meta=60.0, cmp=">=", meta_texto="60 % o más", valor=60, etiqueta="Meta 60 %"),
         "KPI-06": dict(meta=6.5, cmp="<=", meta_texto="S/ 6,50 o menos", valor=6.5, etiqueta="Meta S/ 6,50")}
# medidas que el equipo ya creó en Power BI (no se repite su DAX)
CREADAS = ["Venta bruta", "Comisión pagada", "Costo estimado", "Costo operativo", "Margen neto %", "Calidad de datos %", "Pollos de merma", "Pollos preparados", "Merma %",
           "Meta del KPI", "Margen de contribución %", "Precio promedio del pollo vivo", "Pollos vendidos", "Pronóstico de referencia", "Error del pronóstico %",
           "KPI con meta %", "Participación de ventas %", "Mes de referencia", "Valor numérico del KPI", "Valor del KPI", "Color del estado"] + \
          [f"{p} {k}" for k in ("KPI-03", "KPI-01", "KPI-04", "KPI-02") for p in ("Meta texto", "Estado", "Color estado")]

META_TEXTO_FIJO = '''VAR k = SELECTEDVALUE ( dKpi[kpi_key] )
VAR meta = AVERAGE ( fMetaKpi[meta] )
RETURN
    IF (
        ISBLANK ( meta ), "Pendiente",
        IF ( k = 6, "S/ " & FORMAT ( meta, "0.00" ), FORMAT ( meta, "0" ) & " %" )
            & IF ( k IN { 4, 5, 6 }, " o menos", " o más" )
    )'''
ESTADO_FIJO = '''VAR k = SELECTEDVALUE ( dKpi[kpi_key] )
VAR valor = [Valor numérico del KPI]
VAR meta = AVERAGE ( fMetaKpi[meta] ) / IF ( k = 6, 1, 100 )
RETURN
    IF (
        ISBLANK ( meta ), "– Sin meta",
        IF ( IF ( k IN { 4, 5, 6 }, valor <= meta, valor >= meta ), "✔ Cumple", "✖ No cumple" )
    )'''


def leer(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def escribir_datos(raiz, destino):
    destino.mkdir(exist_ok=True)
    lim = Path(raiz) / "data" / "limpio"
    kpi = leer(lim / "dKpi.csv")
    for r in kpi:
        if r["kpi_key"] in ("2", "6"):
            r["tiene_meta"] = "TRUE"
    meta = leer(lim / "fMetaKpi.csv")
    for r in meta:
        if r["kpi_key"] == "2":
            r["meta"] = "60"
        elif r["kpi_key"] == "6":
            r["meta"] = "6.5"
    for nombre, filas in (("dKpi.csv", kpi), ("fMetaKpi.csv", meta)):
        with open(destino / nombre, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(filas[0]))
            w.writeheader()
            w.writerows(filas)
    return len(kpi), len(meta)


def visual(plan, i, kpi, nombre_kpi, medida_kpi, y, unidad, pos, titulo, lectura):
    base = copy.deepcopy(next(v for p in plan["paginas"] for v in p["visuales"] if v["tipo"] == "linea"))
    cod = {m["nombre"]: m["codigo"] for m in plan["medidas"]}
    m = METAS[kpi]
    base.update(id=i, titulo=titulo, pos=pos, x="dCalendario[mes_anio] (ordenada por dCalendario[anio_mes])", y=f"[{y}], [Meta del KPI]", serie="",
                origen=["fPedidos" if kpi == "KPI-02" else "fPrecioInsumo", "dCalendario", "dKpi", "fMetaKpi"], medidas=[cod[y], cod["Meta del KPI"]],
                filtros=[f"dKpi[kpi] = «{nombre_kpi}» (para que [Meta del KPI] devuelva la meta de este KPI)"], datos={"fuente": "kpi_mensual", "kpi": kpi}, unidad=unidad,
                lectura=lectura, formato="Línea de 2 px; la meta va como línea constante: es la medida [Meta del KPI] como segunda serie.",
                meta={"etiqueta": m["etiqueta"], "valor": m["valor"]})
    return base


def seccion_datos(n_kpi, n_meta):
    return ('<section class="final" id="datos-cambian"><h2>Datos que cambian</h2><p class="preg">Para que el dashboard muestre las dos metas hay que cambiar dos tablas. '
            'Los CSV ya cambiados están en <code>materiales/ds-extra-datos/</code>.</p><div class="cajas">'
            '<div class="caja"><h4><span class="cod">dKpi</span> Marcar los dos KPI con meta</h4><p class="cm">dKpi.csv</p><ol class="pasos">'
            '<li>En la fila de <b>kpi_key = 2</b> (margen de contribución), <b>tiene_meta</b> pasa de FALSE a <b>TRUE</b>.</li>'
            '<li>En la fila de <b>kpi_key = 6</b> (precio del pollo vivo), <b>tiene_meta</b> pasa de FALSE a <b>TRUE</b>.</li>'
            '<li>Con eso <code>[KPI con meta %]</code> pasa de 71,4 % a <b>100 %</b>, la meta del KPI-07.</li></ol></div>'
            '<div class="caja"><h4><span class="cod">fMetaKpi</span> Llenar la meta de los dos KPI</h4><p class="cm">fMetaKpi.csv · 15 filas por KPI</p><ol class="pasos">'
            '<li>Las filas de <b>kpi_key = 2</b>: <b>meta = 60</b> (60 % o más) en los 15 meses.</li>'
            '<li>Las filas de <b>kpi_key = 6</b>: <b>meta = 6.5</b> (S/ 6,50 o menos) en los 15 meses.</li>'
            '<li>Las metas de los demás KPI no cambian.</li></ol></div>'
            '<div class="caja"><h4>Cómo cargarlos en Power BI</h4><p class="cm">Sin rehacer el modelo</p><ol class="pasos">'
            '<li>Copia los dos CSV de <code>ds-extra-datos/</code> sobre los de <code>data/limpio/</code> (mismo nombre).</li>'
            '<li>En Power BI: Inicio ▸ <b>Actualizar</b>. Las relaciones y las medidas no se tocan.</li>'
            '<li>Comprueba: la tabla de KPI muestra «60 % o más» y «S/ 6,50 o menos», y KPI-07 marca 100 %.</li></ol></div>'
            '</div></section>')


def seccion_formulas():
    def caja(n, titulo, dax, nota):
        return (f'<div class="caja"><h4><span class="num">{n}</span> [{R.esc(titulo)}]</h4><p class="cm">Reemplaza la medida que ya tienes</p>'
                f'<p class="fmt" style="margin:0 0 6px">{R.esc(nota)}</p>{R.dax_bloque(titulo, dax)}</div>')
    return ('<section class="final" id="formulas-cambian"><h2>Fórmulas que cambian</h2><p class="preg">Las medidas de texto de la tabla de KPI asumían que todas las metas eran porcentajes y que solo KPI-04 y KPI-05 eran «o menos». '
            'KPI-06 es en soles y también «o menos». Edita estas dos medidas (clic en la medida ▸ barra de fórmulas ▸ pega la nueva). Las demás no cambian.</p><div class="cajas">'
            + caja(1, 'Meta del KPI (texto)', META_TEXTO_FIJO, 'Escribe la meta con su unidad: «60 % o más» para KPI-02 y «S/ 6.50 o menos» para KPI-06. Agrega el 6 a los «o menos».')
            + caja(2, 'Estado del KPI', ESTADO_FIJO, 'Compara el valor con la meta en la misma unidad: la meta de KPI-06 está en soles y no se divide entre 100. Agrega el 6 a los «o menos».')
            + '</div></section>')


def seccion_esperado():
    filas = [('KPI-02', 'Margen de contribución', '60 % o más', '58,1 %', 'No cumple', '54,4 %', 'No cumple'),
             ('KPI-06', 'Precio del pollo vivo por kg', 'S/ 6,50 o menos', 'S/ 6,29', 'Cumple', 'S/ 6,82', 'No cumple'),
             ('KPI-07', 'KPI con meta en el dashboard', '100 %', '100 %', 'Cumple', '100 %', 'Cumple')]
    t = "".join(f"<tr><td class='cod'>{a}</td><td>{b}</td><td>{c}</td><td class='der'>{d}</td><td>{R.esc(e)}</td><td class='der'>{f}</td><td>{R.esc(g)}</td></tr>" for a, b, c, d, e, f, g in filas)
    return ('<section class="final" id="esperado"><h2>Qué debes ver</h2><p class="preg">El estado depende del periodo que filtres: con el periodo completo, KPI-06 cumple; '
            'en el último mes (oct 26) no, porque el precio subió a S/ 6,82. Si tus tarjetas no filtran el último mes, verás la columna del periodo completo.</p>'
            '<div class="scroll"><table><thead><tr><th>Código</th><th>KPI</th><th>Meta</th><th class="der">Periodo completo</th><th>Estado</th><th class="der">Último mes (oct 26)</th><th>Estado</th></tr></thead>'
            f'<tbody>{t}</tbody></table></div></section>')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="project/09-dashboard/22-11-2026-23-38-12-fork")
    ap.add_argument("--raiz", default=".")
    a = ap.parse_args(argv)
    run = Path(a.run)
    plan = R.cargar_plan(run)
    nuevo = copy.deepcopy(plan)
    nuevo["paginas"] = [{"codigo": "EXT-01", "nombre": "Metas de KPI-02 y KPI-06", "usuario": "Dueño",
                         "pregunta": "¿Llegamos a la meta del margen de contribución y a la del precio del pollo vivo?",
                         "kpis": ["KPI-02", "KPI-06"], "segmentadores": ["dCalendario[anio]", "dCalendario[nombre_mes]", "dCanal[canal]"],
                         "visuales": [
                             visual(plan, 1, "KPI-02", "Margen de contribución por canal y producto", "MED-05", "Margen de contribución %", "%", [1, 1, 6, 1],
                                    "Margen de contribución mensual contra la meta", "El margen de contribución baja de 61,3 % a 54,4 % y queda por debajo de la meta de 60 % desde diciembre de 2025."),
                             visual(plan, 2, "KPI-06", "Precio promedio del pollo vivo por kilogramo", "MED-12", "Precio promedio del pollo vivo", "S/ por kg", [7, 1, 6, 1],
                                    "Precio mensual del pollo vivo contra la meta", "El precio se mantiene cerca de S/ 6,10 hasta junio de 2026 y supera la meta de S/ 6,50 desde julio.")]}]
    resp, modelo = R.cargar_respuestas(a.raiz), R.cargar_modelo(a.raiz)
    metas = R.metas_kpi(modelo)
    for k, m in METAS.items():
        metas[k].update(meta=m["meta"], cmp=m["cmp"], meta_texto=m["meta_texto"])
    R.MEDIDAS_CREADAS = set(CREADAS)
    try:
        brief = BR.vigente(a.raiz)
    except Exception:
        brief = {}
    html = R.html_referencia(nuevo, resp, modelo, metas, brief, H.tokens_del_proyecto(a.raiz))
    extra = seccion_datos(*escribir_datos(a.raiz, run / "materiales" / "ds-extra-datos")) + seccion_formulas() + seccion_esperado()
    html = html.replace('<section class="final" id="diseno">', extra + '<section class="final" id="diseno">', 1)
    html = html.replace("Dashboard de referencia", "Dashboard extra").replace(
        "Así debería verse y estos son los valores esperados. Se construye en Power BI.", "Vista extra para cerrar las metas de KPI-02 y KPI-06. Se construye en Power BI.")
    destino = run / "materiales" / "ds-extra.html"
    destino.write_text(html, encoding="utf-8")
    print(destino)


if __name__ == "__main__":
    main()
