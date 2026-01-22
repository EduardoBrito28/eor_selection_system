from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
import os

def gerar_relatorio(dados, resultados, grafico_path):
    pdf_name = "Relatorio_EOR.pdf"

    doc = SimpleDocTemplate(
        pdf_name,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    # Título
    elements.append(Paragraph("<b>Relatório de Seleção de Métodos EOR</b>", styles["Title"]))
    elements.append(Spacer(1, 12))

    # Dados do reservatório
    elements.append(Paragraph("<b>1. Dados do Reservatório</b>", styles["Heading2"]))

    for k, v in dados.items():
        elements.append(Paragraph(f"{k.capitalize()}: {v}", styles["Normal"]))

    elements.append(Spacer(1, 12))

    # Resultados
    elements.append(Paragraph("<b>2. Métodos EOR Recomendados</b>", styles["Heading2"]))

    for r in resultados:
        elements.append(Paragraph(f"<b>{r['metodo']}</b>", styles["Heading3"]))
        elements.append(Paragraph(r["justificacao"], styles["Normal"]))
        elements.append(Paragraph(f"Score Técnico: {r['score']}/5", styles["Normal"]))
        elements.append(Spacer(1, 8))

    # Tabela resumo
    table_data = [["Método", "Score"]]
    for r in resultados:
        table_data.append([r["metodo"], r["score"]])

    table = Table(table_data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("ALIGN", (1,1), (-1,-1), "CENTER")
    ]))

    elements.append(Spacer(1, 12))
    elements.append(table)

    # Gráfico
    if os.path.exists(grafico_path):
        elements.append(Spacer(1, 20))
        elements.append(Paragraph("<b>3. Gráfico Comparativo</b>", styles["Heading2"]))
        elements.append(Image(grafico_path, width=400, height=300))

    doc.build(elements)

    return pdf_name
