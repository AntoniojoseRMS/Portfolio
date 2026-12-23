"""Gera en.html a partir de index.html. Correr depois de cada mudança no index: python3 traduzir.py
Falha se um texto da lista já não existir no index.html, para a versão inglesa não ficar desatualizada."""
import re

# Os avisos que chegam ao António (ntfy, e-mail, Telegram) ficam em português de propósito.
# Usar sempre o apóstrofo ’ no inglês: o ' fecha as strings do JavaScript.
T = [
  # cabeçalho
  ('<html lang="pt-br">', '<html lang="en">'),
  ('Portfólio de António Salvador, Suporte de TI → Cibersegurança: experiência, certificações, formação, projetos e contacto.', 'Portfolio of António Salvador, IT Support → Cybersecurity: experience, certifications, education, projects and contact.'),
  ('<link rel="canonical" href="https://antoniojoserms.github.io/Portfolio/"/>', '<link rel="canonical" href="https://antoniojoserms.github.io/Portfolio/en.html"/>'),
  ('content="pt_BR"', 'content="en_US"'),
  ('property="og:url" content="https://antoniojoserms.github.io/Portfolio/"', 'property="og:url" content="https://antoniojoserms.github.io/Portfolio/en.html"'),
  ('António Salvador — Suporte de TI → Cibersegurança', 'António Salvador — IT Support → Cybersecurity'),
  ('content="Experiência, certificações, formação, projetos e contacto."', 'content="Experience, certifications, education, projects and contact."'),
  ('Portfolio/og.png', 'Portfolio/og-en.png'),
  ('<a id="lang" href="en.html" hreflang="en" lang="en" aria-label="English version">EN</a>', '<a id="lang" href="./" hreflang="pt-BR" lang="pt-BR" aria-label="Versão em português">PT</a>'),
  # aviso e menu
  ('<span>PRIVACIDADE</span>', '<span>PRIVACY</span>'), ('fechar ✕', 'close ✕'),
  ('O site avisa o António da visita (estado, operadora e aparelho, sem o IP) e do que fizer aqui: cliques, comandos e perguntas ao JARVIS.', 'This site tells António about your visit (state, internet provider and device, not your IP) and what you do here: clicks, commands and questions to JARVIS.'),
  ('aria-label="Secções"', 'aria-label="Sections"'),
  ('#p-exp">Experiência', '#p-exp">Experience'), ('#p-proj">Projetos', '#p-proj">Projects'), ('#p-certs">Certificações', '#p-certs">Certifications'), ('#p-edu">Formação', '#p-edu">Education'), ('#p-links">Contactos', '#p-links">Contact'),
  # perfil
  ('SUPORTE DE TI → CIBERSEGURANÇA', 'IT SUPPORT → CYBERSECURITY'),
  ('Mais de 6 anos em suporte técnico, infraestrutura e administração de sistemas, hoje com foco em cibersegurança. Atendimento em português, espanhol e inglês.', 'Over 6 years in technical support, infrastructure and systems administration, now focused on cybersecurity. Support in Portuguese, Spanish and English.'),
  ('>Falar comigo<', '>Contact me<'), ('>Ver projetos<', '>View projects<'),
  ('href="CV-Antonio-Salvador.pdf" download>Baixe o currículo do António aqui', 'href="CV-Antonio-Salvador-EN.pdf" download>Download António’s CV'),
  ('Foto de António Salvador', 'Photo of António Salvador'),
  ('>anos em TI<', '>years in IT<'), ('class="sl">projetos', 'class="sl">projects'), ('class="sl">certificações', 'class="sl">certifications'), ('class="sl">idiomas', 'class="sl">languages'),
  # experiência
  ('class="sec">Experiência', 'class="sec">Experience'),
  ('Fev 2023 – atual', 'Feb 2023 – present'), ('Ago 2022 – Dez 2022', 'Aug 2022 – Dec 2022'), ('Mar 2020 – Mai 2021', 'Mar 2020 – May 2021'), ('Jun 2019 – Fev 2020', 'Jun 2019 – Feb 2020'), ('Jan 2018 – Mai 2019', 'Jan 2018 – May 2019'),
  ('Analista de Suporte Trilíngue Pleno', 'Mid-Level Trilingual Support Analyst'), ('Analista de Service Desk Trilíngue', 'Trilingual Service Desk Analyst'),
  ('Suporte de TI Nível 1', 'Level 1 IT Support'), ('Suporte de TI Nível 2', 'Level 2 IT Support'), ('Estagiário de Suporte de TI', 'IT Support Intern'),
  ('· cliente Philip', '· client: Philip'), ('· cliente BD', '· client: BD'), ('>Andrade Maia Advogados<', '>Andrade Maia Advogados (law firm)<'),
  ('Atendimento remoto a utilizadores corporativos em português, espanhol e inglês. Diagnóstico e escalonamento no ServiceNow, Office 365 e Windows Server.', 'Remote support for corporate users in Portuguese, Spanish and English. Troubleshooting and escalation in ServiceNow, Office 365 and Windows Server.'),
  ('Active Directory, Office e suporte inicial SAP.', 'Active Directory, Office and first-line SAP support.'),
  ('Active Directory, Office, LibreOffice, hardware e redes.', 'Active Directory, Office, LibreOffice, hardware and networking.'),
  ('Atendimento a clientes, testes de software e fluxogramas técnicos.', 'Customer support, software testing and technical flowcharts.'),
  ('Suporte a utilizadores internos, Active Directory e redes.', 'Internal user support, Active Directory and networking.'),
  # projetos
  ('Projetos em destaque', 'Featured projects'), ('Ver todos os projetos', 'View all projects'), ('// Projetos no GitHub //', '// Projects on GitHub //'),
  ('Filtrar por linguagem', 'Filter by language'), ('Carregando projetos', 'Loading projects'),
  ('JMJ Coreia 2027 — Peregrinação', 'WYD Korea 2027 — Pilgrimage'),
  ('Painel de acompanhamento de pagamentos de peregrinos para a Jornada Mundial da Juventude Seul 2027. Gestão de carnês, parcelas e resumo geral por peregrino.', "Dashboard tracking pilgrims’ payments for World Youth Day Seoul 2027. Manages payment plans and instalments, with a summary per pilgrim."),
  ('Simulador de Phishing', 'Phishing Simulator'), ('Treino de conscientização: caixa de entrada simulada, verificador de URLs suspeitas e de força de senha.', 'Awareness training: simulated inbox, suspicious URL checker and password strength checker.'),
  ("'Gerador de Hash'", "'Hash Generator'"), ('MD5, SHA-1, SHA-256 e SHA-512 calculados 100% no navegador.', 'MD5, SHA-1, SHA-256 and SHA-512 computed 100% in the browser.'),
  ("'Gerador de Senhas'", "'Password Generator'"), ('Senhas aleatórias com medidor de força em bits, geradas 100% localmente.', 'Random passwords with a strength meter in bits, generated 100% locally.'),
  ('⌥ Ver Código', '⌥ View Code'), ('▶ Ver ao Vivo', '▶ Live Demo'), ('Atualizado: ', 'Updated: '), ("toLocaleDateString('pt-BR'", "toLocaleDateString('en-US'"),
  ('Sem descrição.', 'No description.'), ('Nenhum projeto encontrado.', 'No projects found.'), ('Não foi possível carregar repositórios GitHub.', 'Could not load the GitHub repositories.'), ("|| 'Todos'", "|| 'All'"),
  # certificações e formação
  ('class="sec">Certificações', 'class="sec">Certifications'), ('Ver todas as certificações', 'View all certifications'), ('Mostrar menos', 'Show less'), ('▸ VER CREDENCIAL', '▸ VIEW CREDENTIAL'),
  ('Analista SOC na Era da IA', 'SOC Analyst in the Age of AI'), ('Perícia Digital, Investigação e Prevenção a Fraudes na Era da IA', 'Digital Forensics, Investigation and Fraud Prevention in the Age of AI'),
  ('Cibersegurança para Profissionais de TI', 'Cybersecurity for IT Professionals'), ('Segurança em Linux', 'Linux Security'), ('Introdução ao Sistema Operacional Linux', 'Introduction to the Linux Operating System'),
  ('Hacker Ético Profissional com Kali Linux v2023', 'Professional Ethical Hacker with Kali Linux v2023'), ('Redes TCP/IP', 'TCP/IP Networking'),
  ('IBSEC - Instituto Brasileiro de Cibersegurança', 'IBSEC - Brazilian Cybersecurity Institute'),
  ('jul. 2026', 'Jul 2026'), ('fev. 2026', 'Feb 2026'), ('mai. 2026', 'May 2026'), ('jan. 2026', 'Jan 2026'), ('mai. 2023', 'May 2023'), ('mai. 2022', 'May 2022'),
  ('Formação académica</h2>', 'Education</h2>'), ('MBA em Cybersecurity e Cybercrimes', 'MBA in Cybersecurity and Cybercrime'), ('Análise e Desenvolvimento de Sistemas', 'Systems Analysis and Development'),
  ('Mai 2024', 'May 2024'), ('Pós-graduação', 'Postgraduate'), ('Bacharelado', 'Undergraduate degree'), ('Concluído', 'Completed'),
  ('Contactos e redes', 'Contact and social'), ('class="li-name">E-mail', 'class="li-name">Email'),
  # JARVIS
  ('Conversa com o JARVIS', 'Chat with JARVIS'), ('Assistente virtual do António — online', "António’s virtual assistant — online"), ('Fechar conversa', 'Close chat'),
  ('Bah, tchê! Eu sou o JARVIS, o assistente do António. Pergunta à vontade sobre a carreira dele, o cargo atual, as certificações, os idiomas ou a formação — ou deixa um recado pra ele.', "Hi! I’m JARVIS, António’s assistant. Ask me anything about his career, current role, certifications, languages or education — or leave him a message."),
  ('Qual é o cargo atual dele?', 'What is his current role?'), ('Quais certificações ele tem?', 'What certifications does he have?'), ('Quais idiomas ele fala?', 'What languages does he speak?'), ('Qual a formação acadêmica dele?', 'What is his educational background?'),
  ('</ion-icon> Cargo atual', '</ion-icon> Current role'), ('</ion-icon> Certificações', '</ion-icon> Certifications'), ('</ion-icon> Idiomas', '</ion-icon> Languages'), ('</ion-icon> Formação', '</ion-icon> Education'),
  ('JARVIS ESTÁ PROCESSANDO', 'JARVIS IS PROCESSING'), ('Pergunta para o JARVIS', 'Question for JARVIS'), ('Pergunte algo ao JARVIS...', 'Ask JARVIS something...'), ('aria-label="Enviar"', 'aria-label="Send"'),
  ('Perguntar ao JARVIS', 'Ask JARVIS'),
  ('Bah, deu um branco aqui e não consegui responder. Pergunta de novo?', "Sorry, I couldn’t come up with an answer. Could you ask again?"),
  ('Se quiseres que o António fale contigo, deixa teu contato no botão "Deixar recado" aqui embaixo. É opcional, tchê!', 'If you would like António to get in touch, leave your contact details using the "Leave a message" button below. It is optional.'),
  ('Barbaridade, o JARVIS rateou e tá fora do ar agora. Deixa um recado no botão aqui embaixo ou fala direto com o António.', 'JARVIS is unavailable right now. Leave a message using the button below or contact António directly.'),
  # recado
  ('Deixar recado para o António', 'Leave a message for António'), ('Seu nome (obrigatório)', 'Your name (required)'), ('Seu e-mail (obrigatório)', 'Your email (required)'), ('Seu celular com DDD (obrigatório)', 'Your phone with country code (required)'),
  ('Escreva sua mensagem...', 'Write your message...'), ('>Enviar recado<', '>Send message<'),
  ('Preencha o seu nome.', 'Please enter your name.'), ('Preencha um e-mail válido.', 'Please enter a valid email.'), ('Preencha o celular com DDD.', 'Please enter your phone with country code.'), ('Escreva uma mensagem antes de enviar.', 'Please write a message before sending.'),
  ('Enviando...', 'Sending...'), ('Recado enviado! Obrigado.', 'Message sent! Thank you.'), ('Falha ao enviar. Tente novamente.', 'Could not send. Please try again.'),
  ('n >= 10 && n <= 13', 'n >= 8 && n <= 15'),  # números internacionais
  # terminal
  ('Sistema inicializado. Operador identificado:', 'System initialized. Operator identified:'), ('Digite <span', 'Type <span'), ('para ver os comandos disponíveis.', 'to see the available commands.'),
  ('║  COMANDOS DISPONÍVEIS                ║', '║  AVAILABLE COMMANDS                  ║'), ('→ perfil do operador', '→ operator profile'), ('→ stack técnico', '→ tech stack'), ('→ canais de contacto', '→ contact channels'),
  ('→ listar certificações (vai ao painel)', '→ list certifications (goes to section)'), ('→ formação académica (vai ao painel)', '→ education (goes to section)'), ('→ listar links', '→ list links'), ('→ estado do sistema', '→ system status'), ('→ alternar modo matrix', '→ toggle matrix mode'), ('→ limpar terminal', '→ clear terminal'),
  ('OPERADOR IDENTIFICADO', 'OPERATOR IDENTIFIED'), ('  Nome    :', '  Name    :'), ('  Função  : Suporte de TI → Cibersegurança', '  Role    : IT Support → Cybersecurity'), ('  Base    : Brasil', '  Based in: Brazil'), ('  Foco    :', '  Focus   :'), ('  E-mail  :', '  Email   :'), ('ACESSO CONCEDIDO', 'ACCESS GRANTED'),
  ('STACK TÉCNICO', 'TECH STACK'), ('  Cibersegurança     [', '  Cybersecurity      ['), ('  Análise de Sistemas[', '  Systems Analysis   ['), ('TOTAL CERTIFICAÇÕES: 13 | DIPLOMAS: 3', 'TOTAL CERTIFICATIONS: 13 | DEGREES: 3'),
  ('CANAIS DE CONTACTO', 'CONTACT CHANNELS'), ('  E-mail    →', '  Email     →'), ('  Ameaças  : NENHUMA DETECTADA', '  Threats  : NONE DETECTED'), ('TODOS OS SISTEMAS NOMINAIS', 'ALL SYSTEMS NOMINAL'),
  ('A mostrar certificações...', 'Showing certifications...'), ('A mostrar formação académica...', 'Showing education...'), ('Modo matrix ', 'Matrix mode '), ("'ATIVADO' : 'DESATIVADO'", "'ON' : 'OFF'"), ("Dica: tente 'help'", "Tip: try 'help'"),
]

html = open('index.html', encoding='utf-8').read()
faltam = [pt for pt, _ in T if pt not in html]
if faltam:
    raise SystemExit('Textos que já não existem no index.html:\n' + '\n'.join(faltam))
# Uma só passagem, com os textos mais longos primeiro, para nada ser traduzido duas vezes.
mapa = dict(T)
html = re.sub('|'.join(re.escape(pt) for pt in sorted(mapa, key=len, reverse=True)), lambda m: mapa[m[0]], html)
open('en.html', 'w', encoding='utf-8').write(html)
