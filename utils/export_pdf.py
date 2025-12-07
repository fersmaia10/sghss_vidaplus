from fpdf import FPDF
import os

def exportar_auditoria_pdf(registros, caminho="exports/auditoria.pdf"):
    os.makedirs("exports", exist_ok=True)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Relatório de Auditoria - SGHSS VidaPlus", ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", "", 11)

    for r in registros:
        pdf.cell(0, 8, f"ID: {r['id']} | Usuário: {r['usuario'] if r['usuario'] else 'Sistema'}", ln=True)
        pdf.cell(0, 8, f"Ação: {r['acao']}", ln=True)
        pdf.multi_cell(0, 8, f"Detalhes: {r['detalhes']}")
        pdf.cell(0, 8, f"Data: {r['criado_em']}", ln=True)
        pdf.ln(5)

    pdf.output(caminho)
    return caminho
