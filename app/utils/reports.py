import csv
import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

class ReportGenerator:
    @staticmethod
    def generate_csv(data, filename):
        """
        Gera um arquivo CSV com os dados fornecidos.
        data: lista de tuplas/listas com os dados
        filename: caminho do arquivo de saída
        """
        try:
            with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f, delimiter=';')
                # Cabeçalho fixo baseado na estrutura de produtos
                writer.writerow(['ID', 'Nome', 'Descrição', 'Quantidade', 'Preço Unit.', 'Categoria', 'Última Atualização'])
                
                for row in data:
                    # Formatar dados se necessário
                    writer.writerow(row)
            return True, f"Relatório CSV salvo em:\n{filename}"
        except Exception as e:
            return False, f"Erro ao gerar CSV: {str(e)}"

    @staticmethod
    def generate_pdf(data, filename, title="Relatório de Estoque"):
        """
        Gera um arquivo PDF formatado.
        """
        try:
            doc = SimpleDocTemplate(filename, pagesize=A4)
            elements = []
            
            styles = getSampleStyleSheet()
            title_style = styles['Heading1']
            title_style.alignment = 1 # Center
            
            # Título e Data
            elements.append(Paragraph(title, title_style))
            elements.append(Paragraph(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
            elements.append(Spacer(1, 20))
            
            # Tabela
            # Cabeçalho
            table_data = [['ID', 'Nome', 'Categ.', 'Qtd', 'Preço', 'Total']]
            
            total_geral = 0
            total_itens = 0
            
            for row in data:
                # row: (id, name, desc, qty, price, cat, updated)
                # Ajustando para o formato da tabela PDF (removendo desc e updated para caber)
                pid, name, _, qty, price, cat, _ = row
                total = qty * price
                total_geral += total
                total_itens += qty
                
                # Truncar nome se muito longo
                name = (name[:25] + '..') if len(name) > 25 else name
                
                table_data.append([
                    str(pid),
                    name,
                    cat or "Geral",
                    str(qty),
                    f"R$ {price:.2f}",
                    f"R$ {total:.2f}"
                ])
            
            # Linha de Totais
            table_data.append(['', 'TOTAIS', '', str(total_itens), '', f"R$ {total_geral:.2f}"])
            
            # Estilo da Tabela
            table = Table(table_data, colWidths=[40, 180, 80, 50, 80, 80])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, -1), (-1, -1), colors.lightgrey), # Linha de totais
                ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('ALIGN', (1, 1), (1, -2), 'LEFT'), # Alinhar nomes à esquerda
            ]))
            
            elements.append(table)
            
            # Rodapé
            elements.append(Spacer(1, 30))
            elements.append(Paragraph("Sistema de Controle de Estoque", styles['Italic']))
            
            doc.build(elements)
            return True, f"Relatório PDF salvo em:\n{filename}"
            
        except Exception as e:
            return False, f"Erro ao gerar PDF: {str(e)}"
