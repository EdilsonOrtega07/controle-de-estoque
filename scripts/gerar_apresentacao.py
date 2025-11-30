"""
Script para gerar apresentação PowerPoint do TCC
Sistema de Controle de Estoque
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    # Criar apresentação
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Cores do tema
    AZUL_PRINCIPAL = RGBColor(52, 152, 219)  # #3498DB
    AZUL_ESCURO = RGBColor(44, 62, 80)       # #2C3E50
    CINZA_CLARO = RGBColor(189, 195, 199)    # #BDC3C7
    BRANCO = RGBColor(255, 255, 255)
    PRETO = RGBColor(26, 26, 26)
    
    def add_title_slide(title, subtitle=""):
        """Adiciona slide de título"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Layout em branco
        
        # Fundo
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = AZUL_ESCURO
        
        # Título
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(54)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.color.rgb = AZUL_PRINCIPAL
        title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        # Subtítulo
        if subtitle:
            subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1))
            subtitle_frame = subtitle_box.text_frame
            subtitle_frame.text = subtitle
            subtitle_frame.paragraphs[0].font.size = Pt(28)
            subtitle_frame.paragraphs[0].font.color.rgb = CINZA_CLARO
            subtitle_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        return slide
    
    def add_content_slide(title, content_items):
        """Adiciona slide com conteúdo"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        
        # Fundo
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = PRETO
        
        # Título
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(40)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.color.rgb = AZUL_PRINCIPAL
        
        # Linha decorativa
        line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.2), Inches(9), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = AZUL_PRINCIPAL
        line.line.color.rgb = AZUL_PRINCIPAL
        
        # Conteúdo
        content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(8.4), Inches(5.5))
        text_frame = content_box.text_frame
        text_frame.word_wrap = True
        
        for item in content_items:
            p = text_frame.add_paragraph()
            p.text = item
            p.font.size = Pt(20)
            p.font.color.rgb = BRANCO
            p.level = 0
            p.space_before = Pt(12)
        
        return slide
    
    # SLIDE 1: CAPA
    slide1 = add_title_slide("Sistema de Controle de Estoque", "Trabalho de Conclusão de Curso")
    
    # Adicionar informações do aluno
    info_box = slide1.shapes.add_textbox(Inches(1.5), Inches(4.8), Inches(7), Inches(2))
    info_frame = info_box.text_frame
    info_frame.text = """Aluno: [Seu Nome Completo]
Orientador: [Nome do Orientador]
Curso: Bacharelado em Engenharia de Software - EAD
Instituição: UNIGRAN
Data: Novembro/2025"""
    
    for paragraph in info_frame.paragraphs:
        paragraph.font.size = Pt(20)
        paragraph.font.color.rgb = BRANCO
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.space_after = Pt(8)
    
    # SLIDE 2: CONTEXTUALIZAÇÃO
    add_content_slide("Contextualização", [
        "🎯 Problema Identificado",
        "Pequenas e médias empresas enfrentam dificuldades no controle de estoque",
        "",
        "❌ Desafios Atuais:",
        "• Perda de informações",
        "• Dificuldade em rastrear movimentações",
        "• Falta de controle sobre o estoque",
        "• Impossibilidade de gerar relatórios rápidos",
        "",
        "✅ Solução: Sistema automatizado com rastreabilidade completa"
    ])
    
    # SLIDE 3: OBJETIVOS
    add_content_slide("Objetivos", [
        "🎯 Objetivo Geral:",
        "Desenvolver um sistema desktop completo para controle de estoque",
        "",
        "📋 Objetivos Específicos:",
        "• Implementar autenticação segura de usuários",
        "• Permitir cadastro e gerenciamento de produtos (CRUD)",
        "• Gerar relatórios profissionais em PDF",
        "• Visualizar estatísticas através de dashboard interativo",
        "• Registrar histórico imutável de movimentações"
    ])
    
    # SLIDE 4: FERRAMENTAS UTILIZADAS
    add_content_slide("Ferramentas Utilizadas", [
        "🐍 Linguagem: Python 3.11",
        "🎨 Interface: CustomTkinter (tema dark moderno)",
        "💾 Banco de Dados: SQLite (ideal para desktop)",
        "📊 Gráficos: Matplotlib",
        "📄 Relatórios: ReportLab",
        "🔧 Extras: Holidays (feriados BR), PyWin32 (Outlook)",
        "",
        "💡 Justificativa:",
        "Python oferece versatilidade e bibliotecas robustas",
        "SQLite não requer servidor, perfeito para aplicações desktop"
    ])
    
    # SLIDE 5: ARQUITETURA
    add_content_slide("Arquitetura do Sistema", [
        "🏗️ Padrão MVC (Model-View-Controller)",
        "",
        "📦 Model: Gerenciamento do banco de dados SQLite",
        "👁️ View: Interface gráfica (CustomTkinter)",
        "🎮 Controller: Lógica de negócio e integração",
        "",
        "📁 Estrutura de Pastas:",
        "app/assets/    → Ícones e imagens",
        "app/data/      → Banco de dados",
        "app/ui/        → Interfaces gráficas",
        "app/utils/     → Utilitários (relatórios)"
    ])
    
    # SLIDE 6: BANCO DE DADOS
    add_content_slide("Banco de Dados", [
        "💾 Três Tabelas Principais:",
        "",
        "👥 users",
        "   • Usuários do sistema",
        "   • Senhas criptografadas",
        "",
        "📦 products",
        "   • Produtos cadastrados",
        "   • Nome, categoria, quantidade, preço",
        "",
        "📜 history",
        "   • Histórico de todas as ações",
        "   • Rastreabilidade completa e imutável"
    ])
    
    # SLIDE 7: FUNCIONALIDADES
    add_content_slide("Funcionalidades Implementadas", [
        "🔐 Autenticação: Login seguro, cadastro, autocomplete",
        "",
        "📦 Produtos: CRUD completo, busca, categorização",
        "",
        "📊 Dashboard: Estatísticas em tempo real, gráficos interativos",
        "",
        "📄 Relatórios: Geração de PDF, envio por email, WhatsApp",
        "",
        "📜 Histórico: Registro automático, rastreabilidade, imutável",
        "",
        "📅 Calendário: Feriados brasileiros, navegação mensal"
    ])
    
    # SLIDE 8: DEMONSTRAÇÃO
    slide8 = add_title_slide("DEMONSTRAÇÃO AO VIVO", "")
    
    # Adicionar ícone grande
    demo_box = slide8.shapes.add_textbox(Inches(3), Inches(2.5), Inches(4), Inches(2))
    demo_frame = demo_box.text_frame
    demo_frame.text = "💻"
    demo_frame.paragraphs[0].font.size = Pt(120)
    demo_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Lista de funcionalidades
    func_box = slide8.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(2.5))
    func_frame = func_box.text_frame
    func_frame.text = """Funcionalidades a serem demonstradas:
