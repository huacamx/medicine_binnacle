import csv
from datetime import datetime, timedelta
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape, portrait
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib.units import inch
import logging


# Orientation Options
LANDSCAPE = 'landscape'
PORTRAIT = 'portrait'

# --- Constantes de Configuración ---
# Se ajusta el número de días según la orientación para que quepa en una página
DIAS_PARA_LANDSCAPE = 25
DIAS_PARA_PORTRAIT = 35

def build_medication_table(start_date, dias_a_generar, med_data, doc_width):
    """Construye la tabla de medicamentos para un número dinámico de días."""
    
    # 1. Preparación de las cabeceras
    header_row1, header_row2, header_row3 = ["Fecha"], [""], [""]
    style_commands = [('SPAN', (0, 0), (0, 2))] # Span para la celda "Fecha" 
    
    col_idx = 1
    for med in med_data:
        info = f" ({med['info_adicional']})" if med['info_adicional'] else ""
        header_row1.extend([f"{med['medicamento']}\n({med['dosis']}){info}", ""])
        style_commands.append(('SPAN', (col_idx, 0), (col_idx + 1, 0)))

        frecuencia = med['frecuencia_dias']
        frec_texto = f"(Frec: {frecuencia.replace(',', '-')})" if frecuencia != 'diariamente' else "(diariamente)"
        header_row2.extend([frec_texto, ""])
        style_commands.append(('SPAN', (col_idx, 1), (col_idx + 1, 1)))

        header_row3.extend(["Quedan", f"Toma\n({med['hora_toma']})"])
        col_idx += 2

    data = [header_row1, header_row2, header_row3]
    
    # 2. Generación de las filas de días
    dias_semana_map = {0: 'L', 1: 'M', 2: 'X', 3: 'J', 4: 'V', 5: 'S', 6: 'D'}
    dias_semana_nombres = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

    for i in range(dias_a_generar):
        current_date = start_date + timedelta(days=i)
        dia_semana_letra = dias_semana_map[current_date.weekday()]
        dia_semana_nombre = dias_semana_nombres[current_date.weekday()]
        
        meses_espanol = {
            "January": "Enero", "February": "Febrero", "March": "Marzo",
            "April": "Abril", "May": "Mayo", "June": "Junio",
            "July": "Julio", "August": "Agosto", "September": "Septiembre",
            "October": "Octubre", "November": "Noviembre", "December": "Diciembre"
        }
        mes_espanol = meses_espanol[current_date.strftime("%B")]
        row = [f"{dia_semana_nombre} {current_date.strftime('%d')} de {mes_espanol[:3].upper()}"]
        
        # Add grey background for weekends (Saturday and Sunday)
        if current_date.weekday() in [5, 6]:  # 5=Saturday, 6=Sunday
            style_commands.append(('BACKGROUND', (0, len(data)), (len(header_row1)-1, len(data)), colors.HexColor("#FFE4E1")))
        
        for med in med_data:
            toma_hoy = (med['frecuencia_dias'] == 'diariamente' or dia_semana_letra in med['frecuencia_dias'].split(','))
            if toma_hoy:
                row.extend(['', ''])
            else:
                row.extend(['X X X', 'X X X'])
        data.append(row)

    # 3. Cálculo de anchos y creación de la tabla
    fecha_col_width = 0.9 * inch
    remaining_width = doc_width - fecha_col_width
    num_med_sub_cols = len(med_data) * 2
    med_col_width = remaining_width / num_med_sub_cols
    col_widths = [fecha_col_width] + [med_col_width] * num_med_sub_cols
    
    table = Table(data, colWidths=col_widths, repeatRows=3)
    
    # 4. Estilos
    # Estilos base para la tabla:
    # - GRID: Dibuja una cuadrícula negra alrededor de todas las celdas (desde 0,0 hasta última fila/columna)
    # - VALIGN: Alinea verticalmente al medio todo el contenido de las celdas
    # - ALIGN: Centra horizontalmente el contenido de todas las celdas
    # - FONTSIZE: Establece tamaño de fuente 7 para toda la tabla
    # - BACKGROUND: Color de fondo azul claro (#DCE6F1) para las primeras 3 filas (encabezado)
    # - FONTNAME: Fuente en negrita para las primeras 3 filas (encabezado)
    base_style = [
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTSIZE', (0, 0), (-1, -1), 7),
        ('BACKGROUND', (0, 0), (-1, 2), colors.HexColor('#DCE6F1')),
        ('FONTNAME', (0, 0), (-1, 2), 'Helvetica-Bold'),
        ('ALIGN', (0, 3), (0, -1), 'LEFT'),
    ]
    table.setStyle(TableStyle(base_style + style_commands))
    return table

# --- Función Principal ---
def generar_pdf(csv_path, output_filename, page_orientation):
    try:
        with open(csv_path, mode='r', encoding='utf-8') as infile:
            med_data = list(csv.DictReader(infile))
    except FileNotFoundError:
        logging.info(f"Error: No se encontró el archivo {csv_path}")
        return

    if not med_data:
        logging.info("El archivo CSV está vacío.")
        return

    # Determinar días y tamaño de página según la orientación
    pagesize = landscape(letter)
    dias_a_generar = DIAS_PARA_LANDSCAPE
    if page_orientation == PORTRAIT:
        pagesize = portrait(letter)
        dias_a_generar = DIAS_PARA_PORTRAIT
        

    start_date = datetime.now()
    doc = SimpleDocTemplate(output_filename, pagesize=pagesize, leftMargin=0.4*inch, rightMargin=0.4*inch, topMargin=0.4*inch, bottomMargin=0.4*inch)

    table = build_medication_table(start_date, dias_a_generar, med_data, doc.width)
    
    doc.build([table])
    logging.info(f"\nPDF generado exitosamente en: {output_filename}")

if __name__ == '__main__':
    
    # --- Configuración ---
    PAGE_ORIENTATION = LANDSCAPE
    CSV_FILE = "medicamentos_dosis.csv"

    OUTPUT_DIR = "output_files"
    PDF_OUTPUT_FILE = f"{OUTPUT_DIR}/registro_medicamentos_{datetime.now().strftime('%Y-%m-%d')}_{PAGE_ORIENTATION}.pdf"
    
    generar_pdf(CSV_FILE, PDF_OUTPUT_FILE, PAGE_ORIENTATION)
