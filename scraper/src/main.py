
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import os
from pathlib import Path

# Carpeta donde guardaremos los PDF
reports_dir = Path("scraper/data/reports")
reports_dir.mkdir(parents=True, exist_ok=True)


# 1. Página principal de emergencias
url = "https://portal.indeci.gob.pe/emergencias/"

session = requests.Session()

response = session.get(url, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")


# 2. Recorrer los reportes encontrados
print("REPORTES Y SUS PDF:")
print("=" * 60)

seen_report_urls = set()
seen_pdf_urls = set()

for link in soup.find_all("a"):

    title = link.get_text(" ", strip=True)
    href = link.get("href")

    if not href or not title:
        continue

    report_url = urljoin(url, href)
    title_upper = title.upper()

    if not any(word in title_upper for word in [
        "REPORTE",
        "BOLETÍN",
        "BOLETIN",
        "ALERTA"
    ]):
        continue

    if "/emergencias/" not in urlparse(report_url).path:
        continue

    if report_url in seen_report_urls:
        continue

    seen_report_urls.add(report_url)

    # 3. Entrar a la página individual
    report_response = session.get(report_url, timeout=30)
    report_response.raise_for_status()

    report_soup = BeautifulSoup(
        report_response.text,
        "html.parser"
    )

    # 4. Buscar el PDF
    pdf_found = False

    for pdf in report_soup.find_all("a"):

        pdf_href = pdf.get("href")

        if not pdf_href:
            continue

        pdf_url = urljoin(report_url, pdf_href)
        pdf_path_url = urlparse(pdf_url).path.lower()

        if "wp-content/uploads" in pdf_url and pdf_path_url.endswith(".pdf"):

            if pdf_url in seen_pdf_urls:
                pdf_found = True
                break

            seen_pdf_urls.add(pdf_url)

            print("REPORTE:", title)
            print("PÁGINA:", report_url)
            print("PDF:", pdf_url)

            # 5. Obtener el nombre del archivo
            filename = os.path.basename(urlparse(pdf_url).path)

            # Construir la ruta
            pdf_path = reports_dir / filename

            # 6. Comprobar si ya existe
            if pdf_path.exists():

                print("YA EXISTE:", filename)

            else:
                pdf_response = session.get(pdf_url, timeout=60)
                pdf_response.raise_for_status()

                with open(pdf_path, "wb") as file:
                    file.write(pdf_response.content)

                print("DESCARGADO:", filename)

            print("-" * 60)

            pdf_found = True
            break

    if not pdf_found:
        print("REPORTE:", title)
        print("No se encontró un PDF.")
        print("-" * 60)


print("TOTAL DE PÁGINAS PROCESADAS:", len(seen_report_urls))
print("TOTAL DE PDF ENCONTRADOS:", len(seen_pdf_urls))
