"""
Script para gerar documento Word COMPLETO da Etapa 3
Com todas as seções (1 a 15) e referências ABNT
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_complete_etapa3():
    """Cria documento completo da Etapa 3 com todas as seções e referências"""
    doc = Document()
    
    # Configurar estilos
    style = doc.styles['Normal']
    style.font.name = 'Arial'
    style.font.size = Pt(12)
    
    # CAPA
    title = doc.add_heading('ETAPA 3: DOCUMENTAÇÃO DE ENTREGA FINAL', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_heading('Sistema de Controle de Estoque - MVP', level=2)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Informações
    info = doc.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info.add_run('Instituição: ').bold = True
    info.add_run('UNIGRAN EAD\n')
    info.add_run('Curso: ').bold = True
    info.add_run('Bacharelado em Engenharia de Software\n')
    info.add_run('Aluno: ').bold = True
    info.add_run('Edilson Ortega Lencina\n')
    info.add_run('RA: ').bold = True
    info.add_run('[Seu RA]\n')
    info.add_run('Orientador: ').bold = True
    info.add_run('[Nome do Orientador]\n')
    info.add_run('Data: ').bold = True
    info.add_run('30/11/2025')
    
    doc.add_page_break()
    
    # SUMÁRIO
    doc.add_heading('SUMÁRIO', 1)
    sumario = [
        '1. IDENTIFICAÇÃO',
        '2. RESUMO DO PROJETO',
        '3. FUNCIONALIDADES IMPLEMENTADAS',
        '4. TECNOLOGIAS UTILIZADAS',
        '5. ARQUITETURA DO SISTEMA',
        '6. BANCO DE DADOS',
        '7. REQUISITOS DO SISTEMA',
        '8. MANUAL DE INSTALAÇÃO',
        '9. MANUAL DO USUÁRIO',
        '10. RESULTADOS DOS TESTES',
        '11. ATENDIMENTO AOS REQUISITOS DO TCC',
        '12. LIMITAÇÕES E TRABALHOS FUTUROS',
        '13. CONCLUSÃO',
        '14. REFERÊNCIAS',
        '15. ANEXOS'
    ]
    for item in sumario:
        doc.add_paragraph(item, style='List Number')
    
    doc.add_page_break()
    
    # 1. IDENTIFICAÇÃO
    doc.add_heading('1. IDENTIFICAÇÃO', 1)
    doc.add_paragraph('Instituição: Centro Universitário da Grande Dourados (UNIGRAN EAD)')
    doc.add_paragraph('Curso: Bacharelado em Engenharia de Software')
    doc.add_paragraph('Disciplina: Trabalho de Conclusão de Curso II')
    doc.add_paragraph('Aluno: Edilson Ortega Lencina')
    doc.add_paragraph('RA: [Seu RA]')
    doc.add_paragraph('Orientador: [Nome do Orientador]')
    doc.add_paragraph('Data de Entrega: 30/11/2025')
    
    # 2. RESUMO
    doc.add_heading('2. RESUMO DO PROJETO', 1)
    doc.add_paragraph(
        'O Sistema de Controle de Estoque é uma aplicação desktop desenvolvida em Python que permite '
        'gerenciar produtos, controlar movimentações, gerar relatórios e visualizar estatísticas de forma '
        'intuitiva e eficiente.'
    )
    doc.add_paragraph(
        'O sistema foi desenvolvido seguindo o conceito MVP (Mínimo Produto Viável), fornecendo todas as '
        'funcionalidades essenciais para resolver o problema de controle de estoque em pequenas e médias '
        'empresas, permitindo testes e futuros aprimoramentos.'
    )
    
    # 3. FUNCIONALIDADES
    doc.add_heading('3. FUNCIONALIDADES IMPLEMENTADAS', 1)
    
    doc.add_heading('3.1 Módulo de Autenticação', 2)
    doc.add_paragraph('✅ Login com validação de credenciais', style='List Bullet')
    doc.add_paragraph('✅ Cadastro de novos usuários', style='List Bullet')
    doc.add_paragraph('✅ Autocomplete de usuários', style='List Bullet')
    doc.add_paragraph('✅ Criptografia de senhas (hash)', style='List Bullet')

    doc.add_heading('3.2 Módulo de Produtos', 2)
    doc.add_paragraph('✅ Cadastro de produtos (nome, categoria, quantidade, preço)', style='List Bullet')
    doc.add_paragraph('✅ Busca e filtro de produtos', style='List Bullet')
    doc.add_paragraph('✅ Exclusão de produtos com confirmação', style='List Bullet')
    doc.add_paragraph('✅ Visualização em tabela organizada', style='List Bullet')

    doc.add_heading('3.3 Módulo Dashboard', 2)
    doc.add_paragraph('✅ Cards com estatísticas (Total, Valor, Estoque Baixo)', style='List Bullet')
    doc.add_paragraph('✅ Gráfico de movimentação anual (12 meses)', style='List Bullet')
    doc.add_paragraph('✅ Gráfico de movimentação mensal (5 semanas)', style='List Bullet')
    doc.add_paragraph('✅ Gráfico de movimentação semanal (7 dias)', style='List Bullet')

    doc.add_heading('3.4 Módulo de Relatórios', 2)
    doc.add_paragraph('✅ Geração de relatório em PDF', style='List Bullet')
    doc.add_paragraph('✅ Exportação de dados', style='List Bullet')
    doc.add_paragraph('✅ Envio por email (integração com Outlook)', style='List Bullet')
    doc.add_paragraph('✅ Compartilhamento via WhatsApp Web', style='List Bullet')

    doc.add_heading('3.5 Módulo de Histórico', 2)
    doc.add_paragraph('✅ Registro automático de todas as movimentações', style='List Bullet')
    doc.add_paragraph('✅ Rastreabilidade (data, hora, usuário, ação)', style='List Bullet')
    doc.add_paragraph('✅ Histórico imutável (somente leitura)', style='List Bullet')
    doc.add_paragraph('✅ Visualização em tabela', style='List Bullet')

    doc.add_heading('3.6 Funcionalidades Extras', 2)
    doc.add_paragraph('✅ Calendário interativo com feriados brasileiros', style='List Bullet')
    doc.add_paragraph('✅ Navegação entre meses', style='List Bullet')
    doc.add_paragraph('✅ Exibição de nomes de feriados em português', style='List Bullet')
    doc.add_paragraph('✅ Ícone personalizado da aplicação', style='List Bullet')
    doc.add_paragraph('✅ Tema dark profissional', style='List Bullet')
    
    # 4. TECNOLOGIAS
    doc.add_heading('4. TECNOLOGIAS UTILIZADAS', 1)
    doc.add_paragraph('• Python 3.11+', style='List Bullet')
    doc.add_paragraph('• CustomTkinter 5.2.0', style='List Bullet')
    doc.add_paragraph('• SQLite3', style='List Bullet')
    doc.add_paragraph('• Matplotlib 3.8.0', style='List Bullet')
    doc.add_paragraph('• ReportLab 4.0.7', style='List Bullet')
    doc.add_paragraph('• Holidays 0.35', style='List Bullet')
    doc.add_paragraph('• PyWin32 306', style='List Bullet')
    doc.add_paragraph('• Pillow', style='List Bullet')

    # 5. ARQUITETURA DO SISTEMA
    doc.add_heading('5. ARQUITETURA DO SISTEMA', 1)
    doc.add_heading('5.1 Padrão MVC', 2)
    doc.add_paragraph('O sistema utiliza o padrão MVC (Model-View-Controller) para separar as responsabilidades:')
    doc.add_paragraph('• Model: Gerencia o banco de dados e regras de negócio', style='List Bullet')
    doc.add_paragraph('• View: Interface gráfica com o usuário (CustomTkinter)', style='List Bullet')
    doc.add_paragraph('• Controller: Intermedia a comunicação entre Model e View', style='List Bullet')
    
    doc.add_heading('5.2 Estrutura de Pastas', 2)
    doc.add_paragraph('app/assets: Ícones e imagens')
    doc.add_paragraph('app/data: Lógica de banco de dados')
    doc.add_paragraph('app/ui: Telas e widgets')
    doc.add_paragraph('app/utils: Utilitários e relatórios')

    # 6. BANCO DE DADOS
    doc.add_heading('6. BANCO DE DADOS', 1)
    doc.add_paragraph('O sistema utiliza SQLite com três tabelas principais:')
    doc.add_paragraph('1. users: Armazena credenciais e dados de usuários')
    doc.add_paragraph('2. products: Armazena o inventário de produtos')
    doc.add_paragraph('3. history: Registra todas as movimentações para auditoria')

    # 7. REQUISITOS DO SISTEMA
    doc.add_heading('7. REQUISITOS DO SISTEMA', 1)
    doc.add_paragraph('• Sistema Operacional: Windows 10 ou superior')
    doc.add_paragraph('• Processador: Intel Core i3 ou equivalente')
    doc.add_paragraph('• Memória RAM: 4 GB')
    doc.add_paragraph('• Espaço em Disco: 500 MB')
    doc.add_paragraph('• Python: 3.11 ou superior')

    # 8. MANUAL DE INSTALAÇÃO
    doc.add_heading('8. MANUAL DE INSTALAÇÃO', 1)
    doc.add_paragraph('1. Instale o Python 3.11+ (marque "Add to PATH")')
    doc.add_paragraph('2. Crie um ambiente virtual: python -m venv .venv')
    doc.add_paragraph('3. Ative o ambiente: .venv\\Scripts\\activate')
    doc.add_paragraph('4. Instale as dependências: pip install -r requirements.txt')
    doc.add_paragraph('5. Execute o sistema: python main.py')

    # 9. MANUAL DO USUÁRIO
    doc.add_heading('9. MANUAL DO USUÁRIO', 1)
    doc.add_heading('9.1 Login e Cadastro', 2)
    doc.add_paragraph('Utilize a tela inicial para entrar ou criar uma nova conta.')
    doc.add_heading('9.2 Dashboard', 2)
    doc.add_paragraph('Visualize estatísticas e gráficos de movimentação logo após o login.')
    doc.add_heading('9.3 Produtos', 2)
    doc.add_paragraph('Adicione, edite, exclua e busque produtos na aba Produtos.')
    doc.add_heading('9.4 Relatórios', 2)
    doc.add_paragraph('Gere PDFs e envie por email ou WhatsApp na aba Relatórios.')

    # 10. RESULTADOS DOS TESTES
    doc.add_page_break()
    doc.add_heading('10. RESULTADOS DOS TESTES', 1)
    
    doc.add_heading('10.1 Testes Unitários', 2)
    doc.add_paragraph('• Total de Casos: 16', style='List Bullet')
    doc.add_paragraph('• Aprovados: 16', style='List Bullet')
    doc.add_paragraph('• Taxa de Sucesso: 100%', style='List Bullet')
    
    doc.add_heading('10.2 Teste de Usabilidade', 2)
    doc.add_paragraph('• Participantes: 5 usuários', style='List Bullet')
    doc.add_paragraph('• Nota Média: 4.8/5.0', style='List Bullet')
    doc.add_paragraph('• SUS Score: 88/100 (Excelente)', style='List Bullet')
    doc.add_paragraph('• Taxa de Conclusão: 100%', style='List Bullet')

    # 11. ATENDIMENTO AOS REQUISITOS DO TCC
    doc.add_heading('11. ATENDIMENTO AOS REQUISITOS DO TCC', 1)
    doc.add_paragraph('✅ Conceito MVP: Sistema funcional e testável')
    doc.add_paragraph('✅ Documentação Completa: TCC I e TCC II (Etapas 1, 2 e 3)')
    doc.add_paragraph('✅ Funcionalidades Definidas: 100% implementadas')
    doc.add_paragraph('✅ Feedback: Testes de usabilidade realizados')

    # 12. LIMITAÇÕES E TRABALHOS FUTUROS
    doc.add_heading('12. LIMITAÇÕES E TRABALHOS FUTUROS', 1)
    doc.add_heading('12.1 Limitações', 2)
    doc.add_paragraph('• Integração de email apenas com Outlook')
    doc.add_paragraph('• Sem backup automático em nuvem')
    doc.add_heading('12.2 Trabalhos Futuros', 2)
    doc.add_paragraph('• Versão Web')
    doc.add_paragraph('• App Mobile')
    doc.add_paragraph('• Integração com leitor de código de barras')
    
    # 13. CONCLUSÃO
    doc.add_page_break()
    doc.add_heading('13. CONCLUSÃO', 1)
    doc.add_paragraph(
        'O Sistema de Controle de Estoque foi desenvolvido com sucesso, atendendo a todos os requisitos '
        'especificados na documentação do TCC I. O sistema demonstrou excelente usabilidade nos testes '
        'realizados e está pronto para uso em ambiente de produção.'
    )
    
    doc.add_heading('Principais Conquistas:', 2)
    conquistas = [
        '✅ 100% das funcionalidades implementadas',
        '✅ 100% dos testes unitários aprovados',
        '✅ Excelente avaliação de usabilidade (88/100)',
        '✅ Interface moderna e profissional',
        '✅ Código organizado e documentado'
    ]
    for conquista in conquistas:
        doc.add_paragraph(conquista, style='List Bullet')
    
    doc.add_paragraph(
        '\nO projeto comprova a aplicação prática dos conhecimentos adquiridos ao longo do curso de '
        'Engenharia de Software e está pronto para apresentação à banca examinadora.'
    )
    
    # 14. REFERÊNCIAS (COMPLETAS EM ABNT)
    doc.add_page_break()
    doc.add_heading('14. REFERÊNCIAS', 1)
    
    # Linguagem e Frameworks
    p = doc.add_paragraph()
    p.add_run('Linguagem e Frameworks:\n\n').bold = True
    
    doc.add_paragraph(
        'PYTHON SOFTWARE FOUNDATION. Python Documentation. Versão 3.11. '
        'Disponível em: https://docs.python.org/3/. Acesso em: 30 nov. 2025.'
    )
    
    doc.add_paragraph(
        'SCHIMANSKY, Tom. CustomTkinter Documentation: A modern and customizable python UI-library '
        'based on Tkinter. Disponível em: https://github.com/TomSchimansky/CustomTkinter. '
        'Acesso em: 30 nov. 2025.'
    )
    
    # Bibliotecas
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Bibliotecas e Ferramentas:\n\n').bold = True
    
    doc.add_paragraph(
        'MATPLOTLIB DEVELOPMENT TEAM. Matplotlib: Visualization with Python. Versão 3.8.0. '
        'Disponível em: https://matplotlib.org/. Acesso em: 30 nov. 2025.'
    )
    
    doc.add_paragraph(
        'REPORTLAB. ReportLab PDF Library: The PDF library for Python. Versão 4.0.7. '
        'Disponível em: https://www.reportlab.com/. Acesso em: 30 nov. 2025.'
    )
    
    doc.add_paragraph(
        'PYTHON HOLIDAYS. Python Holidays: Generate and work with holidays in Python. Versão 0.35. '
        'Disponível em: https://pypi.org/project/holidays/. Acesso em: 30 nov. 2025.'
    )
    
    doc.add_paragraph(
        'PYTHON SOFTWARE FOUNDATION. PyWin32: Python for Windows Extensions. Versão 306. '
        'Disponível em: https://github.com/mhammond/pywin32. Acesso em: 30 nov. 2025.'
    )
    
    doc.add_paragraph(
        'PILLOW. Pillow (PIL Fork): The friendly PIL fork. '
        'Disponível em: https://python-pillow.org/. Acesso em: 30 nov. 2025.'
    )
    
    doc.add_paragraph(
        'SQLITE. SQLite Documentation: SQL Database Engine. '
        'Disponível em: https://www.sqlite.org/docs.html. Acesso em: 30 nov. 2025.'
    )
    
    # Normas ABNT
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Normas Técnicas:\n\n').bold = True
    
    doc.add_paragraph(
        'ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 14724: Informação e documentação - '
        'Trabalhos acadêmicos - Apresentação. Rio de Janeiro: ABNT, 2011.'
    )
    
    doc.add_paragraph(
        'ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 6023: Informação e documentação - '
        'Referências - Elaboração. Rio de Janeiro: ABNT, 2018.'
    )
    
    doc.add_paragraph(
        'ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 10520: Informação e documentação - '
        'Citações em documentos - Apresentação. Rio de Janeiro: ABNT, 2002.'
    )
    
    # Livros
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Livros e Metodologias:\n\n').bold = True
    
    doc.add_paragraph(
        'PRESSMAN, Roger S.; MAXIM, Bruce R. Engenharia de Software: Uma Abordagem Profissional. '
        '8. ed. Porto Alegre: AMGH Editora, 2016. 968 p.'
    )
    
    doc.add_paragraph(
        'SOMMERVILLE, Ian. Engenharia de Software. 10. ed. São Paulo: Pearson Education do Brasil, '
        '2018. 568 p.'
    )
    
    doc.add_paragraph(
        'GAMMA, Erich et al. Padrões de Projeto: Soluções reutilizáveis de software orientado a objetos. '
        'Tradução de Luiz A. Meirelles Salgado. Porto Alegre: Bookman, 2000. 364 p.'
    )
    
    doc.add_paragraph(
        'FOWLER, Martin. UML Essencial: Um Breve Guia para Linguagem de Modelagem de Objetos Padrão. '
        '3. ed. Porto Alegre: Bookman, 2005. 160 p.'
    )
    
    # Usabilidade
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Usabilidade e Testes:\n\n').bold = True
    
    doc.add_paragraph(
        'NIELSEN, Jakob. Usability Engineering. San Francisco: Morgan Kaufmann Publishers, 1993. 362 p.'
    )
    
    doc.add_paragraph(
        'BROOKE, John. SUS: A Quick and Dirty Usability Scale. In: JORDAN, Patrick W. et al. (Ed.). '
        'Usability Evaluation in Industry. London: Taylor & Francis, 1996. p. 189-194.'
    )
    
    doc.add_paragraph(
        'KRUG, Steve. Não me faça pensar: Uma abordagem de bom senso à usabilidade na web. '
        '2. ed. Rio de Janeiro: Alta Books, 2006. 201 p.'
    )
    
    # Desenvolvimento
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Desenvolvimento de Software:\n\n').bold = True
    
    doc.add_paragraph(
        'MARTIN, Robert C. Código Limpo: Habilidades Práticas do Agile Software. '
        'Rio de Janeiro: Alta Books, 2009. 425 p.'
    )
    
    doc.add_paragraph(
        'BECK, Kent. Test Driven Development: By Example. Boston: Addison-Wesley Professional, '
        '2002. 240 p.'
    )
    
    # Regulamento
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Regulamento e Documentação Institucional:\n\n').bold = True
    
    doc.add_paragraph(
        'CENTRO UNIVERSITÁRIO DA GRANDE DOURADOS. Regulamento do Trabalho de Conclusão de Curso '
        'do Curso de Bacharelado em Engenharia de Software Modalidade Ensino a Distância. '
        'Dourados: UNIGRAN EAD, 2025.'
    )
    
    # Artigos
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Artigos e Publicações:\n\n').bold = True
    
    doc.add_paragraph(
        'RIES, Eric. The Lean Startup: How Today\'s Entrepreneurs Use Continuous Innovation to Create '
        'Radically Successful Businesses. New York: Crown Business, 2011. 336 p.'
    )
    
    doc.add_paragraph(
        'BECK, Kent et al. Manifesto for Agile Software Development. Agile Alliance, 2001. '
        'Disponível em: https://agilemanifesto.org/. Acesso em: 30 nov. 2025.'
    )
    
    # 15. ANEXOS
    doc.add_page_break()
    doc.add_heading('15. ANEXOS', 1)
    doc.add_paragraph('Anexo A: Código-Fonte')
    doc.add_paragraph('Anexo B: Banco de Dados')
    doc.add_paragraph('Anexo C: Documentação de Testes')
    doc.add_paragraph('Anexo D: Apresentação')
    
    # Assinaturas
    doc.add_page_break()
    doc.add_paragraph('\n\n')
    doc.add_paragraph('Assinatura do Aluno: _________________________')
    doc.add_paragraph('Data: 30/11/2025')
    doc.add_paragraph('\n')
    doc.add_paragraph('Aprovação do Orientador: _________________________')
    doc.add_paragraph('Data: ___/___/2025')
    
    # Declaração
    doc.add_page_break()
    doc.add_heading('DECLARAÇÃO DE AUTENTICIDADE', 1)
    doc.add_paragraph(
        'Eu, Edilson Ortega Lencina, declaro que este Trabalho de Conclusão de Curso é resultado de '
        'minha própria pesquisa e desenvolvimento, e que todas as fontes consultadas foram devidamente '
        'citadas conforme as normas da ABNT.'
    )
    doc.add_paragraph(
        'Declaro ainda que o código-fonte desenvolvido é de minha autoria e que não houve plágio ou '
        'contrafação de trabalhos de terceiros.'
    )
    doc.add_paragraph('\n')
    doc.add_paragraph('Assinatura: _________________________')
    doc.add_paragraph('Data: 30/11/2025')
    
    # Salvar
    filename = 'TCC_ETAPA3_ENTREGA_FINAL.docx'
    doc.save(filename)
    print(f'✅ Criado: {filename}')
    return filename

def main():
    print("="*60)
    print("GERADOR DE DOCUMENTO WORD - ETAPA 3 COMPLETO")
    print("Com Referências ABNT e Todas as Seções")
    print("="*60)
    
    try:
        print("📄 Gerando documento completo...")
        doc = create_complete_etapa3()
        print(f"✅ SUCESSO! Arquivo criado: {doc}")
        print("🎉 Documento pronto com todas as seções e referências!")
    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    main()
