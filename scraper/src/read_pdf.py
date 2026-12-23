
import pymupdf
from pathlib import Path


# 1. Ubicación de los PDF
reports_dir = Path("scraper/data/reports")

# 2. Buscar el reporte 17691
pdf_files = list(reports_dir.glob("*17691*.pdf"))

if not pdf_files:
    print("No se encontró el PDF.")

else:
    pdf_path = pdf_files[0]

    # 3. Abrir el documento
    document = pymupdf.open(pdf_path)

    # 4. Extraer el texto de todas las páginas
    full_text = ""

    for page in document:
        full_text += page.get_text() + "\n"

    event_position = full_text.find("7/12/2026")

    print("\nCONTEXTO DE LA FECHA DEL EVENTO:")
    print(full_text[event_position - 100:event_position + 100])

    event_date = full_text[event_position:event_position + 10]

    print("\nFECHA DEL EVENTO:")
    print(event_date)

    event_time_position = full_text.find("04:00 horas", event_position)

    event_time = full_text[event_time_position:event_time_position + 11]

    print("\nHORA DEL EVENTO:")
    print(event_time)

    print("\nBÚSQUEDA DE FECHAS:")

    for line in full_text.splitlines():
        if "FECHA" in line.upper() or "2026" in line:
            print(line.strip())

    print("\nTEXTO DE LA SEGUNDA PÁGINA:")
    print(document[1].get_text())

    tables = document[1].find_tables()

    damage_table = tables.tables[0]
    damage_data = damage_table.extract()

    damage_info = {
        "personas_afectadas": int(damage_data[-1][1]),
        "viviendas_afectadas": int(damage_data[-1][2])
    }

    print("\nDATOS DE DAÑOS:")
    print(damage_info)

    print(type(damage_info["personas_afectadas"]))
    print(type(damage_info["viviendas_afectadas"]))

    print("\nÚLTIMA FILA DE LA TABLA:")
    print(damage_data[-1])
    print("Distrito:", damage_data[-1][0])
    print("Personas afectadas:", damage_data[-1][1])
    print("Viviendas afectadas:", damage_data[-1][2])

    print("\nCANTIDAD DE TABLAS:", len(tables.tables))

    for table in tables.tables:
        print(table.extract())

    # 5. Comprobar si existen determinadas palabras
    print("DEPARTAMENTO" in full_text)
    print("PROVINCIA" in full_text)
    print("DISTRITO" in full_text)
    print("VIVIENDA" in full_text)
    print("SINPAD" in full_text)

    # 6. Encontrar la posición de DEPARTAMENTO
    position = full_text.find("DEPARTAMENTO")

    print("Posición de DEPARTAMENTO:", position)

    # 7. Mostrar los 100 caracteres posteriores
    print(full_text[position:position + 100])

    # 8. Obtener la sección de ubicación
    location_text = full_text[position:]

    # 9. Dividir el texto por líneas
    location_lines = location_text.splitlines()

    print("\nLÍNEAS DE UBICACIÓN:")

    # 10. Limpiar las líneas
    clean_lines = []

    for line in location_lines:

        clean_line = line.strip()

        if clean_line:
            clean_lines.append(clean_line)

        if clean_line == "277048":
            break

    # 11. Separar etiquetas y valores
    labels = clean_lines[:5]
    values = clean_lines[5:10]

    print("\nETIQUETAS:", labels)
    print("VALORES:", values)

    location_data = dict(zip(labels, values))

    print(location_data)

    # 12. Unificar la información del reporte
    report_info = {
        "ubicacion": location_data,
        "danos": damage_info
    }

    print("\nREPORTE COMPLETO:")
    print(report_info)

    # 13. Mostrar los datos del reporte
    print("\nDATOS DEL REPORTE:")

    print("Departamento:", location_data["DEPARTAMENTO"])
    print("Provincia:", location_data["PROVINCIA"])
    print("Distrito:", location_data["DISTRITO"])
    print("Centro poblado:", location_data["CENTRO POBLADO"])
    print("Código SINPAD:", location_data["SINPAD"])

    document.close()
