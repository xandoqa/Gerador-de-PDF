"""
Gerador de Relatórios PDF Profissionais
Stack: reportlab
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_CENTER
from datetime import datetime
import random

def generate_report(filename="relatorio_vendas.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=A4, topMargin=2*cm, bottomMargin=2*cm)
    styles = getSampleStyleSheet()
    story = []

    title_s = ParagraphStyle("t", parent=styles["Title"], fontSize=20, textColor=colors.HexColor("#1a1a2e"))
    sub_s = ParagraphStyle("s", parent=styles["Normal"], fontSize=11, textColor=colors.gray, alignment=TA_CENTER)
    sec_s = ParagraphStyle("h", parent=styles["Heading2"], fontSize=13, textColor=colors.HexColor("#16213e"), spaceBefore=12, spaceAfter=6)

    story += [Paragraph("📊 Relatório de Vendas", title_s),
              Paragraph(f"Gerado em {datetime.now().strftime('%d/%m/%Y às %H:%M')}", sub_s),
              HRFlowable(width="100%", thickness=2, color=colors.HexColor("#0f3460")),
              Spacer(1, 0.5*cm), Paragraph("Resumo Executivo", sec_s)]

    kpi = [["Indicador","Valor","Variação"],["Receita Total","R$ 284.500","+12%"],
           ["Pedidos","1.247","+8%"],["Ticket Médio","R$ 228,15","+4%"],["Novos Clientes","342","+15%"]]
    t = Table(kpi, colWidths=[8*cm, 5*cm, 4*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#0f3460")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("FONTSIZE",(0,0),(-1,-1),10),
        ("ALIGN",(1,0),(-1,-1),"CENTER"),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.HexColor("#f0f4ff"),colors.white]),
        ("GRID",(0,0),(-1,-1),0.5,colors.lightgrey),
        ("TEXTCOLOR",(2,1),(2,-1),colors.HexColor("#1a7a4a")),
    ]))
    story += [t, Spacer(1, 0.8*cm), Paragraph("Desempenho Mensal", sec_s)]

    random.seed(42)
    monthly = [["Mês","Receita","Pedidos","Conversão"]]
    for m in ["Jan","Fev","Mar","Abr","Mai","Jun"]:
        monthly.append([m, f"R$ {random.randint(30,60)}.{random.randint(100,999)}",
                        str(random.randint(150,300)), f"{random.uniform(2.5,4.5):.1f}%"])
    t2 = Table(monthly, colWidths=[4*cm,5*cm,5*cm,3*cm])
    t2.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#533483")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("FONTSIZE",(0,0),(-1,-1),10),
        ("ALIGN",(1,0),(-1,-1),"CENTER"),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f5f0ff")]),
        ("GRID",(0,0),(-1,-1),0.5,colors.lightgrey),
    ]))
    story.append(t2)
    doc.build(story)
    print(f"✓ PDF gerado: {filename}")

if __name__ == "__main__":
    generate_report()
