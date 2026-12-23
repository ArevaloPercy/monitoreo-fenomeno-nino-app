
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

    document.close()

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
    location_text = full_text[position:position + 120]

    # 9. Dividir el texto por líneas
    location_lines = location_text.splitlines()

    print("\nLÍNEAS DE UBICACIÓN:")

    # 10. Limpiar las líneas
    clean_lines = []

    for line in location_lines:

        clean_line = line.strip()

        if clean_line:
            clean_lines.append(clean_line)

    print("\nLÍNEAS LIMPIAS:")

    for line in clean_lines:
        print(repr(line))
    # 11. Separar etiquetas y valores
    labels = clean_lines[:5]
    values = clean_lines[5:10]

    print("\nETIQUETAS:", labels)
    print("VALORES:", values)