• Login e autenticação
• Dashboard com gráficos
• Cadastro de produtos
• Geração de relatórios PDF
• Histórico de movimentações
• Calendário com feriados"""
    
    for paragraph in func_frame.paragraphs:
        paragraph.font.size = Pt(22)
        paragraph.font.color.rgb = BRANCO
        paragraph.space_after = Pt(6)
    
    # SLIDE 9: TESTES
    add_content_slide("Testes Realizados", [
        "🧪 Testes Unitários:",
        "   • 16 casos de teste",
        "   • 100% de aprovação",
        "   • Cobertura completa de todos os módulos",
        "",
        "👥 Teste de Usabilidade:",
        "   • 5 participantes",
        "   • Nota média: 4.8/5.0",
        "   • SUS Score: 88/100 (Excelente)",
        "",
        "✅ Resultado: Sistema aprovado em todos os testes"
    ])
    
    # SLIDE 10: RESULTADOS
    add_content_slide("Resultados Alcançados", [
        "✅ 100% das funcionalidades implementadas",
        "",
        "✅ Interface moderna e intuitiva",
        "",
        "✅ Performance excelente (sem travamentos)",
        "",
        "✅ Testes 100% aprovados",
        "",
        "✅ Alta satisfação dos usuários",
        "",
        "🚀 Diferenciais: Calendário com feriados, Integração Outlook"
    ])
    
    # SLIDE 11: TRABALHOS FUTUROS
    add_content_slide("Limitações e Trabalhos Futuros", [
        "⚠️ Limitações Conhecidas:",
        "• Integração de email limitada ao Outlook",
        "• Sem backup automático",
        "",
        "🔮 Melhorias Futuras:",
        "• Adicionar fotos de produtos",
        "• Implementar níveis de acesso (admin/usuário)",
        "• Criar versão web",
        "• Integração com código de barras",
        "• Backup automático em nuvem",
        "• Suporte a múltiplos idiomas"
    ])
    
    # SLIDE 12: CONCLUSÃO
    add_content_slide("Conclusão", [
        "✅ Todos os objetivos propostos foram alcançados",
        "",
        "✅ Sistema funcional, testado e pronto para uso",
        "",
        "📚 Aprendizados:",
        "Este projeto permitiu aplicar na prática todos os conhecimentos",
        "adquiridos ao longo do curso, desde a documentação até a",
        "codificação, testes e entrega.",
        "",
        "🙏 Agradecimentos:",
        "Orientador, colegas e banca examinadora"
    ])
    
    # SLIDE 13: AGRADECIMENTO FINAL
    slide13 = add_title_slide("Obrigado!", "")
    
    # Ícone
    thanks_icon = slide13.shapes.add_textbox(Inches(3.5), Inches(2), Inches(3), Inches(1.5))
    thanks_icon.text_frame.text = "🎓"
    thanks_icon.text_frame.paragraphs[0].font.size = Pt(120)
    thanks_icon.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Texto
    thanks_box = slide13.shapes.add_textbox(Inches(1.5), Inches(4), Inches(7), Inches(2))
    thanks_frame = thanks_box.text_frame
    thanks_frame.text = """Aberto para perguntas da banca

Contato: [seu-email@exemplo.com]"""
    
    for paragraph in thanks_frame.paragraphs:
        paragraph.font.size = Pt(24)
        paragraph.font.color.rgb = CINZA_CLARO
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.space_after = Pt(12)
    
    # Salvar apresentação
    filename = "APRESENTACAO_TCC.pptx"
    prs.save(filename)
    print(f"✅ Apresentação criada com sucesso: {filename}")
    print(f"📊 Total de slides: {len(prs.slides)}")
    print("\n📝 Próximos passos:")
    print("1. Abra o arquivo APRESENTACAO_TCC.pptx")
    print("2. Substitua [Seu Nome Completo] pelo seu nome")
    print("3. Substitua [Nome do Orientador] pelo nome do orientador")
    print("4. Substitua [seu-email@exemplo.com] pelo seu email")
    print("5. Revise e ajuste conforme necessário")
    print("\n🎉 Boa sorte na sua defesa!")

if __name__ == "__main__":
    try:
        create_presentation()
    except ImportError:
        print("❌ Erro: Biblioteca python-pptx não encontrada")
        print("\n📦 Instalando python-pptx...")
        import subprocess
        subprocess.run([".venv\\Scripts\\python.exe", "-m", "pip", "install", "python-pptx"])
        print("\n✅ Instalação concluída! Execute o script novamente.")
