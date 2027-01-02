# Gera loja/index.html a partir do catálogo abaixo (preços/links = produtos já publicados no Eduzz).
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
pag = json.load(open(os.path.join(HERE, "img", "_paginas.json"), encoding="utf-8"))
CHK = "https://chk.eduzz.com/"
WA = "https://wa.me/5545999699444?text="

# slug, título curto, grupo, eduzz código checkout (None = em breve), preço, subtítulo, imagens(4 ou 2)
P = [
 ("matematica", "Matemática", "pss", "xsjteswd", 15, "Conteúdo específico do cargo de Professor de Matemática."),
 ("conhecimentos-basicos", "Conhecimentos Básicos", "pss", "yoeghnxb", 10, "Para todos os cargos do PSS: base comum cobrada na prova."),
 ("pedagogo", "Pedagogo", "pss", "w6tud6n2", 15, "Conteúdo específico do cargo de Pedagogo."),
 ("educacao-especial", "Educação Especial / Inclusiva", "pss", "466hxqqa", 15, "Educação inclusiva e atendimento educacional especializado."),
 ("lingua-inglesa", "Língua Inglesa", "pss", "rfeeo7ig", 15, "Versão normal e versão JUMBO (letra grande)."),
 ("geografia", "Geografia", "pss", "ktkzb34d", 15, "Conteúdo específico do cargo de Professor de Geografia."),
 ("historia", "História", "pss", "xi3bwjtm", 15, "Conteúdo específico do cargo de Professor de História."),
 ("artes", "Artes", "pss", "tgbaqcig", 15, "Conteúdo específico do cargo de Professor de Artes."),
 ("gestao-negocios", "Administração, Gestão e Negócios", "pss", "lbgwlvz3", 15, "Conteúdo do eixo Gestão e Negócios."),
 ("lingua-portuguesa", "Língua Portuguesa", "pss", "ndhizctf", 15, "Conteúdo específico do cargo de Professor de Língua Portuguesa."),
 ("educacao-fisica", "Educação Física", "pss", "zsa3iutj", 15, "Conteúdo específico do cargo de Professor de Educação Física."),
 ("quimica", "Química", "pss", "jg3vxafi", 15, "Conteúdo específico do cargo de Professor de Química."),
 ("informacao-comunicacao", "Informação e Comunicação", "pss", None, 20, "Eixo Informação e Comunicação."),
 ("simulado-matematica", "Simulado de Matemática", "pss", "linutiqk", 10, "Questões para treinar com o estilo da prova."),
 ("pedagogo-abaetetuba", "Pedagogo · Abaetetuba-PA", "outros", "x3khho43", 20, "Apostila completa para a Prefeitura de Abaetetuba-PA 2026."),
 ("cisop-artesao", "Artesão", "cisop", "d2w5agmt", 15, "CISOP Cascavel 2026 · concurso do Consórcio Intermunicipal de Saúde do Oeste do Paraná · banca Fafipa · prova 18/10/2026."),
 ("cisop-agente-administrativo", "Agente Administrativo", "cisop", "4loe6tq7", 15, "CISOP Cascavel 2026 · concurso do Consórcio Intermunicipal de Saúde do Oeste do Paraná · banca Fafipa · prova 18/10/2026."),
 ("cisop-tecnico-enfermagem", "Técnico em Enfermagem", "cisop", "afuewgiv", 15, "CISOP Cascavel 2026 · concurso do Consórcio Intermunicipal de Saúde do Oeste do Paraná · banca Fafipa · prova 18/10/2026."),
 ("cisop-monitor-biblioteca", "Monitor de Biblioteca", "prefeitura", "njnvex3v", 20, "Prefeitura de Cascavel 2026 · teste seletivo · banca Fafipa · prova 29/11/2026."),
 ("cisop-professor-ed-infantil", "Professor de Educação Infantil", "prefeitura", "enxexhh2", 20, "Prefeitura de Cascavel 2026 · teste seletivo · banca Fafipa · prova 29/11/2026."),
 ("cisop-professor-temporario", "Professor Temporário", "prefeitura", "55drvhe3", 20, "Prefeitura de Cascavel 2026 · teste seletivo · banca Fafipa · prova 29/11/2026."),
 ("concurso-professor-anos-iniciais-2027", "Apostila + Simulados Professor Anos Iniciais", "cascavel2027", "hxhc3oll", 20, "Concurso público da Prefeitura de Cascavel, edital 440/2026, banca Fafipa, prova em 28/02/2027. Apostila no edital, com resumos e questões com gabarito comentado; redação com modelos e folhas; uma apostila por disciplina (Português, Matemática, História, Geografia e Ciências); simulados com gabarito. São 60 questões para treinar (30 comentadas e 30 com gabarito). PDF colorido, com versões em alto contraste e preto e branco. 146 páginas. Cargo de Professor 20h: remuneração de R$ 2.808,84 a R$ 3.738,59 no edital."),
 ("concurso-professor-ed-infantil-2027", "Apostila + Simulados Professor de Educação Infantil", "cascavel2027", "ui6lyxnx", 20, "Concurso público da Prefeitura de Cascavel, edital 440/2026, banca Fafipa, prova em 28/02/2027. Apostila no edital, com resumos e questões com gabarito comentado, incluindo higiene, primeiros socorros e cuidados infantis; redação com modelos e folhas; uma apostila por disciplina (Português, Matemática, História, Geografia e Ciências); simulados com gabarito. São 60 questões para treinar (30 comentadas e 30 com gabarito). PDF colorido, com versões em alto contraste e preto e branco. 146 páginas. Cargo de Professor de Educação Infantil 40h: remuneração de R$ 4.255,90 a R$ 7.477,16 no edital."),
 ("volume-cone", "Matemática · Volume do Cone · 9º ano", "reforco", "39YN13DQWO", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-cubo", "Matemática · Volume do Cubo · 9º ano", "reforco", "E9OG7NO5WB", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-paralelepipedo", "Matemática · Volume do Paralelepípedo · 9º ano", "reforco", "R9JXP1J80X", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-prisma", "Matemática · Volume do Prisma · 9º ano", "reforco", "KW8Z5RKD01", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-esfera", "Matemática · Volume da Esfera · 9º ano", "reforco", "7WXGXJQY0A", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-piramide", "Matemática · Volume da Pirâmide · 9º ano", "reforco", "KW8Z557B01", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-cilindro", "Matemática · Volume do Cilindro (com π) · 9º ano", "reforco", "G92KQR5KWE", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("volume-cubo-bloco-prisma", "Matemática · Volume — Cubo, Bloco e Prisma · 9º ano", "reforco", "G96RY725W1", 5, "Atividade de volume com figuras, fórmulas e gabarito. A4 pronto para imprimir."),
 ("se-liga-6", "Se Liga 2026 · Matemática — 6º ano + Extraordinário", "reforco", "797Z4NGV0E", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-7", "Se Liga 2026 · Matemática — 7º ano + Extraordinário", "reforco", "8WPNKR3Y0P", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-8", "Se Liga 2026 · Matemática — 8º ano + Extraordinário", "reforco", "89AX8YDG0D", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-9", "Se Liga 2026 · Matemática — 9º ano + Extraordinário", "reforco", "60E2KY73W3", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-1em", "Se Liga 2026 · Matemática — 1ª série EM + Extraordinário", "reforco", "Z0B1XY879A", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-2em", "Se Liga 2026 · Matemática — 2ª série EM + Extraordinário", "reforco", "E9OG7N4KWB", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-3em", "Se Liga 2026 · Matemática — 3ª série EM + Extraordinário", "reforco", "KW8Z5RAO01", 10, "Revisão para as avaliações finais + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões de múltipla escolha cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-rec-6", "Se Liga 2026 · Recomposição da Aprendizagem Matemática — 6º ano + Extraordinário", "reforco", "ewygs2fm", 10, "Recomposição de aprendizagem + versão extraordinária, com gabarito e resoluções. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), resumos por conteúdo e versões letra grande, letra gigante e alto contraste. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-rec-9", "Se Liga 2026 · Recomposição da Aprendizagem Matemática — 9º ano + Extraordinário", "reforco", "76y5bn6u", 10, "Recomposição de aprendizagem + versão extraordinária, com gabarito e resoluções. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), resumos por conteúdo e versões letra grande, letra gigante e alto contraste. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("se-liga-rec-3em", "Se Liga 2026 · Recomposição da Aprendizagem Matemática — 3ª série EM + Extraordinário", "reforco", "6W4GKD7A0Z", 10, "Recomposição de aprendizagem para a 3ª série do Ensino Médio + versão extraordinária, com gabarito e resoluções. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), resumos por conteúdo e versões letra grande, letra gigante e alto contraste. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ing-6", "Se Liga 2026 · Inglês — 6º ano + Extraordinário", "reforco", "wynaexwc", 10, "Revisão para as avaliações finais de Inglês + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º) , resumos por conteúdo e versões letra grande, letra gigante e alto contraste."),
 ("ing-8", "Se Liga 2026 · Inglês — 8º ano + Extraordinário", "reforco", "atbwmskj", 10, "Revisão para as avaliações finais de Inglês + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º) , resumos por conteúdo e versões letra grande, letra gigante e alto contraste."),
 ("ing-7", "Se Liga 2026 · Inglês — 7º ano + Extraordinário", "reforco", "39VK3Q77WR", 10, "Revisão para as avaliações finais de Inglês + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º) , resumos por conteúdo e versões letra grande, letra gigante e alto contraste."),
 ("ing-9", "Se Liga 2026 · Inglês — 9º ano + Extraordinário", "reforco", "39YN3EGPWO", 10, "Revisão para as avaliações finais de Inglês + versão extraordinária, com gabarito. Inclui também 3 cadernos por trimestre (1º, 2º e 3º) , resumos por conteúdo e versões letra grande, letra gigante e alto contraste."),
 ("ef-6", "Se Liga 2026 · Educação Financeira — 6º ano", "reforco", "E0DK782N91", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ef-7", "Se Liga 2026 · Educação Financeira — 7º ano", "reforco", "E9OG7ADAWB", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ef-8", "Se Liga 2026 · Educação Financeira — 8º ano", "reforco", "7WXGXYE40A", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ef-9", "Se Liga 2026 · Educação Financeira — 9º ano", "reforco", "8017J1G607", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ef-1em", "Se Liga 2026 · Educação Financeira — 1ª série EM", "reforco", "Q9N216B101", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ef-2em", "Se Liga 2026 · Educação Financeira — 2ª série EM", "reforco", "D0R8G3769Y", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("ef-3em", "Se Liga 2026 · Educação Financeira — 3ª série EM", "reforco", "89AX8BEG0D", 10, "25 questões (20 objetivas + 5 discursivas) com gabarito oficial e resoluções. A4 pronto para imprimir. Inclui também 3 cadernos por trimestre (1º, 2º e 3º), com 20 questões cada. NOVO: pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre, com glossário e gabarito."),
 ("caca-se-liga-6", "Caça-palavras Se Liga 2026 · Matemática — 6º ano", "reforco", "797Z4NGV0E", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 6º ano (Av125)."),
 ("caca-se-liga-7", "Caça-palavras Se Liga 2026 · Matemática — 7º ano", "reforco", "8WPNKR3Y0P", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 7º ano (Av126)."),
 ("caca-se-liga-8", "Caça-palavras Se Liga 2026 · Matemática — 8º ano", "reforco", "89AX8YDG0D", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 8º ano (Av127)."),
 ("caca-se-liga-9", "Caça-palavras Se Liga 2026 · Matemática — 9º ano", "reforco", "60E2KY73W3", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 9º ano (Av128)."),
 ("caca-se-liga-1em", "Caça-palavras Se Liga 2026 · Matemática — 1ª série EM", "reforco", "Z0B1XY879A", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 1ª série EM (Av122)."),
 ("caca-se-liga-2em", "Caça-palavras Se Liga 2026 · Matemática — 2ª série EM", "reforco", "E9OG7N4KWB", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 2ª série EM (Av123)."),
 ("caca-se-liga-3em", "Caça-palavras Se Liga 2026 · Matemática — 3ª série EM", "reforco", "KW8Z5RAO01", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Matemática — 3ª série EM (Av124)."),
 ("caca-se-liga-rec-6", "Caça-palavras Se Liga 2026 · Recomposição da Aprendizagem Matemática — 6º ano", "reforco", "ewygs2fm", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Recomposição da Aprendizagem Matemática — 6º ano (Av144)."),
 ("caca-se-liga-rec-9", "Caça-palavras Se Liga 2026 · Recomposição da Aprendizagem Matemática — 9º ano", "reforco", "76y5bn6u", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Recomposição da Aprendizagem Matemática — 9º ano (Av145)."),
 ("caca-se-liga-rec-3em", "Caça-palavras Se Liga 2026 · Recomposição da Aprendizagem Matemática — 3ª série EM", "reforco", "6W4GKD7A0Z", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Recomposição da Aprendizagem Matemática — 3ª série EM (Av181)."),
 ("caca-ef-6", "Caça-palavras Se Liga 2026 · Educação Financeira — 6º ano", "reforco", "E0DK782N91", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 6º ano (Av146)."),
 ("caca-ef-7", "Caça-palavras Se Liga 2026 · Educação Financeira — 7º ano", "reforco", "E9OG7ADAWB", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 7º ano (Av147)."),
 ("caca-ef-8", "Caça-palavras Se Liga 2026 · Educação Financeira — 8º ano", "reforco", "7WXGXYE40A", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 8º ano (Av148)."),
 ("caca-ef-9", "Caça-palavras Se Liga 2026 · Educação Financeira — 9º ano", "reforco", "8017J1G607", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 9º ano (Av149)."),
 ("caca-ef-1em", "Caça-palavras Se Liga 2026 · Educação Financeira — 1ª série EM", "reforco", "Q9N216B101", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 1ª série EM (Av150)."),
 ("caca-ef-2em", "Caça-palavras Se Liga 2026 · Educação Financeira — 2ª série EM", "reforco", "D0R8G3769Y", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 2ª série EM (Av151)."),
 ("caca-ef-3em", "Caça-palavras Se Liga 2026 · Educação Financeira — 3ª série EM", "reforco", "89AX8BEG0D", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Educação Financeira — 3ª série EM (Av152)."),
 ("caca-ing-6", "Caça-palavras Se Liga 2026 · Inglês — 6º ano", "reforco", "wynaexwc", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário em português e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Inglês — 6º ano (Av174)."),
 ("caca-ing-7", "Caça-palavras Se Liga 2026 · Inglês — 7º ano", "reforco", "39VK3Q77WR", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário em português e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Inglês — 7º ano (Av179)."),
 ("caca-ing-8", "Caça-palavras Se Liga 2026 · Inglês — 8º ano", "reforco", "atbwmskj", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário em português e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Inglês — 8º ano (Av175)."),
 ("caca-ing-9", "Caça-palavras Se Liga 2026 · Inglês — 9º ano", "reforco", "39YN3EGPWO", 10, "Pacote de caça-palavras (colmeia e quadrados) com as palavras-chave do ano todo e de cada trimestre (1º, 2º e 3º), com glossário em português e gabarito · 24 páginas · vem junto com o Se Liga 2026 · Inglês — 9º ano (Av180)."),
 ("saeb-5", "Simulado SAEB de Matemática — 5º ano", "reforco", "8WPN14QP0P", 10, "50 questões de Matemática com gabarito e resoluções."),
 ("saeb-9", "Simulado SAEB de Matemática — 9º ano", "reforco", "69K16VV8WO", 10, "50 questões de Matemática com gabarito e resoluções."),
 ("saeb-3em", "Simulado SAEB de Matemática — 3ª série EM", "reforco", "8WPNKOEN0P", 10, "50 questões de Matemática com gabarito e resoluções."),
 ("sei-6", "Semanas de Estudos · Matemática — 6º ano", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (6º ano) · revisão semanal com gabarito e resoluções."),
 ("sei-7", "Semanas de Estudos · Matemática — 7º ano", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (7º ano) · revisão semanal com gabarito e resoluções."),
 ("sei-8", "Semanas de Estudos · Matemática — 8º ano", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (8º ano) · revisão semanal com gabarito e resoluções."),
 ("sei-9", "Semanas de Estudos · Matemática — 9º ano", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (9º ano) · revisão semanal com gabarito e resoluções."),
 ("sei-1em", "Semanas de Estudos · Matemática — 1ª série EM", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (1ª série EM) · revisão semanal com gabarito e resoluções."),
 ("sei-2em", "Semanas de Estudos · Matemática — 2ª série EM", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (2ª série EM) · revisão semanal com gabarito e resoluções."),
 ("sei-3em", "Semanas de Estudos · Matemática — 3ª série EM", "reforco", "", 10, "Semanas de Estudos Intensivos de Matemática (3ª série EM) · revisão semanal com gabarito e resoluções."),
 ("album-multiplicacao", "Álbum de Multiplicação — Mini Álbuns", "reforco", "qk7mdtp4", 5, "Coleção de mini álbuns de multiplicação com atividades ilustradas e gabarito · entrega pelos links da pasta do Drive."),
 ("consciencia-negra", "Consciência Negra — Álbuns de Matemática", "reforco", "kfyorb7z", 5, "Mini álbuns, equações e bingos afro com gabarito · entrega pelos links da pasta do Drive."),
("cn-raizes-africanas", "Consciência Negra · Matemática com raízes africanas", "reforco", "7emt4dqe", 5, "Atividade para imprimir: simetria, padrões, Oware e osso de Ishango · com gabarito · inclui versão em letra grande."),
 ("cn-numeros-historia", "Consciência Negra · Os números contam a história", "reforco", "yi5etofu", 5, "Atividade para imprimir: dados do Censo, porcentagens e gráficos sobre a história afro-brasileira · com gabarito · inclui versão em letra grande."),
 ("cn-quem-sou-eu", "Consciência Negra · Quem sou eu?", "reforco", "cvy7x7tn", 5, "Atividade para imprimir: personalidades negras brasileiras, caça-palavras e pesquisa · com gabarito · inclui versão em letra grande."),
 ("cn-gazeta-quilombos", "Consciência Negra · Gazeta dos Quilombos (inglês)", "reforco", "x6yvavqj", 5, "Atividade para imprimir: leitura em inglês com tradução e compreensão · com gabarito · inclui versão em letra grande."),
 ("cn-palavras-herdadas", "Consciência Negra · Palavras que o Brasil herdou", "reforco", "dmlkmhbj", 5, "Atividade para imprimir: palavras de origem africana, caça-palavras e atividades · com gabarito · inclui versão em letra grande."),
 ("cn-da-africa-ao-brasil", "Consciência Negra · Da África ao Brasil", "reforco", "njr3ztdg", 5, "Atividade de História para imprimir: reinos africanos, travessia, abolição e resistência · com gabarito · inclui versão em letra grande."),
 ("cn-portugues-autoria-negra", "Consciência Negra · Português com autoria negra", "reforco", "yye6zyy4", 5, "Atividade de Língua Portuguesa para imprimir: leitura, gramática e escrita criativa com autoras e autores negros brasileiros · com gabarito · inclui versão em letra grande."),
 ("cn-cientistas-negras", "Consciência Negra · Cientistas negras brasileiras", "reforco", "tg3r6y62", 5, "Atividade para imprimir: trajetórias de cientistas negras brasileiras, DNA, engenharia e física · com gabarito · inclui versão em letra grande."),
 ("cn-negros-mundo", "Consciência Negra · Negros que mudaram o mundo", "reforco", "7z5nslmg", 5, "Atividade de História para imprimir: Mandela, King, Rosa Parks, Obama e Wangari · com gabarito · inclui versão em letra grande."),
 ("cn-direitos-civis-eua", "Consciência Negra · Direitos civis nos EUA", "reforco", "woqa2x2l", 5, "Atividade de História para imprimir: segregação, Rosa Parks, Martin Luther King e linha do tempo · com gabarito · inclui versão em letra grande."),
 ("cn-apartheid", "Consciência Negra · Apartheid na África do Sul", "reforco", "agxbukav", 5, "Atividade de História e Geografia para imprimir: leis do apartheid, Mandela, Soweto e ubuntu · com gabarito · inclui versão em letra grande."),
 ("cn-portugues-3ano", "Consciência Negra · O baobá e o leão (versão fácil)", "reforco", "diduzy5i", 5, "Atividade de leitura bem fácil, de Língua Portuguesa: conto africano, sílabas e caça-palavras · com gabarito · inclui versão em letra grande."),
 ("cn-historia-3ano", "Consciência Negra · Minha família (versão fácil)", "reforco", "4q4jvj3h", 5, "Atividade bem fácil, de História: minha família e as raízes africanas · com gabarito · inclui versão em letra grande."),
 ("cn-matematica-3ano", "Consciência Negra · Tambores (versão fácil)", "reforco", "64xi3mxz", 5, "Atividade bem fácil, de Matemática: contagem e contas com tambores e Oware · com gabarito · inclui versão em letra grande."),
 ("cn-caca-av168", "Caça-palavras Consciência Negra - Pacote Misto 1", "reforco", "arxophki", 5, "Caça-palavras sobre a Consciência Negra, para História e educação étnico-racial · sugerido do 6º ano do Ensino Fundamental ao 3º ano do Ensino Médio · com gabarito."),
 ("cn-caca-av169", "Caça-palavras Consciência Negra - Pacote Misto 2", "reforco", "66y5c2cc", 5, "Caça-palavras sobre a Consciência Negra, para História e educação étnico-racial · sugerido do 6º ano do Ensino Fundamental ao 3º ano do Ensino Médio · com gabarito."),
 ("cn-caca-av170", "Caça-palavras Consciência Negra - Pacote Misto 3", "reforco", "dwumzpwu", 5, "Caça-palavras sobre a Consciência Negra, para História e educação étnico-racial · sugerido do 6º ano do Ensino Fundamental ao 3º ano do Ensino Médio · com gabarito."),
 ("cn-caca-av171", "Caça-palavras Consciência Negra - Pacote Colmeia", "reforco", "jevfoweh", 5, "Caça-palavras sobre a Consciência Negra, para História e educação étnico-racial · sugerido do 6º ano do Ensino Fundamental ao 3º ano do Ensino Médio · com gabarito."),
 ("cn-caca-av172", "Caça-palavras Consciência Negra - Pacote Triângulos", "reforco", "mumirlkk", 5, "Caça-palavras sobre a Consciência Negra, para História e educação étnico-racial · sugerido do 6º ano do Ensino Fundamental ao 3º ano do Ensino Médio · com gabarito."),
 ("rc-natal-av182", "Christmas Match · Natal em inglês e português", "reforco", "alzb275o", 5, "Atividade de recortar e colar para o 6º ano de Inglês: 56 figuras de Natal, A4 paisagem. O aluno recorta os cartões de palavras (inglês e português, letra grande) e cola coluna com coluna ao lado de cada figura · com gabarito."),
 ("rc-halloween-av183", "Halloween Match · Halloween em inglês e português", "reforco", "ghjekvg5", 5, "Atividade de recortar e colar para o 6º ano de Inglês: 56 figuras de Halloween, A4 paisagem. O aluno recorta os cartões de palavras (inglês e português, letra grande) e cola coluna com coluna ao lado de cada figura · com gabarito."),
 ("rc-pascoa-av184", "Easter Match · Páscoa em inglês e português", "reforco", "aebiw2la", 5, "Atividade de recortar e colar para o 6º ano de Inglês: 56 figuras de Páscoa, A4 paisagem. O aluno recorta os cartões de palavras (inglês e português, letra grande) e cola coluna com coluna ao lado de cada figura · com gabarito."),
 ("rc-anonovo-av185", "New Year Match · Ano Novo em inglês e português", "reforco", "b3ota3wa", 5, "Atividade de recortar e colar para o 6º ano de Inglês: 56 figuras de Ano Novo, A4 paisagem. O aluno recorta os cartões de palavras (inglês e português, letra grande) e cola coluna com coluna ao lado de cada figura · com gabarito."),
 ("cn-caca-av173", "Caça-palavras Consciência Negra - Pacote Quadrados", "reforco", "cw6srm7q", 5, "Caça-palavras sobre a Consciência Negra, para História e educação étnico-racial · sugerido do 6º ano do Ensino Fundamental ao 3º ano do Ensino Médio · com gabarito."),
]
# ---- descrições melhoradas (sobrescrevem o subtítulo acima) ----
_VOL = {"cone": "Volume do cone: V = ⅓·π·r²·h. 12 questões com figuras, do cálculo direto a problemas do dia a dia.",
 "cubo": "Volume do cubo: V = a³. 12 questões com figuras, do cálculo direto a problemas do dia a dia.",
 "paralelepipedo": "Volume do paralelepípedo: V = a·b·c. 12 questões com figuras, caixas, piscinas e reservatórios.",
 "prisma": "Volume do prisma: V = área da base × altura. 12 questões com figuras de prismas de bases variadas.",
 "esfera": "Volume da esfera: V = 4⁄3·π·r³. 12 questões com figuras, bolas, cúpulas e reservatórios.",
 "piramide": "Volume da pirâmide: V = ⅓·área da base × altura. 12 questões com figuras e comparações com o prisma.",
 "cilindro": "Volume do cilindro: V = π·r²·h. 12 questões com figuras, latas, tubos e caixas-d'água.",
 "cubo-bloco-prisma": "Cubo, bloco retangular e prisma em uma só atividade: 12 questões com figuras para comparar as fórmulas."}
_VOLFIM = " Gabarito resolvido incluso. PDF em A4, pronto para imprimir."
_SERIE = lambda n: n.split("— ")[-1].replace(" + Extraordinário", "")
def _desc(slug, nome, sub):
    if slug.startswith("volume-"): return _VOL.get(slug[7:], sub) + _VOLFIM
    if slug.startswith("res-"): return sub
    if slug.startswith("se-liga-"):
        return ("Revisão completa para as avaliações finais de Matemática do %s. "
                "Inclui a versão extraordinária (recuperação) e gabarito. A4 pronto para imprimir.") % _SERIE(nome)
    if slug.startswith("saeb-"):
        return ("Simulado no estilo SAEB para o %s: 50 questões de Matemática por descritor, folha de respostas (ZipGrade), "
                "gabarito e resoluções. PDF em A4 para imprimir.") % _SERIE(nome)
    if slug.startswith("sei-"):
        return ("Semanas de Estudos Intensivos para o %s: um plano de revisão semana a semana, com atividades, gabarito e resoluções. "
                "Ideal para recomposição de aprendizagem.") % _SERIE(nome)
    if slug.startswith("cisop-") and "Prefeitura" in sub:
        return sub.rstrip(".") + ". Apostila focada no edital: conteúdo organizado por disciplina, com resumos objetivos e questões para treinar."
    if slug.startswith("cisop-"):
        return sub.rstrip(".") + ". Apostila focada no edital: conteúdo organizado por disciplina, com resumos objetivos e questões para treinar."
    return sub
from produtos_resumos import RESUMOS   # Resumos por conteúdo: R$ 3,00, venda pelo WhatsApp (Eduzz tem mínimo de R$ 5)
P = P + list(RESUMOS)
P = [(a, b, c, d, e, _desc(a, b, f)) for a, b, c, d, e, f in P]
# kits para pintar (26/12/2026): pedido pelo WhatsApp, kit extra por R$ 2 (leve.js)
P += [
 ("pacote-pintar", "Pacote de 20 PDFs para pintar nas férias", "reforco", None, 8, "20 PDFs com mais de 350 folhas para pintar e pontilhar, de 3 a 13 anos: pinte pelo número, tabuada, adição, subtração, divisão, potências, contas do 6º e 7º ano, animais, mandalas e quadriculados. Com gabarito, em A4. Se quiser, leve quebra-cabeças, jogo da memória e bingo por mais R$ 2,00."),
 ("kit-av191", "Pinte e Pontilhe por Número · 48 folhas", "reforco", None, 8, "48 folhas para canetinhas, de 3 a 10 anos: 24 desenhos para pintar pelo número e 24 desenhos surpresa para pontilhar. Com gabarito, PDF em A4. Inclui bônus: 43 folhas de animais (27 para pintar e 16 para pontilhar) e 9 desenhos de outros temas. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av192", "Tabuada para Pintar · 24 desenhos", "reforco", None, 8, "24 desenhos fofos, de traço grosso: resolva a conta de multiplicação de cada parte e pinte com a cor do resultado. Do 3º ao 6º ano. Com gabarito, PDF em A4. Inclui bônus: mais 20 desenhos de animais e outros temas. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av193", "Adição para Pintar · 24 desenhos", "reforco", None, 8, "24 desenhos fofos, de traço grosso: resolva a conta de adição de cada parte e pinte com a cor do resultado. Do 1º ao 3º ano. Com gabarito, PDF em A4. Inclui bônus: mais 20 desenhos de animais e outros temas. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av194", "Subtração para Pintar · 24 desenhos", "reforco", None, 8, "24 desenhos fofos, de traço grosso: resolva a conta de subtração de cada parte e pinte com a cor do resultado. Do 1º ao 3º ano. Com gabarito, PDF em A4. Inclui bônus: mais 20 desenhos de animais e outros temas. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av195", "Divisão para Pintar · 24 desenhos", "reforco", None, 8, "24 desenhos fofos, de traço grosso: resolva a conta de divisão de cada parte e pinte com a cor do resultado. Do 4º ao 6º ano. Com gabarito, PDF em A4. Inclui bônus: mais 20 desenhos de animais e outros temas. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av196", "Potências para Pintar · 24 desenhos", "reforco", None, 8, "24 desenhos fofos, de traço grosso: resolva a conta de potência de cada parte e pinte com a cor do resultado. Para o 6º ano. Com gabarito, PDF em A4. Inclui bônus: mais 20 desenhos de animais e outros temas. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av197", "Expressões e Potências para Pintar · 6º ano", "reforco", None, 8, "12 desenhos elaborados (mandalas, animais geométricos e quadriculados) com mais de 700 contas: resolva cada expressão e pinte com a cor do resultado. Com gabarito, PDF em A4. Inclui bônus: pacote de animais geométricos com mais 8 desenhos. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av198", "Inteiros: somar e subtrair para Pintar · 7º ano", "reforco", None, 8, "12 desenhos elaborados (mandalas, animais geométricos e quadriculados) com mais de 700 contas: resolva cada soma ou subtração com números positivos e negativos e pinte com a cor do resultado. Com gabarito, PDF em A4. Inclui bônus: pacote de animais geométricos com mais 8 desenhos. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
 ("kit-av199", "Inteiros: multiplicar e dividir para Pintar · 7º ano", "reforco", None, 8, "12 desenhos elaborados (mandalas, animais geométricos e quadriculados) com mais de 700 contas: resolva cada multiplicação ou divisão com regra de sinais e pinte com a cor do resultado. Com gabarito, PDF em A4. Inclui bônus: pacote de animais geométricos com mais 8 desenhos. Leve quebra-cabeças, memória e bingo por mais R$ 2,00."),
]
# jogos para imprimir (27/12/2026): pedido pelo WhatsApp, kit extra por R$ 2 (leve.js)
P += [
 ("jogos-av202", "Xadrez e Dama para Montar", "reforco", None, 8, "Peças de papel para recortar, dobrar e colar: cubos, peças de base maior e menor, prismas, peças em pé, adesivos para tampinhas, moldes redondos para dama (papel ou EVA), tabuleiro e regras. Quem recorta e cola é o adulto. 9 arquivos em PDF."),
 ("jogos-av203", "Jogos de Procurar: 5 Mapas Gigantes", "reforco", None, 8, "Cinco mapas cheios de detalhes para procurar e apontar: parque de diversões, fundo do mar, fazenda, aeroporto e castelo medieval. Cada um em A4, A3, A2, A1 e A0 para recortar e colar, colorido e em preto e branco, com 6 casos e respostas, mais o pôster A0 para gráfica. PDF."),
 ("jogos-av200", "101 Jogos para Imprimir e Jogar", "reforco", "Q9N2Z8DD01", 8, "101 jogos em PDF, um arquivo por jogo, cada um com as instruções junto: tabuleiros, jogos de papel e lápis, de dados, com baralho e com cartas coloridas, desafios, jogos de matemática e para pintar. Inclui o jogo de procurar Cidade dos Pequenos Segredos, com mapa em A3, A2, A1 e A0 para recortar e colar. Leve também o Pinte e Pontilhe por Número por mais R$ 2,00."),
]
# caderno de férias (27/12/2026): pedido pelo WhatsApp até o link da Eduzz; Caixa de Jogos por R$ 2 (leve.js)
P += [
 ("ferias-av190", "Férias sem Tela · 101 atividades para imprimir", "reforco", "Q9N2Z8ZZ01", 8, "101 atividades para as férias em PDF A4, separadas por idade (4 e 5, 6 e 7, 8 a 10 anos): colorir, labirintos, desafios, caça-palavras e recorte, com calendário de 30 dias sem tela, gabaritos e certificado. São 122 páginas para imprimir em preto e branco. Leve também a Caixa de Jogos em Família (11 jogos para imprimir) por mais R$ 2,00."),
]
GRUPOS = {"pss": "PSS SEED-PR 2027", "cisop": "CISOP Cascavel 2026", "prefeitura": "Prefeitura de Cascavel 2026", "cascavel2027": "Prefeitura de Cascavel 2027", "simulado": "Simulados", "reforco": "Reforço e recomposição", "outros": "Outros concursos"}
AV = {"ferias-av190":190,"jogos-av200":200,"kit-av191":191,"kit-av192":192,"kit-av193":193,"kit-av194":194,"kit-av195":195,"kit-av196":196,"kit-av197":197,"kit-av198":198,"kit-av199":199,"concurso-professor-anos-iniciais-2027":186,"concurso-professor-ed-infantil-2027":187,"rc-natal-av182":182,"rc-halloween-av183":183,"rc-pascoa-av184":184,"rc-anonovo-av185":185,"cn-caca-av168":168,"cn-caca-av169":169,"cn-caca-av170":170,"cn-caca-av171":171,"cn-caca-av172":172,"cn-caca-av173":173,"cn-da-africa-ao-brasil":159,"cn-portugues-autoria-negra":160,"cn-cientistas-negras":161,"cn-negros-mundo":162,"cn-direitos-civis-eua":163,"cn-apartheid":164,"cn-portugues-3ano":165,"cn-historia-3ano":166,"cn-matematica-3ano":167,"consciencia-negra":158,"cn-raizes-africanas":153,"cn-numeros-historia":154,"cn-quem-sou-eu":155,"cn-gazeta-quilombos":156,"cn-palavras-herdadas":157,"matematica":80,"conhecimentos-basicos":81,"pedagogo":82,"educacao-especial":83,"historia":84,"geografia":85,"artes":86,"lingua-inglesa":87,"educacao-fisica":88,"gestao-negocios":89,"pedagogo-abaetetuba":90,"quimica":91,"simulado-matematica":79,
 "volume-cilindro":136,"volume-cone":137,"volume-cubo":138,"volume-cubo-bloco-prisma":139,"volume-esfera":140,"volume-paralelepipedo":141,"volume-piramide":142,"volume-prisma":143,
 "se-liga-1em":122,"se-liga-2em":123,"se-liga-3em":124,"se-liga-6":125,"se-liga-7":126,"se-liga-8":127,"se-liga-9":128,
 "sei-1em":129,"sei-2em":130,"sei-3em":131,"sei-6":132,"sei-7":133,"sei-8":134,"sei-9":135,"saeb-5":112,"ef-6":146,"ef-7":147,"ef-8":148,"ef-9":149,"ef-1em":150,"se-liga-rec-6":144,"se-liga-rec-9":145,"se-liga-rec-3em":181,"ing-6":174,"ing-8":175,"ing-7":179,"ing-9":180,"ef-2em":151,"ef-3em":152,"saeb-9":113,"saeb-3em":114}
items = []
def tipo_de(slug):
    if slug.startswith('jogos-'): return 'jogos'
    if slug.startswith('ferias-'): return 'ferias'
    if slug.startswith('kit-') or slug == 'pacote-pintar': return 'pintar'
    if slug.startswith('rc-'): return 'recortar'
    if slug.startswith('res-'): return 'resumos'
    if '-caca-' in slug or slug.startswith('caca-'): return 'caca'
    if slug.startswith('cn-') or slug == 'consciencia-negra': return 'cn'
    if slug == 'album-multiplicacao': return 'album'
    if slug.startswith('volume-'): return 'volumes'
    if slug.startswith('sei-'): return 'sei'
    if slug.startswith('se-liga-'): return 'se-liga'
    if slug.startswith('ef-'): return 'se-liga-ef'
    if slug.startswith('ing-'): return 'se-liga-ing'
    if slug.startswith('saeb-'): return 'saeb'
    return 'apostilas'


import re as _re
CAT_DISC = {
 'rc-natal-av182': ['ingles'],'rc-halloween-av183': ['ingles'],'rc-pascoa-av184': ['ingles'],'rc-anonovo-av185': ['ingles'],
 'cn-caca-av168': ['historia'],'cn-caca-av169': ['historia'],'cn-caca-av170': ['historia'],'cn-caca-av171': ['historia'],'cn-caca-av172': ['historia'],'cn-caca-av173': ['historia'],
 'cn-da-africa-ao-brasil': ['historia'], 'cn-negros-mundo': ['historia'], 'cn-direitos-civis-eua': ['historia'],
 'cn-apartheid': ['historia'], 'cn-historia-3ano': ['historia'], 'cn-quem-sou-eu': ['historia'],
 'cn-portugues-autoria-negra': ['portugues'], 'cn-portugues-3ano': ['portugues'], 'cn-palavras-herdadas': ['portugues'],
 'cn-gazeta-quilombos': ['ingles'], 'cn-cientistas-negras': ['ciencias'],
 'cn-raizes-africanas': ['matematica'], 'cn-numeros-historia': ['matematica'], 'cn-matematica-3ano': ['matematica'],
 'consciencia-negra': ['matematica'], 'album-multiplicacao': ['matematica']}
SERIE_CN = {'rc-natal-av182': ['6'],'rc-halloween-av183': ['6'],'rc-pascoa-av184': ['6'],'rc-anonovo-av185': ['6'],}
SUGEST = {
 'cn-da-africa-ao-brasil': ['História', 'Geografia', 'Sociologia', 'Língua Portuguesa'], 'cn-negros-mundo': ['História', 'Geografia', 'Filosofia', 'Língua Portuguesa'],
 'cn-direitos-civis-eua': ['História', 'Sociologia', 'Inglês', 'Língua Portuguesa'], 'cn-apartheid': ['História', 'Geografia', 'Sociologia', 'Língua Portuguesa'],
 'cn-portugues-autoria-negra': ['Língua Portuguesa', 'Literatura', 'Arte'], 'cn-portugues-3ano': ['Língua Portuguesa', 'Arte'],
 'cn-palavras-herdadas': ['Língua Portuguesa', 'História', 'Geografia'], 'cn-gazeta-quilombos': ['Inglês', 'História', 'Geografia', 'Língua Portuguesa'],
 'cn-cientistas-negras': ['Ciências', 'Química', 'Física', 'História', 'Língua Portuguesa'], 'cn-raizes-africanas': ['Matemática', 'Arte', 'Geografia', 'Língua Portuguesa'],
 'cn-numeros-historia': ['Matemática', 'História', 'Educação Financeira', 'Língua Portuguesa'], 'cn-matematica-3ano': ['Matemática', 'Arte', 'Música', 'Língua Portuguesa'],
 'cn-quem-sou-eu': ['História', 'Língua Portuguesa', 'Ensino Religioso'], 'cn-historia-3ano': ['História', 'Geografia', 'Arte', 'Língua Portuguesa'],
 'consciencia-negra': ['Matemática', 'História', 'Arte', 'Língua Portuguesa']}
def cats_de(slug):
    if slug.startswith('ferias-'): return ['ferias']
    if slug.startswith('kit-') or slug in ('pacote-pintar', 'jogos-av200'):
        return ([] if slug in ('pacote-pintar', 'jogos-av200', 'kit-av191') else ['matematica']) + ['ferias']
    c = list(CAT_DISC.get(slug, []))
    if slug.startswith('kit-') and slug != 'kit-av191': return ['matematica']
    if slug.startswith('caca-ef-'): return ['financeira']
    if slug.startswith('caca-se-liga-'): return ['matematica']
    if slug.startswith('caca-ing-'): return ['ingles']
    if slug.startswith('res-ef-'): return ['financeira']
    if slug.startswith('res-ing-'): return ['ingles']
    if slug.startswith('res-'): return ['matematica']
    if slug.startswith(('volume-', 'se-liga-', 'sei-', 'saeb-')): c = ['matematica']
    if slug.startswith('ef-'): c = ['financeira']
    if slug.startswith('ing-'): c = ['ingles']
    if slug.startswith('cn-') or slug == 'consciencia-negra': c.append('consciencia')
    return c
def series_de(slug, nome):
    if slug.startswith('cn-') or slug=='consciencia-negra': return []
    if slug.endswith('3ano'): return ['3']
    if slug == 'kit-av196': return ['6']
    if slug in SERIE_CN: return list(SERIE_CN[slug])
    m = _re.search(r'(\d)º ano', nome)
    if m: return [m.group(1)]
    if _re.search(r'série EM', nome): return ['em']
    return []

for slug, nome, g, code, preco, sub in P:
    imgs = [f"img/{slug}-{k}.jpg" for k in range(1, 9) if os.path.exists(os.path.join(HERE, "img", f"{slug}-{k}.jpg"))]
    if slug.startswith('res-'):
        imgs = [i + '?v=1' for i in imgs]
    elif slug.startswith('ef-'):   # capa Se Liga EF no mesmo molde do Se Liga Matematica (12/11/2026; 2-4 = paginas de questoes em 07/12/2026)
        imgs = [i + '?v=24' for i in imgs]
    elif tipo_de(slug) in ('se-liga', 'se-liga-ing'):   # prévias novas: páginas internas de questões, sem tarja (12/11/2026; 2-4 = paginas de questoes em 07/12/2026)
        imgs = [i + '?v=24' for i in imgs]
    elif tipo_de(slug) in ('sei', 'saeb') or slug == 'volume-cubo-bloco-prisma':   # capas restauradas do catalogo WhatsApp (06/11/2026)
        imgs = [(i + '?v=21') if (tipo_de(slug) in ('sei','saeb') or i.endswith('-1.jpg')) else i for i in imgs]
    elif slug.startswith('concurso-'):
        imgs = [i + '?v=10' for i in imgs]
    elif slug.startswith('cn-'):   # tarja forte nas miniaturas 2-5, capa limpa (13/11/2026)
        imgs = [i + '?v=10' for i in imgs]
    elif slug.startswith('jogos-'):   # vitrine dos jogos para imprimir
        imgs = [f"img/{slug}-{k}.jpg?v=1" for k in range(1, 11)]
        imgs = [i.replace("?v=1", "?v=3") for i in imgs]
    elif slug.startswith('ferias-'):   # vitrine do caderno de férias
        imgs = [f"img/{slug}-{k}.jpg?v=1" for k in (1, 2, 3, 9, 10, 4, 5, 6, 7, 8)]
        v = {1: 3, 3: 3}   # amostras no traço novo (31/12/2026)
        imgs = [f"img/{slug}-{k}.jpg?v={v.get(k, 2)}" for k in (1, 2, 3, 9, 10, 4, 5, 6, 7, 8)]
    elif slug == 'pacote-pintar':
        imgs = [f"img/{slug}-{k}.jpg?v=10" for k in ("capa", 1, 7, 2, 8, 4, 9, 3, 5, 6)]
    elif slug.startswith('kit-'):   # capa com três folhas e cerca de 10 imagens (27/12/2026)
        imgs = [f"img/{slug}-{k}.jpg?v=10" for k in ("capa", 1, 5, 2, 6, 3, 7, 4, 8, 9)]
    else:   # previas novas em alta resolucao com faixa AMOSTRA (08/11/2026)
        imgs = [i + '?v=6' for i in imgs]
    # card da prateleira sem tarja: copia limpa img/<slug>-<k>-p.jpg (tarja so na pagina do produto/zoom) (07/12/2026)
    cimgs = [imgs[0]] + [i.split('?')[0].replace('.jpg', '-p.jpg') + '?v=1' for i in imgs[1:]] if imgs and all(os.path.exists(os.path.join(HERE, i.split('?')[0].replace('.jpg', '-p.jpg'))) for i in imgs[1:]) and len(imgs) > 1 else None
    items.append({"slug": slug, "cimgs": cimgs, "av": ("Av%d" % AV[slug]) if slug in AV else ("Resumo" if slug.startswith("res-") else slug), "nome": nome, "grupo": g, "grupoNome": GRUPOS[g], "link": (CHK + code) if code else None, "wa": slug.startswith(("res-", "kit-", "jogos-", "pacote-", "ferias-")) or (g == "cascavel2027" and not code),
                  "preco": preco, "sub": sub, "imgs": imgs, "tipo": tipo_de(slug), "cat": cats_de(slug), "sug": SUGEST.get(slug, []), "serie": series_de(slug, nome),
                  "pag": (("Av%d" % AV[slug]) if slug in AV else slug),
                  "de": 15 if slug in ('saeb-5', 'saeb-9', 'saeb-3em') else None,
                  "paginas": pag.get(slug, {}).get("paginas")})

# texto curto do cartão (a página do produto continua com a descrição completa); o horário da prova
# só sai em 23/02/2027 (Anexo III do edital 440/2026): incluir aqui quando for publicado
for x in items:
    if x["grupo"] == "cascavel2027":
        x["curta"] = "Prova em 28/02/2027. Apostila, simulados com gabarito, redação e apostilas por disciplina"

# ---- outros cargos do edital 440/2026: vitrine "em breve" (capa, sumário e 2 amostras; sem venda) ----
GRUPOS["breve440"] = "Cascavel 2027 · Em breve"
_BREVE = os.path.join(HERE, "breve440.json")
# cargos mais pedidos (mais vagas no edital): vêm primeiro, aparecem na página inicial e podem ir
# para o carrinho com o aviso de "em breve" (nunca entram no pedido nem no pagamento)
BREVE_DESTAQUE = ["breve-medico-40h-generalista", "breve-enfermeiro", "breve-pedreiro", "breve-agente-comunitario-de-saude"]
_lista = json.load(open(_BREVE, encoding="utf-8")) if os.path.exists(_BREVE) else []
_lista.sort(key=lambda x: BREVE_DESTAQUE.index(x["slug"]) if x["slug"] in BREVE_DESTAQUE else len(BREVE_DESTAQUE))
for x in _lista:
    s = x["slug"]
    items.append({"slug": s, "cimgs": None, "av": s, "nome": "Apostila · " + x["cargo"], "grupo": "breve440", "grupoNome": GRUPOS["breve440"], "link": None, "wa": False,
                  "preco": None, "sub": "Em breve, ainda não disponível. Edital 440/2026, Prefeitura de Cascavel, banca Fafipa, prova em 28/02/2027. %s, %s, %dh semanais, vagas: %s." % (x["cargo"], x["nivel"].replace("Ensino ", "nível ").lower(), x["ch"], x["vagas"]),
                  "curta": "Prova em 28/02/2027 · %s · %dh semanais · vagas: %s" % (x["nivel"].replace("Ensino ", "Nível ").replace("Nível Superior", "Nível superior").replace("Nível Médio", "Nível médio").replace("Nível Fundamental", "Nível fundamental"), x["ch"], x["vagas"]),
                  "imgs": ["img/%s-1.jpg?v=1" % s, "img/%s-2.jpg?v=1" % s, "img/%s-3.jpg?v=1" % s, "img/breve-legislacao-amostra.jpg?v=1"],
                  "tipo": "breve", "cat": [], "sug": [], "serie": [], "pag": s, "de": None, "paginas": None, "breve": 1,
                  "pre": 1 if s in BREVE_DESTAQUE else 0})

HTML = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/icone-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#1B3A6B">
<link rel="canonical" href="__CANON__">
<meta property="og:url" content="__CANON__">
<meta name="description" content="__DESC__">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:image" content="__OG__">
<meta name="twitter:image" content="__OG__">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Source+Sans+3:wght@400;500;600;700&family=Playwrite+BR:wght@100..400&display=swap" rel="stylesheet">
<style>
:root{--navy:#1B3A6B;--navy-deep:#0F2547;--gold:#C9A227;--gold-light:#E9D48E;--bg:#000;--ink:#1B2733;--mut:#5b6b80;--card:#fff;--ok:#1f7a4d;--line:#d9e2f1}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Source Sans 3',system-ui,sans-serif;color:var(--ink);background:#000 url("fundo-matematica.svg") repeat;background-size:600px 600px;line-height:1.45}
.wrap{max-width:1180px;margin:0 auto;padding:0 18px}
header.hero{background:linear-gradient(135deg,var(--navy-deep),var(--navy) 60%,#27508f);color:#fff;padding:84px 0 64px;position:relative;overflow:hidden}
.minibar .mbb{background:var(--gold);color:#2b2100;font-size:16px;padding:8px 16px}
.minibar .mbs{flex:1}
.minibar .mbt{position:fixed;top:50px;left:0;right:0;background:var(--navy-deep);padding:10px 16px 14px;box-shadow:0 12px 24px rgba(0,0,0,.6);display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;overflow:visible;border-top:2px solid var(--gold)}
.minibar .mbt[hidden]{display:none}
.minibar .mbt button{font-size:17px;padding:12px 14px;text-align:left;border-radius:12px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.3);color:#fff;font-weight:800}
.minibar .mbt button small{display:block;font-weight:600;color:#c5d3ee;font-size:12px}
.minibar .mbt button.on{background:var(--gold);color:#2b2100}.minibar .mbt button.on small{color:#4a3a00}
#main{scroll-margin-top:60px}
@media(max-width:600px){.minibar b{font-size:16px}}
.minibar{position:fixed;top:0;left:0;right:0;z-index:45;height:50px;display:flex;align-items:center;gap:12px;padding:0 16px;background:linear-gradient(90deg,var(--navy-deep),var(--navy));color:#fff;box-shadow:0 3px 14px rgba(0,0,0,.5);transform:translateY(-110%);transition:transform .28s ease}
.minibar .mbhome{color:inherit;text-decoration:none;cursor:pointer}.minibar .mbhome:hover{text-decoration:underline;text-underline-offset:3px}
.minibar.on{transform:none}.minibar b{font-family:'Playfair Display',serif;font-size:20px;white-space:nowrap}.minibar b em{color:var(--gold-light);font-style:normal}
.minibar span{flex:1;min-width:0;font-size:17px;font-weight:800;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.minibar button{white-space:nowrap;background:#1f9d57;color:#fff;border:0;border-radius:99px;padding:7px 14px;font:700 14px 'Source Sans 3';cursor:pointer}
@keyframes mbp{0%,100%{opacity:1}50%{opacity:.55}}@media(prefers-reduced-motion:reduce){.minibar span i{animation:none!important}}
.minibar span i{font-style:normal;animation:mbp 2.4s ease-in-out infinite}.minibar span i:nth-child(1){animation-duration:2.1s}.minibar span i:nth-child(2){animation-duration:2.9s;animation-delay:-.7s}.minibar span i:nth-child(3){animation-duration:2.5s;animation-delay:-1.6s}.minibar span i:nth-child(4){animation-duration:3.3s;animation-delay:-2.2s}

header.hero:after{content:"";position:absolute;right:-90px;top:-90px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle,rgba(201,162,39,.35),transparent 70%)}
.eyebrow{letter-spacing:.22em;font-size:12px;color:var(--gold-light);font-weight:600;text-transform:uppercase}
h1{font-family:'Playfair Display',serif;font-size:clamp(30px,5vw,50px);line-height:1.1;margin:10px 0 12px}
h1 em{color:var(--gold-light);font-style:normal}
.hero p{max-width:620px;color:#d6e1f5;font-size:18px}
.perks{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.perk{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);padding:7px 14px;border-radius:99px;font-size:14px;font-weight:600}
.hero-acts{position:absolute;top:16px;right:16px;z-index:5;display:flex;gap:8px;align-items:center}.hero-wa{white-space:nowrap;position:static;z-index:5;background:#1f9d57;color:#fff;border:0;border-radius:99px;padding:10px 18px;font:700 15px 'Source Sans 3';cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.35);display:inline-flex;align-items:center;gap:8px}
.hero-wa small{display:none}.hero-wa:hover{background:#188047}
.tools{margin-top:-30px;position:relative;z-index:2}
.bar{background:#fff;border-radius:16px;box-shadow:0 10px 30px rgba(15,37,71,.15);padding:14px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.chips{display:flex;flex-wrap:wrap;gap:8px;flex:1}
.chip{border:1.5px solid var(--line);background:#fff;color:var(--navy);font:600 14px 'Source Sans 3';padding:8px 14px;border-radius:99px;cursor:pointer;transition:.15s}
.chip:hover{border-color:var(--navy)}
.chip.on{background:var(--navy);border-color:var(--navy);color:#fff}
.chip small{opacity:.7;font-weight:600;margin-left:4px}
#q{border:1.5px solid var(--line);border-radius:99px;padding:9px 16px;font:500 15px 'Source Sans 3';min-width:220px;outline:none}
#q:focus{border-color:var(--navy)}
section.grupo{margin-top:34px}
.destaque{margin:8px 0 34px}
.btn.wa.embreve{background:var(--gold);color:#3b2f00}
.cbreve{font-size:13px;font-weight:800;color:#7c2d12;background:#fff1d6;border:1px solid #f59e0b;border-radius:8px;padding:8px 10px;margin:0 0 8px}
.cbtag{color:#b45309}
.destaque .dsub{margin:6px 0 14px;color:#eef2fa}
.destaque .dsub .dt{color:var(--gold-light)}
.destaque .dmais{margin-top:16px}
section.grupo h2{font-family:'Playfair Display',serif;color:var(--gold-light);font-size:26px;display:flex;align-items:center;gap:12px}
section.grupo h2:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,var(--gold),transparent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(max(200px,calc((100% - 60px)/4)),1fr));gap:20px;margin-top:16px}
.card{background:var(--card);border-radius:16px;overflow:hidden;box-shadow:0 4px 16px rgba(15,37,71,.09);display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.card:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(15,37,71,.18)}
.cover{position:relative;aspect-ratio:3/4;background:#dfe7f5;cursor:pointer;overflow:hidden}
/* neon SAEB: brilho fino nas bordas, muda de cor com a rolagem (--h) e pulsa de leve */
.cover.neon::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;border-radius:inherit;
 box-shadow:inset 0 0 3px 1px #ff1fd2,inset 0 0 10px 3px rgba(0,229,255,.85),inset 0 0 20px 5px rgba(255,238,0,.35);
 filter:hue-rotate(var(--h,0deg));transition:filter .25s linear;animation:neonpulse 3.2s ease-in-out infinite}
@keyframes neonpulse{0%,100%{opacity:.75}50%{opacity:1}}
@media(prefers-reduced-motion:reduce){.cover.neon::after{animation:none}}
.badge{position:absolute;top:10px;left:10px;font-size:12px;font-weight:700;padding:4px 10px;border-radius:99px;background:var(--ok);color:#fff}
.badge.soon{background:var(--gold);color:#3b2f00}
/* selo "Disponível": com a página parada a miniatura fica limpa; ele só aparece, pulsando em brilho, enquanto a página é rolada */
.badge:not(.soon){opacity:0;visibility:hidden;pointer-events:none;transition:opacity .35s,visibility 0s .35s}
html.rolando .badge:not(.soon){opacity:1;visibility:visible;transition:opacity .15s;animation:brilhodisp 1.1s ease-in-out infinite}
@keyframes brilhodisp{0%,100%{box-shadow:0 0 2px 0 rgba(52,255,140,.35);filter:brightness(1)}50%{box-shadow:0 0 14px 5px rgba(52,255,140,.95);filter:brightness(1.35)}}
@media(prefers-reduced-motion:reduce){html.rolando .badge:not(.soon){animation:none}}
.pills{position:absolute;bottom:10px;right:10px;display:flex;gap:6px;align-items:center;z-index:3}
.pills .peek{position:static}
.pills{gap:8px;bottom:12px;left:6px;right:8px;justify-content:flex-end}.pills .peek{flex:none;gap:4px;font-size:clamp(14px,4.4vw,19px);padding:0 clamp(9px,2.6vw,18px);height:46px;display:inline-flex;align-items:center;justify-content:center;white-space:nowrap;box-sizing:border-box;line-height:1}.cartpeek svg{width:26px;height:26px}
.pills .cartpeek{border:3px solid #000!important}.pills .peek:not(.cartpeek){border:3px solid #fff}
.cartpeek{background:#16a34a!important;color:#fff!important;display:inline-flex;align-items:center;gap:5px;border:0;cursor:pointer;font-family:inherit;font-weight:800!important}
.peek{position:absolute;bottom:10px;right:10px;background:rgba(15,37,71,.85);color:#fff;font-size:12px;font-weight:600;padding:5px 11px;border-radius:99px}
@media(max-width:380px){.pills{gap:5px;left:3px;right:4px}.pills .peek{font-size:14px;padding:0 8px;height:42px;gap:3px}.cartpeek svg{width:22px;height:22px}}
/* PISCA do botao do carrinho. Para ficar so verde, apague a linha seguinte. O tempo de cada cartao (--d) e sorteado. */
.pills .cartpeek{animation:piscacart 2.6s ease-in-out var(--d,0s) infinite}
/* BRILHO NEON lento do botao "ver" */
.pills .peek:not(.cartpeek){animation:neonver 3.6s ease-in-out calc(var(--d,0s) - 1.7s) infinite}
@keyframes neonver{0%,100%{border-color:#fff;box-shadow:0 0 0 0 rgba(0,229,255,0)}50%{border-color:#9ff6ff;box-shadow:0 0 6px 2px rgba(0,229,255,.95),0 0 18px 6px rgba(0,229,255,.55),inset 0 0 9px rgba(0,229,255,.75)}}
@keyframes piscacart{0%,100%{filter:brightness(1);box-shadow:0 0 0 0 rgba(74,222,128,0)}50%{filter:brightness(1.45);box-shadow:0 0 0 5px rgba(134,239,172,.85),0 0 16px 6px rgba(74,222,128,.7)}}
@media(prefers-reduced-motion:reduce){.pills .peek,.pills .cartpeek,.pills .peek:not(.cartpeek){animation:none}}
.info{padding:14px 15px 16px;display:flex;flex-direction:column;gap:6px;flex:1;cursor:pointer}.info .btn{cursor:pointer}.info h3:hover{text-decoration:underline}
.info small{color:var(--mut);font-weight:600;font-size:12px;letter-spacing:.06em;text-transform:uppercase}
.info h3{font-size:18px;line-height:1.2;color:var(--navy-deep)}
.info p{font-size:14px;color:var(--mut);flex:1}
.row{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:8px}
.price{font-family:'Playfair Display',serif;font-weight:700;font-size:24px;color:var(--navy)}
.price span{font-size:14px;margin-right:2px}
.btn{display:inline-block;text-decoration:none;font:700 14px 'Source Sans 3';padding:10px 16px;border-radius:10px;border:0;cursor:pointer;transition:.15s}
.btn.buy{background:#1250d6;color:#fff;box-shadow:0 0 0 2px var(--gold) inset}.btn.buy:hover{background:#0b3aa8;color:#fff}
.sug{display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin:8px 0 2px}.sug span{font:700 11px 'Source Sans 3';text-transform:uppercase;letter-spacing:.05em;color:var(--mut)}.sug b{font:700 12px 'Source Sans 3';background:#e3edff;color:#0f3fb5;border:1px solid #b9cffc;border-radius:99px;padding:2px 9px}
.btn.wa{background:#1f9d57;color:#fff}.btn.wa:hover{background:#188047}
.btn.ghost{background:#fff;color:var(--navy);border:1.5px solid var(--line)}
.empty{display:none;text-align:center;padding:50px 0;color:#cbd5e1}
footer{margin-top:60px;background:var(--navy-deep);color:#c5d3ee;padding:34px 0;font-size:14px}
footer b{color:#fff}.warn{margin-top:12px;background:#a1262a;color:#fff;border-radius:10px;padding:10px 14px;font-weight:600}
/* modal */
.modal{position:fixed;inset:0;background:rgba(10,20,40,.82);display:none;align-items:center;justify-content:center;z-index:50;padding:14px}
.modal.open{display:flex}
.pm{position:fixed;inset:0;background:rgba(10,20,40,.86);display:none;align-items:center;justify-content:center;z-index:60;padding:12px}
.pm.open{display:flex}
.pmbox{background:#0b1226;border-radius:16px;width:min(1120px,100%);height:min(94vh,900px);display:flex;flex-direction:column;overflow:hidden;box-shadow:0 20px 60px #0008}
.pmbar{display:flex;gap:8px;align-items:center;padding:10px 12px;background:#121a33;border-bottom:1px solid #ffffff22}
.pmbar input{flex:1;min-width:0;background:#0b1226;border:1px solid #ffffff33;color:#f4f6ff;border-radius:10px;padding:9px 11px;font-size:14px}
.pmbar button{background:#fbbf24;color:#1a1a1a;border:0;border-radius:10px;padding:9px 14px;font-weight:800;cursor:pointer;white-space:nowrap}
.pmbar .pmx{background:#e81123;color:#000;width:42px;padding:9px 0;font-size:22px;font-weight:900;line-height:1;border:2px solid #000}
.pmbar .pmx:hover{background:#ff3b4d}
.pmbox iframe{flex:1;width:100%;border:0;background:#0b1226}
.box{background:#fff;border-radius:18px;max-width:880px;width:100%;max-height:94vh;overflow:auto;display:grid;grid-template-columns:1.1fr 1fr}
.stage{background:#e6ecf7;padding:14px;display:flex;flex-direction:column;gap:10px;align-items:center}
.stage img.big{width:100%;max-height:68vh;object-fit:contain;border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.2);background:#fff}
.thumbs{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}
.thumbs img{width:56px;height:76px;object-fit:cover;object-position:top;border-radius:5px;border:2px solid transparent;cursor:pointer;opacity:.7}
.thumbs img.on{border-color:var(--gold);opacity:1}
.side{padding:24px;display:flex;flex-direction:column;gap:10px}
.side h3{font-family:'Playfair Display',serif;font-size:26px;color:var(--navy-deep);line-height:1.15}
.side .row{margin-top:auto}
.x{position:absolute;top:12px;right:14px;width:44px;height:36px;display:flex;align-items:center;justify-content:center;color:#000;font:400 30px/1 Arial,sans-serif;cursor:pointer;background:#fff;border:1px solid #000;border-radius:4px;box-shadow:0 2px 8px rgba(0,0,0,.4);z-index:5}.x:hover{background:#e81123;color:#fff;border-color:#e81123}
.lab{font-size:12px;color:var(--mut);text-align:center}

/* whatsapp */
.fab{white-space:nowrap;position:fixed;right:16px;bottom:16px;z-index:40;background:#1f9d57;color:#fff;border:0;border-radius:99px;padding:13px 20px;font:700 15px 'Source Sans 3';box-shadow:0 8px 22px rgba(0,0,0,.28);cursor:pointer;display:none;gap:8px;align-items:center}
.fab:hover{background:#188047}
/* cupom */
.cup{margin:0 0 8px}
.cupbal{position:relative;background:#ffe27a;border:2.5px solid #7a5a00;border-radius:12px;padding:10px 12px;font-size:15px;line-height:1.3;color:#2b2100;margin:0 0 11px;box-shadow:0 3px 10px rgba(122,90,0,.35)}
.cupbal:after{content:"";position:absolute;left:26px;bottom:-10px;width:14px;height:14px;background:#ffe27a;border-right:2.5px solid #7a5a00;border-bottom:2.5px solid #7a5a00;transform:rotate(45deg)}
.cupbal a{color:#1a1300;font-weight:800;text-decoration:underline;text-decoration-thickness:2px}
.cupbal svg{width:20px;height:20px;vertical-align:-4px;color:#14683d}
.cuprow{display:flex;gap:6px}.cuprow input{flex:1;min-width:0;border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;font:600 14px 'Source Sans 3';text-transform:uppercase}
.cuprow .btn{padding:8px 14px}
.cupst{font-size:12.5px;color:#14683d;margin-top:4px}.cupx{border:0;background:none;color:#a1262a;text-decoration:underline;cursor:pointer;font:inherit}
/* e-mail de entrega */
.emrow{margin:0 0 8px}.emrow label{display:block;font-size:13px;font-weight:700;color:var(--navy);margin:0 0 4px}.emrow input{width:100%;box-sizing:border-box;border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;font:600 14px 'Source Sans 3'}
.emwarn{display:none;margin-top:5px;background:#fff1f1;border:1.5px solid #e9a3a5;border-radius:10px;padding:6px 9px;font-size:12.5px;line-height:1.3;color:#7a1d20}.emwarn.on{display:block}.emok{display:none;margin-top:4px;font-size:12.5px;color:#14683d}.emok.on{display:block}
/* carrinho */
.cartfab{position:fixed;right:16px;bottom:74px;z-index:41;background:var(--navy);color:#fff;border:0;border-radius:99px;padding:12px 18px;font:700 15px 'Source Sans 3';box-shadow:0 8px 22px rgba(0,0,0,.28);cursor:pointer;display:flex;gap:8px;align-items:center}
.cartfab{background:linear-gradient(#22c55e,#15803d)!important;border:3px solid #fff!important;font-size:18px!important;padding:14px 22px!important;box-shadow:0 0 0 3px #000,0 8px 24px rgba(0,0,0,.6)!important;animation:cfp 2.2s ease-in-out infinite}
.cartfab:hover{filter:brightness(1.1)}.cartfab svg{width:24px;height:24px}
@keyframes cfp{50%{box-shadow:0 0 0 3px #000,0 0 22px 6px rgba(34,197,94,.75)}}
@media(prefers-reduced-motion:reduce){.cartfab{animation:none}}
.flyimg{position:fixed;z-index:200;border-radius:8px;box-shadow:0 10px 26px rgba(0,0,0,.4);pointer-events:none;border:3px solid #fff;object-fit:cover;aspect-ratio:1/1.3}
.cartring{position:fixed;z-index:199;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;border:3px solid #22c55e;pointer-events:none;animation:cring .65s ease-out forwards}
@keyframes cring{to{transform:scale(5);opacity:0}}
.addok{animation:addok .9s ease}@keyframes addok{30%{transform:scale(.9);background:#16a34a;color:#fff}100%{transform:scale(1)}}

@media(prefers-reduced-motion:reduce){.flyimg,.cartring{display:none}}
.cartfab.on{display:flex}
.cartfab b{background:#fff;color:var(--navy);border-radius:99px;min-width:22px;height:22px;display:inline-flex;align-items:center;justify-content:center;font-size:13px}
.cpanel{position:fixed;right:16px;bottom:132px;z-index:46;width:min(380px,calc(100vw - 32px));max-height:64vh;background:#fff;border-radius:18px;box-shadow:0 18px 44px rgba(10,20,40,.35);display:none;flex-direction:column;overflow:hidden}
.cpanel.open{display:flex}.cpanel.top{top:62px;bottom:auto}
.topcart{background:linear-gradient(#22c55e,#15803d)!important;border:2px solid #fff!important;color:#fff;border-radius:99px;font:800 14px 'Source Sans 3';padding:8px 14px;cursor:pointer;display:inline-flex;align-items:center;gap:7px;box-shadow:0 0 0 2px #000}.topcart .cn{background:#fff;color:#14532d;border-radius:99px;min-width:22px;height:22px;display:inline-flex;align-items:center;justify-content:center;font-size:13px}.hero-cart{padding:10px 16px}
.wbtns{display:flex;align-items:stretch;height:30px;background:#202020;border-radius:8px;overflow:hidden}.wbtns .wb{width:38px;display:flex;align-items:center;justify-content:center;background:transparent;border:0;color:#fff;font-size:0;cursor:pointer;padding:0}.wbtns .wb:hover{background:rgba(255,255,255,.14)}.wbtns .wx{background:#e81123}.wbtns .wx:hover{background:#ff2d40}
.cpanel header{background:var(--navy);color:#fff;padding:13px 16px;display:flex;justify-content:space-between;align-items:center}
.cpanel header b{font-size:16px}.cpanel header button{background:none;border:0;color:#fff;font-size:24px;cursor:pointer;line-height:1}
.cbody{padding:12px 14px;overflow:auto;display:flex;flex-direction:column;gap:8px}
.citem{display:flex;gap:10px;align-items:center;border-bottom:1px solid #eef2f9;padding-bottom:8px}
.citem img{width:38px;height:50px;object-fit:cover;object-position:top;border-radius:4px;background:#eef2f9}
.citem .cn{flex:1;min-width:0;font-size:13px;font-weight:600;line-height:1.25}
.citem .cn small{display:block;color:var(--mut);font-weight:500}
.cq{display:flex;align-items:center;gap:5px}
.cq button{width:24px;height:24px;border-radius:6px;border:1px solid var(--line);background:#fff;cursor:pointer;font-weight:700;color:var(--navy);line-height:1}
.cfoot{padding:12px 14px;border-top:1px solid #eef2f9;display:flex;flex-direction:column;gap:8px;background:#fafcff}
.cfoot .tot{display:flex;justify-content:space-between;font-weight:700;color:var(--navy-deep)}
.btn.add{background:#00a650;color:#fff;border:1px solid #009247;font-weight:800;padding:10px 14px;display:inline-flex;align-items:center;justify-content:center;gap:8px;box-shadow:0 3px 10px rgba(0,166,80,.28)}
.btn.add:hover{background:#009247;transform:translateY(-1px)}
.btn.add:active{transform:translateY(0)}
.btn.add svg{width:19px;height:19px;flex:none}
.actions{display:flex;flex-direction:column;gap:8px;margin-top:10px}
.actions .btn{width:100%;min-height:46px;display:inline-flex;align-items:center;justify-content:center;gap:8px;text-align:center;font-size:15px}
@keyframes chama{0%,100%{box-shadow:0 0 0 0 rgba(255,122,40,0)}50%{box-shadow:0 0 0 4px rgba(255,150,70,.6),0 0 20px 6px rgba(255,70,100,.6)}}
@keyframes sino{0%,60%,100%{transform:rotate(0)}66%{transform:rotate(18deg)}72%{transform:rotate(-15deg)}78%{transform:rotate(10deg)}84%{transform:rotate(-6deg)}90%{transform:rotate(2deg)}}
.actions .btn.avisar,.actions .btn.avisar:hover{background:linear-gradient(90deg,#d84800,#d5175e);color:#fff;border:2px solid #fff;font-weight:800;line-height:1.15;padding:8px 10px;animation:chama 2.8s ease-in-out var(--d,0s) infinite}
.actions .btn.avisar:hover{filter:brightness(1.1)}
.btn.avisar svg{width:22px;height:22px;flex:none;transform-origin:50% 10%;animation:sino 2.8s ease-in-out var(--d,0s) infinite}
@media(prefers-reduced-motion:reduce){.actions .btn.avisar,.btn.avisar svg{animation:none}}
.toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,20px);background:var(--navy-deep);color:#fff;padding:10px 18px;border-radius:99px;font-weight:600;font-size:14px;opacity:0;pointer-events:none;transition:.25s;z-index:60}
.toast.on{opacity:1;transform:translate(-50%,0)}
.wpanel{position:fixed;right:16px;bottom:74px;z-index:45;width:min(360px,calc(100vw - 32px));background:#fff;border-radius:18px;box-shadow:0 18px 44px rgba(10,20,40,.35);display:none;overflow:hidden}
.wpanel.open{display:block}
.wpanel header{background:#1f9d57;color:#fff;padding:14px 16px;display:flex;justify-content:space-between;align-items:center}
.wpanel header b{font-size:16px}.wpanel header button{background:none;border:0;color:#fff;font-size:26px;cursor:pointer;line-height:1}
.wbody{padding:14px 16px 16px;display:flex;flex-direction:column;gap:10px;max-height:72vh;overflow:auto}
.wbody label.t{font-size:12px;font-weight:700;color:var(--mut);text-transform:uppercase;letter-spacing:.06em}
.opt{display:flex;gap:8px;align-items:flex-start;border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;font-size:14px;cursor:pointer}
.opt:has(input:checked){border-color:#1f9d57;background:#eaf7f0}
.opt input{margin-top:3px;accent-color:#1f9d57}
.wbody select,.wbody textarea{width:100%;border:1.5px solid var(--line);border-radius:10px;padding:9px 10px;font:500 14px 'Source Sans 3';outline:none}
.wbody textarea{min-height:92px;resize:vertical}
.wbody .btn.wa{text-align:center;padding:12px}
.wfoot{position:sticky;bottom:-16px;background:#fff;margin:0 -16px -16px;padding:10px 16px 14px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:6px;box-shadow:0 -8px 14px -10px rgba(0,0,0,.25)}
.tip{background:#fff8e1;border:1.5px solid #ecd58a;border-radius:10px;padding:10px 12px;font-size:13.5px;line-height:1.5;color:#4a3d00}.wbody small{color:var(--mut);font-size:12px}

/* certames */
.certs{display:flex;flex-wrap:wrap;gap:10px;padding:2px 2px 6px;flex:1 1 100%}
.conteudo{display:grid;grid-template-columns:190px 1fr;gap:24px;align-items:start;margin-top:10px}
.lista{min-width:0}
.resumo{margin:8px 0 2px;font:600 17px 'Source Sans 3';color:#d6def2}
.resumo b{color:#fde68a;font-weight:800}
.subtipo{margin:22px 0 12px;font:800 22px 'Source Sans 3';letter-spacing:.06em;text-transform:uppercase;color:var(--gold-light,#fde68a);text-shadow:0 2px 6px rgba(0,0,0,.6);display:flex;align-items:center;gap:10px}
.subtipo:after{order:3;content:"";flex:1;height:2px;background:linear-gradient(90deg,rgba(253,230,138,.65),transparent)}
.subtipo small{order:1;font:800 15px 'Source Sans 3';letter-spacing:0;color:#1a1200;background:#fcd34d;border-radius:99px;padding:2px 11px;text-shadow:none}
@media(max-width:600px){.subtipo{font-size:18px}}
.indice{position:sticky;top:18px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px;box-shadow:0 6px 18px rgba(15,37,71,.06)}
.indice small{font-weight:600;color:var(--mut);font-size:11px}.indice hr{border:0;border-top:1px solid #0001;margin:10px 0}.indice b{display:block;font:700 12px 'Source Sans 3';text-transform:uppercase;letter-spacing:.08em;color:var(--mut);margin:2px 0 8px}
.indice a{display:block;padding:7px 9px;border-radius:8px;color:var(--navy);font:600 13.5px 'Source Sans 3';cursor:pointer}
.indice a:hover{background:#eef3fb}
.indice a.on{background:var(--navy);color:#fff}
.indice hr{border:0;border-top:1px solid var(--line);margin:8px 0}
@media(max-width:900px){.conteudo{grid-template-columns:1fr}.indice{position:static;display:flex;flex-wrap:wrap;gap:4px;align-items:center}.indice b{width:100%;margin:0}.indice a{padding:5px 8px}.indice hr{display:none}}
.cert{flex:0 0 auto;min-width:150px;max-width:210px;scroll-snap-align:start;text-align:left;background:#fff;border:1px solid #e3eaf6;border-radius:14px;padding:9px 13px;cursor:pointer;font:600 14px 'Source Sans 3';color:var(--navy);transition:.15s}
.cert b{display:block;font-size:15px;line-height:1.2}.cert small{display:block;color:var(--mut);font-weight:600;margin-top:3px;font-size:12px}
.cert{display:flex;align-items:center;gap:10px}
.cert.cert-conc{background:var(--gold);border-color:var(--gold);color:#2b2100;text-decoration:none}
.cert .ct{display:block;min-width:0}
.cert .ic{flex:0 0 36px;width:36px;height:36px;border-radius:11px;background:var(--azul-claro,#e8f1ff);display:flex;align-items:center;justify-content:center;color:var(--navy)}
.cert .ic svg{width:22px;height:22px;display:block}
.cert.on .ic{background:rgba(255,255,255,.16);color:#fff}
.cert:hover{border-color:var(--navy)}.cert.on{background:var(--navy);border-color:var(--navy);color:#fff}.cert.on small{color:var(--gold-light)}
.info-cert{margin-top:22px;background:linear-gradient(135deg,#fff,#f4f8ff);border:2px solid var(--line);border-left:6px solid var(--gold);border-radius:16px;padding:20px 22px;display:none;animation:subir .4s ease}
.info-cert.show{display:block}
@keyframes subir{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.info-cert h2{font-family:'Playfair Display',serif;color:var(--navy-deep);font-size:26px;margin-bottom:4px}
.st{display:inline-block;font-size:12.5px;font-weight:700;padding:4px 11px;border-radius:99px;margin:4px 0 10px}
.st.open{background:#dff5e8;color:#14683d}.st.closed{background:#fde8d4;color:#8a4300}.st.soon{background:#e5ecfa;color:var(--navy)}.st.done{background:#eceff3;color:#4b5563}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:8px 0 14px}
.fact{background:#fff;border:1px solid var(--line);border-radius:10px;padding:9px 12px}.fact small{display:block;color:var(--mut);font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.05em}.fact span{font-weight:700;color:var(--navy-deep)}
.dlinks{margin:10px 0 16px}.links{display:flex;flex-wrap:wrap;gap:8px}.links a{text-decoration:none;font:700 14px 'Source Sans 3';padding:9px 14px;border-radius:10px;background:var(--navy);color:#fff}.links a.alt{background:#fff;color:var(--navy);border:1.5px solid var(--navy)}
.dt{color:#c62828;font-weight:800;font-size:1.16em;white-space:nowrap}
.fact.hot span{font-size:1.3em}
.fact.hot{border-color:#f0b4b4;background:#fff5f5}
.note{font-size:13px;color:var(--mut);margin-top:10px}
/* miniaturas: páginas empilhadas; a folha que vira é desenhada por virar.js */
.book{position:absolute;inset:0;z-index:0}
.pg{position:absolute;inset:0;background:#fff}
.pg>.f{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}
.book:after{content:"";position:absolute;left:0;top:0;bottom:0;width:7px;background:linear-gradient(90deg,rgba(0,0,0,.35),transparent);z-index:99;pointer-events:none}
.dots{position:absolute;left:0;right:0;bottom:10px;display:flex;gap:5px;justify-content:center;pointer-events:none;z-index:2}
.dots i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.55);transition:.3s}.dots i.on{background:var(--gold);width:16px;border-radius:4px}
.cover:before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,transparent 70%,rgba(15,37,71,.35));pointer-events:none}
.badge,.peek{z-index:2}
@media(max-width:720px){.certs{display:flex;flex-wrap:nowrap;overflow-x:auto;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;gap:8px}.cert{flex:none}.cert{min-width:0;max-width:none;min-height:42px;padding:8px 14px;border-radius:99px}.cert .ic,.cert small{display:none}.cert b{font-size:14px;white-space:nowrap}.box{grid-template-columns:1fr}.stage img.big{max-height:52vh}.grid{grid-template-columns:repeat(2,1fr);gap:12px}.info h3{font-size:15px}.price{font-size:20px}.row{flex-direction:column;align-items:stretch;gap:6px}.row .btn{text-align:center}.info{padding:12px}#q{width:100%}.fab{padding:11px 16px}}

/* ---- redesign: topo compacto, catálogo logo na primeira tela, visual mais sóbrio ---- */
header.hero{padding:44px 0 56px}
header.hero:after{display:none}
.eyebrow{font-size:11px;letter-spacing:.2em}
h1{font-size:clamp(26px,4vw,40px);margin:8px 0 10px}
.hero p{font-size:16px;max-width:560px;margin:0}
.perks{gap:8px;margin-top:16px}
.perk{background:transparent;border:0;padding:0 14px 0 0;font-size:13px;font-weight:600;color:#cfe0fb}
.tools{margin-top:-28px}
.bar{border-radius:12px;box-shadow:0 6px 22px rgba(15,37,71,.12);padding:12px 14px}
.card{border-radius:12px;box-shadow:0 2px 10px rgba(15,37,71,.08)}
.card:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(15,37,71,.15)}
section.grupo{margin-top:26px}
section.grupo h2{font-size:22px}
@media(max-width:720px){
 header.hero{padding:20px 0 40px}
 .eyebrow{font-size:10px;margin-right:110px}
 h1{font-size:25px;margin:6px 0 8px}
 .hero p{font-size:14px;max-width:none}
 .perks{display:none}
 .hero-acts{top:12px;right:12px;gap:6px}.hero-wa{padding:8px 14px;font-size:14px}.hero-cart{padding:8px 12px!important;font-size:14px!important}
 .tools{margin-top:-22px}
 .bar{padding:10px}
 #tipos{margin-top:8px!important}
 #q{min-width:0;margin-top:2px}
 .indice{display:none}
 section.grupo{margin-top:20px}
 section.grupo h2{font-size:19px}
}
.sec-link{display:inline-block;margin-top:2px;font:600 13px 'Source Sans 3';color:var(--gold-light,#fde68a);opacity:.9;text-decoration:underline;text-underline-offset:3px}
.sec-link:hover{opacity:1}
.rot{font:800 11px 'Source Sans 3';letter-spacing:.09em;text-transform:uppercase;color:var(--mut);align-self:center;min-width:62px}
#series .chip,#tipos .chip{font-size:13.5px;padding:6px 12px}
.indice{max-height:calc(100vh - 36px);overflow:auto}.indice a.sub{font-weight:500;font-size:12.5px;padding:4px 9px 4px 16px;color:var(--mut)}.ic16{vertical-align:-3px}.ck{vertical-align:-2px}
.foot-sec{margin:0 0 8px}.foot-sec a{color:var(--gold-light);font-weight:700}
@media(max-width:720px){.rot{display:none}#series .chip,#tipos .chip{flex:none}}
.ledw{display:block;position:relative;overflow:hidden;background:#082A1C url(img/giz-fundo.png);border:3px solid #6b4a2b;border-radius:10px;padding:7px 0;box-shadow:inset 0 0 18px rgba(0,0,0,.35)}
.led{display:inline-flex;white-space:nowrap;padding-left:0;font:300 28px 'Playwrite BR','Comic Sans MS',cursive;letter-spacing:0;line-height:1.2;color:#ffffff;text-shadow:0 0 1px rgba(255,255,255,.7),-1px 0 0 rgba(255,255,255,.25);filter:url(#giz);animation:ledmv 7s linear infinite}
.ledw:hover .led{animation-play-state:paused}
.ledg{flex:none;padding-right:3em}
.ledg .gb{color:#f6f4ea;text-shadow:0 0 2px rgba(255,255,255,.7),1px 1px 0 rgba(255,255,255,.35)}
.ledg .gy{color:#ffd400;text-shadow:0 0 1px rgba(255,212,0,.7)}
@keyframes ledmv{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media(max-width:900px){.led{font-size:20px}}
#chips,#tipos,#series,.certs{scrollbar-width:none;-ms-overflow-style:none}
#chips::-webkit-scrollbar,#tipos::-webkit-scrollbar,#series::-webkit-scrollbar,.certs::-webkit-scrollbar{display:none;width:0;height:0}
#chips,#tipos,#series{padding-top:0!important;padding-bottom:0!important;gap:6px!important}
#tipos,#series{margin-top:-2px!important}
#tipos .chip,#series .chip{padding-top:4px!important;padding-bottom:4px!important}
#chips .cert{min-height:0!important;padding-top:6px!important;padding-bottom:6px!important}
.buscarow{display:flex;align-items:center;gap:12px;width:100%;flex:1 1 100%}
.buscarow #q{flex:1 1 50%;min-width:0;margin:0}
.buscarow .sec-link{flex:1 1 50%;margin:0;text-align:center;color:var(--navy);opacity:1;font:700 14px 'Source Sans 3';line-height:1.2}
@media(max-width:420px){.buscarow .sec-link{font-size:12.5px}}
#chips,#tipos,#series{flex-wrap:nowrap!important;overflow-x:auto!important}
#chips .cert,#tipos .chip,#series .chip,#tipos .rot,#series .rot{flex:none!important}
#chips .cert b{font-size:12.5px!important;line-height:1.12!important;white-space:normal!important;max-width:104px;text-align:left}
#chips .cert-conc b{max-width:118px}
#chips .cert{min-height:40px!important}
#chips .cert-ferias:not(.on){background:#fff6d6;border-color:#ffbc00}
.cartfab{bottom:10px!important;right:16px!important}
.fab{bottom:86px!important}
.cpanel{bottom:84px!important}
.wpanel{bottom:140px!important}
.hero p:has(.ledw){max-width:none!important;width:100%}
.ledw{width:100%;box-sizing:border-box}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="giz" x="-2%" y="-10%" width="104%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.4" result="d"/><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.1 1.5" result="m"/><feComposite in="d" in2="m" operator="in"/></filter></svg>
<div class="minibar" id="minibar" aria-hidden="true"><b><a class="mbhome" href="/" title="Ir para a página inicial">Loja de <em>Educação e Matemática</em></a></b><button type="button" id="mbb" class="mbb" aria-expanded="false" onclick="mbTog()"><svg class="ic16" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg> <span id="mbn">Todas</span> ▾</button><span class="mbs"></span><div id="mbt" class="mbt" hidden></div><button type="button" class="topcart" onclick="ctoggle(undefined,'top')"><svg class="ic16" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9.5" cy="20.5" r="1.6"/><circle cx="18.5" cy="20.5" r="1.6"/><path d="M2.5 3.5h2.3l2.6 11.8a1.9 1.9 0 0 0 1.9 1.5h8.7a1.9 1.9 0 0 0 1.9-1.5L21.5 7H6.2"/></svg> Ver carrinho <b class="cn">0</b></button><button type="button" onclick="wtoggle(true)">WhatsApp</button></div>
<header class="hero"><div class="wrap">
  <div class="eyebrow">Prof. Rodrigo Gonçalves Pereira</div>
  __H1__
  <p>__HP__</p>
  <div class="perks"><span class="perk"><svg class="ic16" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg> Entrega digital em PDF</span><span class="perk"><svg class="ic16" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg> Veja as páginas antes de comprar</span><span class="perk"><svg class="ic16" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg> Versão JUMBO (letra grande)</span><span class="perk"><svg class="ic16" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg> Pagamento seguro pela Eduzz</span></div>
  <div class="hero-acts"><button class="hero-cart topcart" onclick="ctoggle(undefined,'top')"><svg class="ic16" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9.5" cy="20.5" r="1.6"/><circle cx="18.5" cy="20.5" r="1.6"/><path d="M2.5 3.5h2.3l2.6 11.8a1.9 1.9 0 0 0 1.9 1.5h8.7a1.9 1.9 0 0 0 1.9-1.5L21.5 7H6.2"/></svg> Ver carrinho <b class="cn">0</b></button>
  <button class="hero-wa" onclick="wtoggle(true)"><svg class="wai" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg> Falar no WhatsApp <small>tire dúvidas · peça seu material</small></button></div>
</div></header>

<div class="wrap tools"><div class="bar">
  <div class="certs" id="chips"></div>
  <div class="certs" id="tipos" style="margin-top:10px"></div>
  <div class="certs" id="series" style="margin-top:6px"></div>
  <div class="buscarow"><input id="q" type="search" placeholder="__BUSCA__">__NAVLINK__</div>
</div></div>

<div class="wrap"><div class="info-cert" id="infoc"></div></div>
<div class="conteudo wrap">
  <aside class="indice">
__INDICE__
  </aside>
  <div class="lista">
    <div id="destaque"></div>
    <p class="resumo" id="resumo"></p>
    <main id="main"></main>
  </div>
</div>
<div class="wrap empty" id="empty">Nenhum material encontrado.</div>

<footer><div class="wrap">
  <p><b>Loja de Educação e Matemática</b> — Prof. Rodrigo Gonçalves Pereira. Dúvidas ou pedidos de novos materiais: <a style="color:var(--gold-light)" href="#" onclick="wtoggle(true);return false">WhatsApp (+55 45 99969-9444)</a>.</p>
  __FOOTLINK__
  <p class="warn">Proibido o compartilhamento. Cópia não autorizada. Violação sujeita à pena de detenção e multa (Lei 9.610/98 e Art. 184 do Código Penal).</p>
</div></footer>


<button class="fab" id="fab" onclick="wtoggle()"><svg class="wai" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg> Falar no WhatsApp</button>
<div class="wpanel" id="wp" role="dialog" aria-label="Falar no WhatsApp"><header><b>Fale com o Prof. Rodrigo</b><button onclick="wtoggle()" aria-label="Fechar">×</button></header>
 <div class="wbody">
  <label class="t">Sobre o que você quer falar?</label>
  <div id="wopts"></div>
  <div id="wtip" class="tip"></div>
  <label class="t" for="wprod">Material (opcional)</label>
  <select id="wprod"></select>
  <label class="t" for="wmsg">Sua mensagem (você pode editar)</label>
  <textarea id="wmsg"></textarea>
  <div class="wfoot"><a class="btn wa" id="wgo" target="_blank" rel="noopener" href="#">Abrir WhatsApp</a>
  <small>Você será levado ao WhatsApp com a mensagem pronta (o link da loja vai junto no final); só precisa tocar em enviar.</small></div>
 </div></div>
<button class="cartfab" id="cartfab" onclick="ctoggle()"><span><svg class="ic16" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9.5" cy="20.5" r="1.6"/><circle cx="18.5" cy="20.5" r="1.6"/><path d="M2.5 3.5h2.3l2.6 11.8a1.9 1.9 0 0 0 1.9 1.5h8.7a1.9 1.9 0 0 0 1.9-1.5L21.5 7H6.2"/></svg> Carrinho</span><b id="cartn">0</b></button>
<div class="cpanel" id="cp" role="dialog" aria-label="Carrinho">
 <header><b>Seu carrinho</b><span class="wbtns"><button class="wb" onclick="ctoggle(false)" aria-label="Minimizar"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M0 5.5h10" stroke="currentColor" stroke-width="1"/></svg></button><button class="wb" onclick="ctoggle(false)" aria-label="Maximizar"><svg width="10" height="10" viewBox="0 0 10 10"><rect x=".5" y=".5" width="9" height="9" fill="none" stroke="currentColor" stroke-width="1"/></svg></button><button class="wb wx" onclick="ctoggle(false)" aria-label="Fechar"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M0 0l10 10M10 0L0 10" stroke="currentColor" stroke-width="1.1"/></svg></button></span></header>
 <div class="cbody" id="cbody"></div>
 <div class="cfoot">
  <div class="cup">
   <div class="cupbal"><svg class="ic16" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"/></svg> <a target="_blank" rel="noopener" href="https://wa.me/5545999699444?text=Ol%C3%A1%2C%20Prof.%20Rodrigo!%20Como%20fa%C3%A7o%20para%20ganhar%20o%20cupom%20de%2015%25%20de%20desconto%3F">Pergunte ao Prof. Rodrigo como ganhar o cupom</a></div>
   <div class="cuprow"><input id="cupIn" type="text" placeholder="Cupom de +15%" inputmode="tel" autocomplete="off" aria-label="Cupom de desconto"><button type="button" class="btn ghost" onclick="cupAplicar()">Aplicar</button></div>
   <div id="cupSt" class="cupst"></div>
  </div>
  <div class="emrow"><label for="emIn">Seu e-mail para a entrega</label><input id="emIn" type="email" inputmode="email" autocomplete="email" placeholder="seunome@gmail.com" oninput="emCheck()" aria-describedby="emWarn"><div id="emWarn" class="emwarn" role="alert">⚠️ A entrega é feita pelo <b>Google Drive</b>, então o e-mail precisa ser de uma <b>conta Google</b> (Gmail ou e-mail @escola.pv.gov.br). Com outro e-mail (Hotmail, Yahoo...) você não vai conseguir abrir o material.</div><div id="emOk" class="emok">✓ Conta Google: o material será compartilhado nesse e-mail.</div></div>
  <div class="tot"><span>Total</span><span id="ctot">R$ 0,00</span></div>
  <button class="btn buy" onclick="cfinal()">Enviar pedido no WhatsApp</button>
  <small style="color:var(--mut);font-size:12px">O pedido vira um código (ex.: PED-261106-A7K2). O Prof. Rodrigo recebe a lista organizada e devolve o link de pagamento.</small>
 </div>
</div>
<div class="toast" id="toast"></div>
<div class="pm" id="pm" onclick="if(event.target===this)pmFecha()"><div class="pmbox"><div class="pmbar"><input id="pmUrl" readonly onclick="this.select()" aria-label="Link do produto"><button type="button" id="pmCp" onclick="pmCopia()">Copiar link</button><button type="button" class="pmx" onclick="pmFecha()" aria-label="Fechar">×</button></div><iframe id="pmFr" title="Produto"></iframe></div></div>
<div class="modal" id="modal" onclick="if(event.target===this)fecha()"><button class="x" onclick="fecha()" aria-label="Fechar">×</button>
  <div class="box"><div class="stage"><img class="big" id="big" alt=""><div class="thumbs" id="th"></div><div class="lab" id="lab"></div></div>
  <div class="side" id="side"></div></div></div>

<script src="virar.js?v=2"></script>
<script>
const QC=(function(){try{return new URLSearchParams(location.search).get("c")}catch(e){return null}})();
const ITENS=__DATA__;
const MODO="__MODO__";
const VIS=ITENS.filter(i=>MODO==="concursos"?i.grupo!=="reforco":i.grupo==="reforco");
const WA="__WA__";
const GR=(MODO==="concursos"?[]:[["reforco","Atividades"]]).concat([["cascavel2027","Prefeitura de Cascavel 2027"],["pss","PSS SEED-PR 2027"],["cisop","CISOP Cascavel 2026"],["prefeitura","Prefeitura de Cascavel 2026"],["outros","Outros concursos"],["breve440","Cascavel 2027 · Em breve"]]);
const TIPOS=[["todos","Todas as atividades"],["se-liga","Se Liga de Matemática"],["se-liga-ef","Se Liga de Educação Financeira"],["se-liga-ing","Se Liga de Inglês"],["resumos","Resumos por conteúdo"],["jogos","Jogos para imprimir"],["pintar","Pintar por número"],["recortar","Recortar e colar"],["sei","Semanas de Estudos"],["saeb","Simulados SAEB"],["volumes","Volumes"],["apostilas","Apostilas"]];
const temT=(i,k)=>i.tipo===k||(i.tags||[]).includes(k);let filtro="todos",busca="",filtroTipo="todos";{const h=location.hash.slice(1);if(["cascavel2027","breve440","pss","cisop","prefeitura","simulado","outros"].includes(h))filtro=h}
const $=s=>document.querySelector(s);
const brl=n=>n.toFixed(2).replace(".",",");
function card(it){
  const soon=it.breve||(!it.link&&!it.wa);
  const act=it.pre?`<button class="btn wa avisar" style="--d:-${(Math.random()*3).toFixed(2)}s" onclick="wabre('${it.slug}',6)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8.5a6 6 0 0 1 12 0c0 6.5 2.5 8 2.5 8h-17S6 15 6 8.5Z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/></svg><span>Avisar-me quando sair</span></button>`:it.breve?`<button class="btn wa saiba" onclick="abre('${it.slug}')">Saiba mais</button><button class="btn wa avisar" style="--d:-${(Math.random()*3).toFixed(2)}s" onclick="wabre('${it.slug}',6)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8.5a6 6 0 0 1 12 0c0 6.5 2.5 8 2.5 8h-17S6 15 6 8.5Z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/></svg><span>Avisar-me quando sair</span></button>`:it.wa?`<button class="btn buy" onclick="wabre('${it.slug}')">Comprar no WhatsApp</button>`:soon?`<button class="btn wa avisar" style="--d:-${(Math.random()*3).toFixed(2)}s" onclick="wabre('${it.slug}',5)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8.5a6 6 0 0 1 12 0c0 6.5 2.5 8 2.5 8h-17S6 15 6 8.5Z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/></svg><span>Avisar-me quando sair</span></button>`
                 :`<a class="btn buy" target="_blank" rel="noopener" href="${it.link}">Comprar agora</a>`;
  const add=`<button class="btn add" onclick="addCart('${it.slug}')" title="Adicionar ao carrinho" aria-label="Adicionar ${it.nome} ao carrinho"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9.5" cy="20.5" r="1.6"/><circle cx="18.5" cy="20.5" r="1.6"/><path d="M2.5 3.5h2.3l2.6 11.8a1.9 1.9 0 0 0 1.9 1.5h8.7a1.9 1.9 0 0 0 1.9-1.5L21.5 7H6.2"/></svg><span>Adicionar ao carrinho</span></button>`;
  const n=it.imgs.length;
  const kit=it.tipo==='pintar'||it.tipo==='jogos'||it.tipo==='ferias';
  const carrinhoCapa=(it.breve&&!it.pre)||kit?'':null;
  const leaf=(u,k)=>`<div class="pg" style="z-index:${n-k+1}"><img class="f" decoding="async" ${k?'loading="lazy"':''} src="${u}" alt="${k?'Página '+(k+1)+' da':'Capa da'} apostila ${it.nome}"></div>`;
  const strip=(it.cimgs||it.imgs).map((u,k)=>leaf(u,k)).join("")+`<div class="pg base" style="z-index:0"><img class="f" src="${it.imgs[0]}" alt=""></div>`;
  const dots="";
  return `<article class="card" data-s="${it.slug}"><div class="cover${it.tipo==='saeb'?' neon':''}" data-n="${it.imgs.length}" onclick="abre('${it.slug}')"><div class="book">${strip}</div>${dots}<span class="badge ${soon?'soon':''}">${soon?'Em breve':'Disponível'}</span><div class="pills" style="--d:-${(Math.random()*9).toFixed(2)}s">${carrinhoCapa??`<button type="button" class="peek cartpeek" onclick="event.stopPropagation();addCart('${it.slug}')" aria-label="Adicionar ao carrinho"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9.5" cy="20.5" r="1.6"/><circle cx="18.5" cy="20.5" r="1.6"/><path d="M2.5 3.5h2.3l2.6 11.8a1.9 1.9 0 0 0 1.9 1.5h8.7a1.9 1.9 0 0 0 1.9-1.5L21.5 7H6.2"/></svg> +</button>`}<span class="peek"><svg class="ic16" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/></svg> ver</span></div></div>
  <div class="info" onclick="if(!event.target.closest('a,button'))abre('${it.slug}')"><small>${it.grupoNome}</small><h3>${it.nome}</h3><p>${dt(it.curta||it.sub)}${it.paginas?` · ${it.paginas} págs.`:''}</p>${(it.sug&&it.sug.length)?`<div class="sug"><span>Sugestão:</span>${it.sug.map(x=>`<b>${x}</b>`).join('')}</div>`:''}
  ${it.breve?'<div class="price" style="font-size:1.05rem">Em breve · ainda não disponível</div>':`<div class="price"><span>R$</span>${brl(it.preco)}</div>`}
  <div class="actions">${kit?`<a class="btn buy" href="${it.pag}/">Ver e comprar</a>`:(it.breve&&!it.pre?'':add)+act}</div></div></article>`;
}
const CERT={
 cascavel2027:{nome:"Prefeitura de Cascavel 2027",orgao:"Prefeitura Municipal de Cascavel/PR · banca: Fundação Fafipa",edital:"Edital nº 440/2026",insc:["2027-01-01","2027-01-31"],prova:"2027-02-28",
  desc:"Concurso público para Professor e Professor de Educação Infantil, com prova objetiva e redação.",
  links:[["📄 Edital nº 440/2026","https://cascavel.atende.net/subportal/concursos-e-testes-seletivos"],["🏛 Banca FAFIPA · inscrição","https://www.fundacaofafipa.org.br/concurso/4247-concurso-publico-do-municipio-de-cascavel-pr",1]],
  nota:"Pedido de isenção da taxa: 01 a 05/01/2027. Confira sempre o edital na página da banca."},
 pss:{nome:"PSS SEED-PR 2027",orgao:"Secretaria de Estado da Educação do Paraná (SEED-PR) · organização: NC/UFPR",edital:"Edital nº 52/2026 – GS/SEED",insc:["2026-07-27","2026-08-24"],prova:"2026-10-18",
  desc:"Processo Seletivo Simplificado para contratação temporária de Professor e Professor Pedagogo da rede estadual. Etapas: prova objetiva, prova de títulos e prova prática.",
  links:[["Página oficial do PSS (SEED-PR)","https://www.educacao.pr.gov.br/pss"],["Portal NC/UFPR · edital e inscrições","https://servicos.nc.ufpr.br/PortalNC/Concurso?concurso=SEED2026",1]],
  nota:"As apostilas seguem o conteúdo programático do Edital 52/2026 e incluem as normas do Paraná."},
 cisop:{nome:"CISOP Cascavel 2026",orgao:"Consórcio Intermunicipal de Saúde do Oeste do Paraná · banca: Fundação Fafipa",edital:"Edital nº 01/2026 (13/08/2026)",insc:["2026-08-18","2026-10-01"],prova:"2026-10-18",
  desc:"Concurso para emprego público do CISOP, com 31 vagas imediatas e cadastro de reserva (níveis fundamental, médio, técnico e superior).",
  links:[["Edital de abertura (PDF)","https://anexos-r2.selecao.net.br/uploads/281/concursos/4206/anexos/c60930a2-c3d3-47ae-8add-8087e9987994.pdf"],["Página do concurso e inscrição (Fafipa)","https://fafipa.selecao.net.br/informacoes/4206/",1]],
  nota:"Atenção: este é um concurso diferente do teste seletivo da Prefeitura de Cascavel."},
 prefeitura:{nome:"Prefeitura de Cascavel 2026",orgao:"Prefeitura Municipal de Cascavel/PR · banca: Fundação Fafipa",edital:"Edital nº 354/2026 (01/10/2026)",insc:["2026-10-05","2026-11-03"],prova:"2026-11-29",
  desc:"Teste seletivo para Professor de Educação Infantil (10 vagas), com cadastro de reserva para Monitor de Biblioteca Temporário e Professor Temporário.",
  links:[["Edital de abertura (PDF)","https://anexos-r2.selecao.net.br/uploads/281/concursos/4218/anexos/b1f17c78-013c-4f22-a1bb-01f3f8f7d1fb.pdf"],["Fazer inscrição online (Fafipa)","https://www.fundacaofafipa.org.br/inscricao/4218",1],["Página do certame","https://www.fundacaofafipa.org.br/informacoes/4218/"]],
  nota:"Pedido de isenção da taxa: 05 a 09/10/2026. Este é um edital diferente do CISOP Cascavel."},
 outros:{nome:"Abaetetuba-PA",orgao:"Prefeitura de Abaetetuba/PA",edital:"Concurso 2026",desc:"Apostila completa para o cargo de Pedagogo no concurso da Prefeitura de Abaetetuba.",links:[],nota:"Confira o edital e as datas no site da prefeitura/banca organizadora."},
 simulado:{nome:"Simulados",orgao:"Treino com questões",desc:"Simulados para treinar no estilo da prova e conferir seu desempenho.",links:[]}
};
CERT.breve440=CERT.cascavel2027;
const fmt=d=>d.split("-").reverse().join("/");
const dt=t=>String(t).replace(/\d{2}\/\d{2}\/\d{4}|\d{2}\/\d{2}(?= a )|\b\d{2} a \d{2}\/\d{2}\/\d{4}/g,m=>`<b class="dt">${m}</b>`);
function status(c){if(!c.insc)return "";const h=new Date().toISOString().slice(0,10);
  if(h<c.insc[0])return `<span class="st soon">Inscrições a partir de ${dt(fmt(c.insc[0]))}</span>`;
  if(h<=c.insc[1])return `<span class="st open">● Inscrições abertas até ${dt(fmt(c.insc[1]))}</span>`;
  if(h<=c.prova)return `<span class="st closed">Inscrições encerradas em ${dt(fmt(c.insc[1]))} · prova em ${dt(fmt(c.prova))}</span>`;
  return `<span class="st done">Prova realizada em ${dt(fmt(c.prova))}</span>`;}
function infoCert(){const el=$("#infoc");const c=CERT[filtro];
  if(!c){el.className="info-cert";el.innerHTML="";return}
  const f=[];if(c.orgao)f.push(["Órgão / banca",c.orgao]);if(c.edital)f.push(["Edital",c.edital]);
  if(c.insc)f.push(["Inscrições",fmt(c.insc[0])+" a "+fmt(c.insc[1]),1]);if(c.prova)f.push(["Prova objetiva",fmt(c.prova),1]);
  el.className="info-cert show";
  el.innerHTML=`<h2>${c.nome}</h2>${status(c)}<p>${dt(c.desc)}</p><div class="facts">${f.map(x=>`<div class="fact ${x[2]?'hot':''}"><small>${x[0]}</small><span>${dt(x[1])}</span></div>`).join("")}</div>
   ${c.links.length?`<div class="links">${c.links.map(l=>`<a class="${l[2]?'':'alt'}" target="_blank" rel="noopener" href="${l[1]}">${l[0]} ↗</a>`).join("")}</div>`:""}
   ${c.nota?`<p class="note">ℹ ${dt(c.nota)}</p>`:""}`;}
function renderC(){
  const q=busca.toLowerCase();let total=0;
  $("#main").innerHTML=GR.map(([g,nome])=>{
    if(filtro!=="todos"&&filtro!==g&&!(filtro==="cascavel2027"&&g==="breve440"))return "";
    const ORDEM={"se-liga":0,"se-liga-ef":1,"se-liga-ing":2,"resumos":2.5,"jogos":2.55,"pintar":2.6,"recortar":2.7,"sei":3,"saeb":4,"volumes":5,"apostilas":6,"breve":7};const l=ITENS.filter(i=>(filtroTipo==="todos"||temT(i,filtroTipo))&&i.grupo===g&&(i.nome+" "+i.grupoNome).toLowerCase().includes(q)).map((x,n)=>[x,n]).sort((a,b)=>((ORDEM[a[0].tipo]??9)-(ORDEM[b[0].tipo]??9))||a[1]-b[1]).map(x=>x[0]);
    total+=l.length;if(!l.length)return "";
    const NOMES={"se-liga":"Se Liga de Matemática","se-liga-ef":"Se Liga de Educação Financeira","se-liga-ing":"Se Liga de Inglês","resumos":"Resumos por conteúdo","sei":"Semanas de Estudos Intensivos","saeb":"Simulados SAEB","volumes":"Volumes","apostilas":"Apostilas","breve":"Outros cargos do edital 440/2026"};
    const porTipo={};l.forEach(i=>{(porTipo[i.tipo]=porTipo[i.tipo]||[]).push(i)});
    const dentro=Object.keys(porTipo).map(tp=>`<h3 class="subtipo">${NOMES[tp]||tp} <small>${porTipo[tp].length}</small></h3><div class="grid">${porTipo[tp].map(card).join("")}</div>`).join("");
    return `<section class="grupo"><h2>${nome}</h2>${dentro}</section>`;}).join("");
  $("#empty").style.display=total?"none":"block";
  const rot={
    todos:"Todos os materiais",volumes:"Volumes",'se-liga':"Se Liga de Matemática",'se-liga-ef':"Se Liga de Educação Financeira",'se-liga-ing':"Se Liga de Inglês",resumos:"Resumos por conteúdo",sei:"Semanas de Estudos Intensivos",saeb:"Simulados SAEB",apostilas:"Apostilas"
  };
  const nomeFiltro=filtroTipo!=="todos"?rot[filtroTipo]:(filtro!=="todos"?(GR.find(g=>g[0]===filtro)||["","Todos os materiais"])[1]:"Todos os materiais");
  const rs=$("#resumo");if(rs)rs.innerHTML=`<b>${total}</b> ${total===1?"material":"materiais"} em <b>${nomeFiltro}</b>${busca?" para “"+busca+"”":""}`;
  document.querySelectorAll(".indice a[data-tipo]").forEach(a=>a.classList.toggle("on",a.dataset.tipo===filtroTipo&&filtro==="todos"));
  document.querySelectorAll(".indice a[data-grupo]").forEach(a=>a.classList.toggle("on",a.dataset.grupo===filtro));
  infoCert();anima();
  try{history.replaceState(null,"",filtro==="todos"?location.pathname:"#"+filtro)}catch(e){}
}
function chipsC(){
  const c=g=>VIS.filter(i=>g==="todos"||i.grupo===g).length;
  const svg=(p)=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
  const IC={
    todos:svg('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
    pss:svg('<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c0 1.6 3 3 6 3s6-1.4 6-3v-5"/>'),
    cisop:svg('<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6V3Z"/>'),
    prefeitura:svg('<path d="M3 21h18"/><path d="M5 21V9l7-4 7 4v12"/><path d="M9 21v-6h6v6"/>'),
    reforco:svg('<path d="M4 19V5a2 2 0 0 1 2-2h3v16H6a2 2 0 0 0-2 2Z"/><path d="M9 3h4v16H9z"/><path d="m13 5 3-1 4 15-3 1z"/>'),
    outros:svg('<circle cx="12" cy="12" r="9"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5L16 8Z"/>')
  };
  IC.cascavel2027=IC.breve440=IC.prefeitura;
  $("#chips").innerHTML=[["todos","Todos os certames"],...GR].map(([k,n])=>`<button class="cert ${filtro===k?'on':''}" onclick="filtro='${k}';chips();render();document.getElementById('infoc').scrollIntoView({behavior:'smooth',block:'start'})"><span class="ic">${IC[k]||IC.outros}</span><span class="ct"><b>${n}</b><small>${c(k)} ${c(k)===1?'material':'materiais'}</small></span></button>`).join("");
}
function tiposC(){
  const svg=(p)=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
  const I={
    todos:svg('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
    volumes:svg('<path d="M21 8 12 3 3 8v8l9 5 9-5V8Z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>'),
    'se-liga-ef':svg('<circle cx="12" cy="12" r="9"/><path d="M14.5 8.5c-.6-.8-1.5-1.2-2.6-1.2-1.6 0-2.7.8-2.7 2s1 1.7 2.8 2.1c1.8.4 2.8.9 2.8 2.1 0 1.2-1.1 2-2.8 2-1.2 0-2.2-.5-2.9-1.3M12 5.8v1.5M12 16.7v1.5"/>'),
    resumos:svg('<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 12h7M9 16h7"/>'),
    'se-liga-ing':svg('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'),
    'se-liga':svg('<path d="M12 6c-2-2-5-2-8-1v13c3-1 6-1 8 1 2-2 5-2 8-1V5c-3-1-6-1-8 1Z"/><path d="M12 6v13"/>'),
    saeb:svg('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9z"/><path d="M9 11h6M9 15h6"/>'),
    apostilas:svg('<path d="M4 19V5a2 2 0 0 1 2-2h3v16H6a2 2 0 0 0-2 2Z"/><path d="M9 3h4v16H9z"/><path d="m13 5 3-1 4 15-3 1z"/>')
  };
  const c=k=>k==='todos'?ITENS.length:ITENS.filter(i=>temT(i,k)).length;
  $("#tipos").innerHTML=TIPOS.map(([k,n])=>`<button class="cert ${filtroTipo===k?'on':''}" onclick="setTipo('${k}')"><span class="ic">${I[k]||I.todos}</span><span class="ct"><b>${n}</b><small>${c(k)} ${c(k)===1?'material':'materiais'}</small></span></button>`).join("");
  var mt=document.getElementById("mbt");if(mt){mt.innerHTML=TIPOS.map(([k,n])=>`<button class="${filtroTipo===k?"on":""}" onclick="mbTog(false);setTipo('${k}')">${n}<small>${c(k)} ${c(k)===1?"material":"materiais"}</small></button>`).join("");var nn=document.getElementById("mbn");if(nn)nn.textContent=(TIPOS.find(x=>x[0]===filtroTipo)||TIPOS[0])[1]}
}
function mbTog(v){var t=document.getElementById("mbt"),b=document.getElementById("mbb");if(!t)return;var o=(v===undefined)?t.hidden:v;t.hidden=!o;b.setAttribute("aria-expanded",o?"true":"false")}
document.addEventListener("click",function(e){if(!e.target.closest(".minibar"))mbTog(false)});
function setGrupo(g){filtro=g;filtroTipo="todos";chips();tipos();render();document.getElementById('infoc').scrollIntoView({behavior:'smooth',block:'start'})}

/* ===== atividades (loja principal) x concursos (seção secundária) ===== */
const SVG=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
const ICA={ferias:SVG('<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>'),todos:SVG('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
 consciencia:SVG('<path d="M12 3 21 12 12 21 3 12Z"/><path d="M12 8 16 12 12 16 8 12Z"/><circle cx="12" cy="12" r=".6" fill="currentColor"/>'),
 matematica:SVG('<circle cx="12" cy="12" r="9"/><path d="M7.5 12h9"/><circle cx="12" cy="8.3" r=".9" fill="currentColor"/><circle cx="12" cy="15.7" r=".9" fill="currentColor"/>'),
 financeira:SVG('<circle cx="12" cy="12" r="9"/><path d="M14.5 8.5c-.6-.8-1.5-1.2-2.6-1.2-1.6 0-2.7.8-2.7 2s1 1.7 2.8 2.1c1.8.4 2.8.9 2.8 2.1 0 1.2-1.1 2-2.8 2-1.2 0-2.2-.5-2.9-1.3M12 5.8v1.5M12 16.7v1.5"/>'),
 historia:SVG('<path d="M7 3h11a2 2 0 0 1 2 2v13a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-1h4"/><path d="M7 3v14a2 2 0 0 1-2 2"/><path d="M11 8h5M11 12h5"/>'),
 portugues:SVG('<path d="M12 6c-2-2-5-2-8-1v13c3-1 6-1 8 1 2-2 5-2 8-1V5c-3-1-6-1-8 1Z"/><path d="M12 6v13"/>'),
 ingles:SVG('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'),
 ciencias:SVG('<path d="M9 3h6M10 3v6L4.5 19a1.6 1.6 0 0 0 1.4 2.4h12.2a1.6 1.6 0 0 0 1.4-2.4L14 9V3"/><path d="M7.5 15h9"/>')};
const CATS=[["ferias","Férias"],["todos","Todas as atividades"],["matematica","Matemática"],["financeira","Educação Financeira"],["historia","História"],["portugues","Língua Portuguesa"],["ingles","Inglês"],["ciencias","Ciências"],["consciencia","Dia da Consciência Negra"]];
const SERIES=[["todas","Todas as séries"],["3","3º ano"],["5","5º ano"],["6","6º ano"],["7","7º ano"],["8","8º ano"],["9","9º ano"],["em","Ensino Médio"]];
const COLEC=[["todos","Todas as coleções"],["se-liga","Se Liga de Matemática"],["se-liga-ef","Se Liga de Educação Financeira"],["sei","Semanas de Estudos"],["saeb","Simulados SAEB"],["volumes","Volumes"],["album","Álbuns"],["cn","Dia da Consciência Negra"],["caca","Caça-palavras"],["pintar","Pintar por número"],["jogos","Jogos para imprimir"]];
const NOMEST={"ferias":"Atividades de férias","jogos":"Jogos para imprimir","pintar":"Pintar por número","recortar":"Recortar e colar","cn":"Dia da Consciência Negra","caca":"Caça-palavras","se-liga":"Se Liga de Matemática","se-liga-ef":"Se Liga de Educação Financeira","se-liga-ing":"Se Liga de Inglês","resumos":"Resumos por conteúdo","sei":"Semanas de Estudos Intensivos","saeb":"Simulados SAEB","volumes":"Volumes","album":"Álbuns de multiplicação"};
const ORD={"se-liga":0,"se-liga-ef":1,"se-liga-ing":2,"resumos":2.5,"sei":3,"saeb":4,"volumes":5,"album":6,"cn":7,"caca":8};
let filtroSerie="todas";
/* página inicial: o certame de Cascavel 440/2026 vem primeiro até o dia da prova */
function destaque(){
  const el=$("#destaque");if(!el)return;
  const c=CERT.cascavel2027,l=ITENS.filter(i=>i.grupo==="cascavel2027").concat(ITENS.filter(i=>i.pre));
  if(!l.length||filtro!=="todos"||filtroSerie!=="todas"||filtroTipo!=="todos"||busca||new Date().toLocaleDateString("sv-SE",{timeZone:"America/Sao_Paulo"})>c.prova){el.innerHTML="";return}
  const n=ITENS.filter(i=>i.grupo==="breve440"&&!i.pre).length;
  el.innerHTML=`<section class="grupo destaque"><h2>${c.nome}</h2><p class="dsub">${dt("Edital nº 440/2026 · inscrições 01/01/2027 a 31/01/2027 · prova objetiva em "+fmt(c.prova))}</p><div class="links dlinks"><a class="alt" target="_blank" rel="noopener" href="https://cascavel.atende.net/subportal/concursos-e-testes-seletivos">📄 Edital nº 440/2026 ↗</a><a target="_blank" rel="noopener" href="https://www.fundacaofafipa.org.br/concurso/4247-concurso-publico-do-municipio-de-cascavel-pr">🏛 Banca FAFIPA · inscrição ↗</a></div><p class="dsub"><b>Educação Infantil 40h:</b> R$ 4.255,90 a R$ 7.477,16 · <b>Professor 20h:</b> R$ 2.808,84 a R$ 3.738,59. Cada apostila: 146 páginas, disciplinas do edital, redação com modelos, 60 questões (30 comentadas + 30 com gabarito), PDF com entrega imediata no e-mail. Veja as páginas reais nos cartões abaixo.</p><div class="grid">${l.map(card).join("")}</div><p style="margin:16px 0 0"><a href="https://chk.eduzz.com/hxhc3oll" target="_blank" rel="noopener" style="display:inline-block;margin:0 8px 8px 0;background:#f5b301;color:#111;font-weight:800;padding:14px 20px;border-radius:99px;text-decoration:none">Anos Iniciais — R$ 20 · Comprar</a><a href="https://chk.eduzz.com/ui6lyxnx" target="_blank" rel="noopener" style="display:inline-block;background:#f5b301;color:#111;font-weight:800;padding:14px 20px;border-radius:99px;text-decoration:none">Educação Infantil — R$ 20 · Comprar</a></p>${n?`<a class="btn wa dmais" href="concursos.html#cascavel2027">Ver os outros ${n} cargos do edital (em breve)</a>`:""}</section>`;
}
function renderA(){
  const q=busca.toLowerCase();
  const l=VIS.filter(i=>(filtro==="todos"||(i.cat||[]).includes(filtro))&&(filtroSerie==="todas"||(i.serie||[]).includes(filtroSerie))&&(filtroTipo==="todos"||temT(i,filtroTipo))&&(i.nome+" "+i.sub).toLowerCase().includes(q))
    .map((x,n)=>[x,n]).sort((a,b)=>((ORD[a[0].tipo]??9)-(ORD[b[0].tipo]??9))||a[1]-b[1]).map(x=>x[0]);
  const inicio=filtro==="todos"&&filtroSerie==="todas"&&filtroTipo==="todos"&&!busca;
  const pri=x=>x.slug==="pacote-pintar"?0:x.slug.startsWith("kit-")?2:1;
  const fer=(inicio||filtro==="ferias")?l.filter(i=>(i.cat||[]).includes("ferias")).sort((a,b)=>pri(a)-pri(b)):[];
  const porTipo={};l.filter(i=>!fer.includes(i)).forEach(i=>{(porTipo[i.tipo]=porTipo[i.tipo]||[]).push(i)});
  $("#main").innerHTML=Object.keys(porTipo).map(tp=>`<section class="grupo"><h3 class="subtipo">${NOMEST[tp]||tp} <small>${porTipo[tp].length}</small></h3><div class="grid">${porTipo[tp].map(card).join("")}</div></section>`).join("");
  $("#empty").style.display=l.length?"none":"block";
  const nc=(CATS.find(c=>c[0]===filtro)||CATS[0])[1],ns=(SERIES.find(c=>c[0]===filtroSerie)||SERIES[0])[1];
  const rs=$("#resumo");if(rs)rs.innerHTML=`<b>${l.length}</b> ${l.length===1?"atividade":"atividades"} · <b>${filtro==="todos"?"todas as disciplinas":nc}</b>${filtroSerie!=="todas"?" · <b>"+ns+"</b>":""}${busca?" · “"+busca+"”":""}`;
  document.querySelectorAll(".indice a[data-cat]").forEach(a=>a.classList.toggle("on",a.dataset.cat===filtro));
  document.querySelectorAll(".indice a[data-serie]").forEach(a=>a.classList.toggle("on",a.dataset.serie===filtroSerie));
  document.querySelectorAll(".indice a[data-tipo]").forEach(a=>a.classList.toggle("on",a.dataset.tipo===filtroTipo));
  const el=$("#infoc");if(el){el.className="info-cert";el.innerHTML=""}
  destaque();
  if(fer.length){const d=$("#destaque");if(d)d.innerHTML=`<section class="grupo destaque ferias-top"><h2>Atividades de férias</h2><p class="dsub">Para imprimir hoje e brincar: ${fer.length===1?"1 opção":fer.length+" opções"} a partir de R$ 8</p><div class="grid">${fer.map(card).join("")}</div></section>`+d.innerHTML}
  anima();
  try{const hh=hashDe();history.replaceState(null,"",hh?"#"+hh:location.pathname)}catch(e){}
}
function chipsA(){
  const c=k=>VIS.filter(i=>k==="todos"||(i.cat||[]).includes(k)).length;
  const lista=CATS.filter(x=>x[0]==="todos"||c(x[0]));
  const conc=`<a class="cert cert-conc" href="concursos.html#cascavel2027"><span class="ct"><b>Concurso Cascavel 2027</b><small>2 apostilas · prova 28/02</small></span></a>`;
  const chip=([k,n])=>`<button class="cert ${filtro===k?'on':''}${k==='ferias'?' cert-ferias':''}" onclick="setCat('${k}')"><span class="ic">${ICA[k]}</span><span class="ct"><b>${n}</b><small>${c(k)} ${c(k)===1?'atividade':'atividades'}</small></span></button>`;
  const bt=lista.map(chip);bt.splice(lista[0]&&lista[0][0]==="ferias"?1:0,0,conc);
  $("#chips").innerHTML=bt.join("");
  const mt=document.getElementById("mbt");if(mt){const m=lista.map(([k,n])=>`<button class="${filtro===k?"on":""}" onclick="mbTog(false);setCat('${k}')">${n}<small>${c(k)} ${c(k)===1?"atividade":"atividades"}</small></button>`);m.splice(lista[0]&&lista[0][0]==="ferias"?1:0,0,`<button onclick="location.href='concursos.html#cascavel2027'">Concurso Cascavel 2027<small>2 apostilas</small></button>`);mt.innerHTML=m.join("");const nn=document.getElementById("mbn");if(nn)nn.textContent=(CATS.find(x=>x[0]===filtro)||["","Todas as atividades"])[1]}
}
function tiposA(){
  const cs=k=>VIS.filter(i=>filtro==="todos"||(i.cat||[]).includes(filtro)).filter(i=>k==="todas"||(i.serie||[]).includes(k)).length;
  $("#series").innerHTML='<span class="rot">Série</span>'+SERIES.filter(x=>x[0]==="todas"||cs(x[0])).map(([k,n])=>`<button class="chip ${filtroSerie===k?'on':''}" onclick="setSerie('${k}')">${n}<small>${cs(k)}</small></button>`).join("");
  const ct=k=>VIS.filter(i=>k==="todos"||temT(i,k)).length;
  $("#tipos").innerHTML='<span class="rot">Coleção</span>'+COLEC.filter(x=>x[0]==="todos"||ct(x[0])).map(([k,n])=>`<button class="chip ${filtroTipo===k?'on':''}" onclick="setTipo('${k}')">${n}<small>${ct(k)}</small></button>`).join("");
}
function chipsM(){chipsC();const mt=document.getElementById("mbt");if(mt){mt.innerHTML=GR.map(([k,n])=>`<button class="${filtro===k?"on":""}" onclick="mbTog(false);setGrupo('${k}')">${n}</button>`).join("");const nn=document.getElementById("mbn");if(nn)nn.textContent=(GR.find(x=>x[0]===filtro)||["","Todos"])[1]}}
function render(){if(MODO==="concursos")renderC();else renderA()}
function chips(){if(MODO==="concursos")chipsM();else chipsA()}
function tipos(){if(MODO==="concursos"){const t=$("#tipos"),s=$("#series");if(t)t.style.display="none";if(s)s.style.display="none"}else tiposA()}
function rola(id){const e=document.getElementById(id);if(e)e.scrollIntoView({behavior:'smooth',block:'start'})}
function limpa(){filtro="todos";filtroSerie="todas";filtroTipo="todos"}
function setCat(k){limpa();filtro=k;chips();tipos();render();rola('main')}
function setSerie(k){limpa();filtroSerie=k;chips();tipos();render();rola('main')}
function setTipo(t){limpa();filtroTipo=t;chips();tipos();render();rola('main')}
function hashDe(){return filtro!=="todos"?"cat-"+filtro:filtroSerie!=="todas"?"serie-"+filtroSerie:filtroTipo!=="todos"?"col-"+filtroTipo:""}
function aplicaHash(h){if(MODO==="concursos")return;limpa();
  if(h.startsWith("cat-")&&CATS.some(c=>c[0]===h.slice(4)))filtro=h.slice(4);
  else if(h.startsWith("serie-")&&SERIES.some(c=>c[0]===h.slice(6)))filtroSerie=h.slice(6);
  else if(h.startsWith("col-")&&COLEC.some(c=>c[0]===h.slice(4)))filtroTipo=h.slice(4);}
addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(/^(cat|serie|col)-/.test(h)){aplicaHash(h);chips();tipos();render();rola('main')}});
/* miniaturas animadas: cada capa vira suas folhas sozinha, no próprio ritmo */
let io=null,rolando=false,tRol=null,ultimaVirada=0;
const todas=()=>[...document.querySelectorAll(".cover")];
/* enquanto a página rola, ou com o mouse/dedo em cima ou perto do item, fica só a capa parada */
const PERTO=40;let ponto=null,tToque=null;
function confere(){todas().forEach(cv=>{if(!cv._pause)return;
  const r=(cv.closest(".card")||cv).getBoundingClientRect();
  const perto=!!ponto&&ponto.x>r.left-PERTO&&ponto.x<r.right+PERTO&&ponto.y>r.top-PERTO&&ponto.y<r.bottom+PERTO;
  if(perto===!!cv._perto)return;
  cv._perto=perto;
  if(perto)cv._pause();else if(cv._vis)cv._play();
});}
addEventListener("scroll",e=>{const t=e.target;
  /* só a rolagem da página ou de uma prateleira com capas conta */
  if(t!==document&&!(t.querySelector&&t.querySelector(".cover")))return;
  if(!rolando){rolando=true;document.documentElement.classList.add("rolando");todas().forEach(cv=>cv._pause&&cv._pause())}
  clearTimeout(tRol);tRol=setTimeout(()=>{rolando=false;document.documentElement.classList.remove("rolando");confere();todas().forEach(cv=>cv._vis&&cv._play&&cv._play())},500)},{capture:true,passive:true});
addEventListener("pointermove",e=>{if(e.pointerType==="touch")return;ponto={x:e.clientX,y:e.clientY};confere()},{passive:true});
document.addEventListener("pointerleave",()=>{ponto=null;confere()});
addEventListener("touchstart",e=>{const t=e.touches[0];if(!t)return;clearTimeout(tToque);ponto={x:t.clientX,y:t.clientY};confere()},{passive:true});
["touchend","touchcancel"].forEach(n=>addEventListener(n,()=>{clearTimeout(tToque);tToque=setTimeout(()=>{ponto=null;confere()},4000)},{passive:true}));
function anima(){
  if(io)io.disconnect();
  if(matchMedia("(prefers-reduced-motion: reduce)").matches||!window.virarFolha)return;
  io=new IntersectionObserver(es=>{
    es.forEach(e=>{const cv=e.target;
      if(e.isIntersecting){cv._vis=1;cv._play&&cv._play()}
      else{cv._vis=0;cv._pause&&cv._pause()}});
  },{threshold:.35});
  todas().forEach(cv=>{const n=+cv.dataset.n;if(n<2)return;
    if(cv._pause)cv._pause();
    let k=0,folha=null;
    /* tempos sorteados por card: duração da virada, pausa entre folhas e descanso na capa */
    const DUR=1150+Math.random()*550, PAG=700+Math.random()*1600, CAPA=2000+Math.random()*2800;
    const bk=cv.querySelector(".book"),pgs=[...bk.querySelectorAll(".pg:not(.base)")],base=bk.querySelector(".base img");
    const mostra=()=>pgs.forEach((p,j)=>p.style.visibility=j<k?"hidden":"");
    const depois=ms=>{clearTimeout(cv._t);cv._t=setTimeout(passo,ms)};
    cv._pause=()=>{clearTimeout(cv._t);cv._t=null;if(folha){folha.parar();folha=null}k=0;mostra()};
    cv._perto=false;
    cv._play=()=>{if(!folha&&!rolando&&!cv._perto)depois(1200+Math.random()*2800)};
    const passo=()=>{cv._t=null;
      if(!cv._vis||!cv.isConnected||cv._perto||rolando)return;
      const agora=performance.now();
      /* nunca duas capas começam juntas */
      if(agora-ultimaVirada<430)return depois(180+Math.random()*640);
      if(k>=n){k=0;mostra()}
      const img=pgs[k].querySelector("img"),prox=k+1<n?pgs[k+1].querySelector("img"):base;
      if(!(img.complete&&img.naturalWidth&&prox.complete&&prox.naturalWidth)){img.loading=prox.loading="eager";return depois(350)}
      ultimaVirada=agora;
      folha=virarFolha(cv,{img:img,dur:DUR,posY:0,aoFim:()=>{folha=null;depois(k>=n?CAPA:PAG)}});
      k++;mostra();
    };
    io.observe(cv);
  });
}
const NOMES=["Capa","Questões","Questões — página 2","Gabarito","Resoluções","Página interna","Página interna"];
let cur=null;
function pmLink(s){const it=ITENS.find(i=>i.slug===s);return "https://eduloja.com/"+(it.pag||it.slug)+"/"}
function abre(s){cur=ITENS.find(i=>i.slug===s);if(!cur)return;const c=cur.pag||cur.slug;
  $("#pmFr").src=c+"/?embed=1";$("#pmUrl").value=pmLink(s);$("#pmCp").textContent="Copiar link";
  $("#pm").classList.add("open");document.body.style.overflow="hidden";
  try{history.replaceState(null,"","#"+c)}catch(e){}}
function pmFecha(){$("#pm").classList.remove("open");$("#pmFr").src="about:blank";document.body.style.overflow="";
  try{history.replaceState(null,"",location.pathname+location.search)}catch(e){}}
function pmCopia(){const u=$("#pmUrl").value,b=$("#pmCp"),ok=()=>{b.innerHTML='Link copiado <svg class="ic16" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'};
  try{navigator.clipboard.writeText(u).then(ok,()=>{$("#pmUrl").select();document.execCommand("copy");ok()})}catch(e){$("#pmUrl").select();document.execCommand("copy");ok()}}
{const h=location.hash.slice(1),it=ITENS.find(i=>(i.pag||i.slug)===h);if(it)setTimeout(()=>abre(it.slug),50)}
function abreAntigo(s){cur=ITENS.find(i=>i.slug===s);
  $("#th").innerHTML=cur.imgs.map((u,k)=>`<img src="${u}" onclick="foto(${k})" alt="">`).join("");
  const soon=!cur.link&&!cur.wa;
  $("#side").innerHTML=`<small style="color:var(--mut);font-weight:700;text-transform:uppercase;letter-spacing:.06em">${cur.grupoNome}</small><h3>${cur.nome}</h3><p>${cur.sub}</p>
   <p style="font-size:14px;color:var(--mut)">${cur.paginas?cur.paginas+' páginas · ':''}PDF digital${cur.slug.startsWith('cisop')||cur.grupo==='pss'||cur.grupo==='prefeitura'?' · inclui versão JUMBO (letra grande) quando disponível':''}</p>
   <div class="row"><div class="price"><span>R$</span>${brl(cur.preco)}</div>${cur.wa?`<button class="btn buy" onclick="fecha();wabre('${cur.slug}')">Comprar no WhatsApp</button>`:soon?`<button class="btn wa" onclick="fecha();wabre('${cur.slug}')">Falar no WhatsApp</button>`:`<a class="btn buy" target="_blank" rel="noopener" href="${cur.link}">Comprar agora</a>`}</div>
   ${cur.wa?'':`<p style="margin-top:10px;font-size:14px"><a href="${cur.pag||cur.slug}/" style="color:var(--mut);font-weight:700;text-decoration:none">Abrir página do produto &rarr;</a></p>`}`;
  foto(0);$("#modal").classList.add("open");document.body.style.overflow="hidden";}
function foto(k){$("#big").src=cur.imgs[k];$("#lab").textContent=(cur.imgs.length>2?NOMES[k]:(k?"Índice":"Capa"))+" · "+(k+1)+"/"+cur.imgs.length;
  [...$("#th").children].forEach((e,i)=>e.classList.toggle("on",i===k));}
function fecha(){if($("#pm").classList.contains("open")){pmFecha();return}$("#modal").classList.remove("open");document.body.style.overflow=""}
document.addEventListener("keydown",e=>{if(e.key==="Escape")fecha();
  if($("#modal").classList.contains("open")&&cur){const on=[...$("#th").children].findIndex(x=>x.classList.contains("on"));
    if(e.key==="ArrowRight")foto(Math.min(on+1,cur.imgs.length-1));if(e.key==="ArrowLeft")foto(Math.max(on-1,0));}});
$("#q").addEventListener("input",e=>{busca=e.target.value;render()});
aplicaHash(location.hash.slice(1));chips();tipos();render();
const WNUM="5545999699444";
const WOPT=[
 ["Tenho uma dúvida sobre um material","Olá, Prof. Rodrigo! Tenho uma dúvida sobre o material{P}.\nMinha dúvida é: ",
  "<b>Talvez já esteja respondido:</b><br>• Todos os materiais são <b>PDF digital</b>, para ler no celular, tablet ou computador.<br>• Antes de comprar, toque em <b>“ver páginas”</b> no card para conferir capa, índice e páginas internas.<br>• A versão <b>JUMBO</b> tem o mesmo conteúdo com letra maior.<br>• Para levar <b>vários materiais</b>, use o <b>carrinho</b>: ele gera um código de pedido e envia a lista pronta para o WhatsApp.<br>• A entrega é por <b>e-mail</b>, com os links da pasta do Drive, após a confirmação do pagamento.<br>Se ainda restar dúvida, escreva-a na mensagem abaixo."],
 ["Quero ajuda para escolher o material certo para o meu cargo","Olá, Prof. Rodrigo! Quero ajuda para escolher o material certo.\nConcurso: \nCargo/disciplina: ",
  "<b>Para eu indicar o material certo, informe:</b><br>• o <b>concurso</b> (PSS SEED-PR 2027, CISOP Cascavel, Prefeitura de Cascavel ou outro);<br>• o <b>cargo ou disciplina</b>;<br>• Dica: no PSS, a apostila <b>Conhecimentos Básicos</b> serve para todos os cargos, e a específica do seu cargo complementa."],
 ["Já paguei e não recebi o PDF","Olá, Prof. Rodrigo! Já fiz o pagamento{P}, mas ainda não recebi o PDF.\nNome completo: \nE-mail usado na compra: \nForma de pagamento (Pix, cartão ou boleto): \nJá olhei o spam/promoções: ",
  "<b>Antes de enviar, confira (resolve na maioria dos casos):</b><br>1. Olhe a caixa de <b>spam</b>, <b>lixo eletrônico</b> e <b>promoções</b> do e-mail usado na compra.<br>2. Veja se você digitou <b>o e-mail certo</b> no checkout.<br>3. Pix e cartão costumam liberar em poucos minutos; <b>boleto</b> só libera após a compensação, que pode levar alguns dias úteis.<br>4. Entre na sua conta Eduzz (<b>Minhas compras</b>) e baixe o arquivo por lá.<br><b>Se não resolver</b>, envie a mensagem abaixo com os dados preenchidos e, se puder, anexe o <b>comprovante</b> depois."],
 ["Quero comprar vários materiais juntos","Olá, Prof. Rodrigo! Montei um pedido no carrinho da loja{P}.\nCódigo do pedido: \nQuero pagar tudo junto.",
  "<b>Como funciona:</b><br>• Toque em <b>Adicionar ao carrinho</b> nos materiais e abra o <b>Carrinho</b>.<br>• Em <b>Enviar pedido</b>, o site gera um <b>código</b> (ex.: PED-261106-A7K2) e manda a lista organizada para o WhatsApp.<br>• Eu confiro os valores, envio o link de pagamento e, após o pagamento, o material chega no seu <b>e-mail</b> com os links do Drive."],
 ["Quero a versão JUMBO (letra grande)","Olá, Prof. Rodrigo! Gostaria da versão JUMBO (letra grande){P}. Pode me orientar?",
  "<b>O que é:</b> a versão <b>JUMBO</b> tem o mesmo conteúdo da apostila, com letra maior, mais confortável para ler na tela ou imprimir.<br>Em alguns materiais ela já vem junto na compra. Se não vier no seu, é só pedir pela mensagem abaixo."],
 ["Pedir um material de outra disciplina ou concurso","Olá, Prof. Rodrigo! Gostaria de pedir um material de outra disciplina/concurso.\nConcurso: \nCargo/disciplina: \nBanca (se souber): \nEdital (link ou nome): ",
  "<b>Para eu avaliar o pedido, informe:</b><br>• concurso e <b>cargo/disciplina</b>;<br>• <b>banca</b> e data da prova, se souber;<br>• o <b>edital</b> (link ou nome), pois monto o material em cima do conteúdo programático."],
 ["Quero ser avisado de novos materiais","Olá, Prof. Rodrigo! Quero ser avisado(a) quando sair material novo.\nConcurso/cargo de interesse: ",
  "Informe o <b>concurso e o cargo</b> de interesse. Você será avisado(a) assim que o material for publicado. Os itens marcados <b>“Em breve”</b> na loja já estão em produção."],
 ["Mentoria (plano de aula, ação ou atendimento)","Olá, Prof. Rodrigo! Tenho interesse na mentoria para a Prova Prática do PSS.\nQual serviço: (plano de aula, plano de ação, plano de atendimento, vídeo ou cadastro na plataforma)\nMinha disciplina: ",
  "<b>Conte qual serviço você quer:</b> plano de aula, plano de ação, plano de atendimento, orientação para o vídeo ou ajuda com o cadastro na plataforma.<br>Informe também a sua <b>disciplina</b>."],
 ["Outro assunto","Olá, Prof. Rodrigo! ",
  "Escreva sua mensagem abaixo. Se for sobre uma compra, inclua o <b>nome</b> e o <b>e-mail usado</b> no pedido para agilizar."]];
function wprod(){const v=$("#wprod").value;return v?" "+v:""}
function wbuild(){const i=+(document.querySelector('input[name=wo]:checked')||{value:0}).value;$("#wmsg").value=WOPT[i][1].replace("{P}",wprod()?" ("+wprod().trim()+")":"");$("#wtip").innerHTML=WOPT[i][2];wlink()}
const LOJA="https://eduloja.com/";
function wlink(){const m=$("#wmsg").value.trim()+"\n\nEnviado pela loja: "+LOJA;$("#wgo").href="https://wa.me/"+WNUM+"?text="+encodeURIComponent(m)}
function winit(){
  $("#wopts").innerHTML=WOPT.map((o,i)=>`<label class="opt"><input type="radio" name="wo" value="${i}" ${i?'':'checked'} onchange="wbuild()"><span>${o[0]}</span></label>`).join("");
  $("#wprod").innerHTML='<option value="">— nenhum / não sei —</option>'+ITENS.map(i=>`<option value="${i.nome.startsWith('Apostila')?'':'Apostila '}${i.nome} · ${i.grupoNome}">${i.nome} · ${i.grupoNome}</option>`).join("");
  $("#wprod").onchange=wbuild;$("#wmsg").oninput=wlink;wbuild();}
function wtoggle(force){const p=$("#wp");const on=force===undefined?!p.classList.contains("open"):force;p.classList.toggle("open",on);}
function wabre(slug,op){const it=ITENS.find(i=>i.slug===slug);if(it)$("#wprod").value=(it.nome.startsWith("Apostila")?"":"Apostila ")+it.nome+" · "+it.grupoNome;const r=document.querySelector('input[name=wo][value="'+(op||0)+'"]');if(r)r.checked=true;wbuild();wtoggle(true);const w=document.querySelector(".wbody");if(w)w.scrollTop=0;}
/* ================= carrinho ================= */
const CKEY="loja.carrinho.v1";
/* URL do Web App do Apps Script (cole aqui depois de publicar); vazio = modo local */
const API_PEDIDOS="";
function cLoad(){try{return JSON.parse(localStorage.getItem(CKEY)||"[]")||[]}catch(e){return []}}
let CART=cLoad();CART=CART.filter((x,k)=>CART.findIndex(y=>y.slug===x.slug)===k).map(x=>x.e?{slug:x.slug,q:1,e:1}:{slug:x.slug,q:1});

(function(){const cv=()=>document.querySelectorAll(".cover.neon");let t=0;
function up(){t=0;const H=innerHeight;cv().forEach(c=>{const r=c.getBoundingClientRect();if(r.bottom<0||r.top>H)return;c.style.setProperty("--h",((scrollY*.35+r.top*.5+r.left*.2)%360).toFixed(0)+"deg")})}
addEventListener("scroll",()=>{if(!t)t=requestAnimationFrame(up)},{passive:true});addEventListener("resize",up);setInterval(up,1500);up()})();
function cSave(){try{localStorage.setItem(CKEY,JSON.stringify(CART))}catch(e){}}
function cFind(s){return ITENS.find(i=>i.slug===s)}
function cCount(){return CART.reduce((s,x)=>s+x.q,0)}
/* brinde único das atividades de férias: quebra-cabeças, memória e bingo por R$ 2 */
const EXTRA_V=2,EXTRA_NOME="Quebra-cabeças, memória e bingo";
const temExtra=s=>s==="pacote-pintar"||/^kit-av19[1-9]$/.test(s);
function cPreco(x){const i=cFind(x.slug);return i?i.preco+(x.e&&temExtra(x.slug)?EXTRA_V:0):0}
function extraCart(s,on){const x=CART.find(y=>y.slug===s);if(!x)return;if(on)x.e=1;else delete x.e;cSave();cPaint()}
/* só o que já está à venda conta para preço, desconto e pedido */
const cVale=()=>CART.filter(x=>{const i=cFind(x.slug);return i&&!i.breve});
const AVISO_BREVE="Este item ainda não está disponível. Será disponibilizado em breve.";
function avisoBreve(){toast(AVISO_BREVE,4500)}
function cSubtotal(){return cVale().reduce((s,x)=>s+cPreco(x)*x.q,0)}
/* Política de descontos (materiais diferentes no carrinho). Tabela progressiva até 35% (10 ou mais); o cupom soma +15% e o total nunca passa de 50%. */
const DESC_TAB=[0,0,2,4,10,25,27,29,31,33],DESC_MAX=35,TOTAL_MAX=50,CUPOM_COD="45999699444",CUPOM_PCT=15,CUPOM_KEY="loja.cupom.v1";
let CUPOM="";try{CUPOM=localStorage.getItem(CUPOM_KEY)||""}catch(e){}
const cupomOk=()=>CUPOM!==""&&CUPOM===CUPOM_COD;
function cBasePct(n){n=n===undefined?cVale().length:n;return n>=10?DESC_MAX:DESC_TAB[Math.max(0,n)]||0}
function cDescPct(){const s=cSubtotal();return s?Math.round(cDesconto()/s*10000)/100:0}
/* Apostilas (concurso/PSS): 2 = 15%, 3 = 30%, 4 ou mais = 45% (teto). Carrinho só de apostilas não usa cupom. Misto: materiais seguem a tabela geral; cada apostila leva o maior entre as duas, até 45%. */
const AP_TAB=[0,0,15,30,45],AP_MAX=45;
const cEhAp=s=>{const i=cFind(s);return !!i&&i.grupo!=="reforco"};
function cNAp(){return cVale().filter(x=>cEhAp(x.slug)).length}
function cSoAp(){const v=cVale();return v.length>0&&v.every(x=>cEhAp(x.slug))}
function cApPct(n){return AP_TAB[Math.min(n,AP_TAB.length-1)]}
function cCupAtivo(){return cupomOk()&&!cSoAp()}
function cGeralPct(){return cVale().length?Math.min(TOTAL_MAX,cBasePct()+(cCupAtivo()?CUPOM_PCT:0)):0}
function cItemPct(s){if(!cEhAp(s))return cGeralPct();const a=cApPct(cNAp());return cSoAp()?a:Math.min(AP_MAX,Math.max(a,cGeralPct()))}
function cPctTxt(){const ap=new Set(),ou=new Set();cVale().forEach(x=>{if(cFind(x.slug))(cEhAp(x.slug)?ap:ou).add(cItemPct(x.slug))});const todos=new Set([...ap,...ou]);if(todos.size<2)return brl([...todos][0]||0).replace(",00","")+"%";return "apostilas "+[...ap][0]+"%, outros materiais "+[...ou][0]+"%"}
function cDica(){const n=cVale().length;if(!n)return"";const na=cNAp();
if(cSoAp()){const p=cApPct(na);if(na<2)return"Adicione mais 1 apostila e ganhe "+cApPct(2)+"% de desconto.";if(p>=AP_MAX)return"Desconto máximo das apostilas ativo: "+AP_MAX+"%!";return"Desconto de "+p+"% nas apostilas. Com mais 1 apostila sobe para "+cApPct(na+1)+"%."}
if(na)return"Desconto ativo: "+cPctTxt()+".";
const b=cBasePct(n);if(n>=10)return cupomOk()?"Desconto máximo ativo: 35% + 15% do cupom = 50%!":"Desconto máximo de 35% ativo! Com o cupom você chega a 50%.";return"Desconto de "+b+"% ativo. Com mais 1 material ("+(n+1)+") sobe para "+cBasePct(n+1)+(n+1>=10?"%, o máximo sem cupom.":"%.")}
function cupAplicar(){const i=$("#cupIn");if(!i)return;const v=i.value.replace(/\D/g,"").replace(/^55(?=\d{11}$)/,"");if(v===CUPOM_COD){CUPOM=v;try{localStorage.setItem(CUPOM_KEY,v)}catch(e){}toast("Cupom aplicado: +"+CUPOM_PCT+"% de desconto")}else{toast(v?"Cupom inválido":"Digite o cupom")}cPaint()}
function cupRemover(){CUPOM="";try{localStorage.removeItem(CUPOM_KEY)}catch(e){}cPaint()}
function cDesconto(){return Math.round(cVale().reduce((s,x)=>{const i=cFind(x.slug);return s+(i?cPreco(x)*x.q*cItemPct(x.slug):0)},0))/100}
function cTotal(){return Math.round((cSubtotal()-cDesconto())*100)/100}
function toast(t,ms){const el=$("#toast");if(!el)return;el.textContent=t;el.classList.add("on");clearTimeout(el._t);el._t=setTimeout(()=>el.classList.remove("on"),ms||1900)}
function addCart(s){const i=cFind(s);if(!i||(i.breve&&!i.pre))return;const e=CART.find(x=>x.slug===s);if(e){i.breve?avisoBreve():toast("Este material já está no carrinho. Cada um só pode ser comprado uma vez.");ctoggle(true);return}CART.push({slug:s,q:1});cSave();cPaint();voaCart(s);if(i.breve){ctoggle(true);avisoBreve();return}toast(i.nome+" no carrinho")}
function voaCart(s){try{
  const fb=$("#cartfab");if(!fb)return;const reduz=matchMedia("(prefers-reduced-motion:reduce)").matches;
  const ev=window.event,alvo=ev&&ev.target&&ev.target.closest?ev.target:null,it=cFind(s);
  const card=alvo&&alvo.closest(".card"),im0=card&&card.querySelector(".cover img");
  const url=(im0&&(im0.currentSrc||im0.src))||(it&&it.imgs&&it.imgs[0])||"";
  const bt=alvo&&(alvo.closest("button,a")||alvo);
  if(bt&&bt.classList){bt.classList.add("addok");setTimeout(()=>bt.classList.remove("addok"),900)}
  const fr=fb.getBoundingClientRect(),tx=fr.left+fr.width/2,ty=fr.top+fr.height/2;
  const sr=(im0||bt||document.body).getBoundingClientRect();
  const w=Math.min(110,Math.max(70,sr.width*.5)),sx=sr.left+sr.width/2,sy=sr.top+Math.min(sr.height,200)/2;
  const bump=()=>{fb.animate([{transform:"scale(1)"},{transform:"scale(1.22) rotate(-6deg)"},{transform:"scale(.95) rotate(3deg)"},{transform:"scale(1)"}],{duration:520,easing:"ease-out"});
    const n=$("#cartn");if(n)n.animate([{transform:"scale(1)"},{transform:"scale(1.7)"},{transform:"scale(1)"}],{duration:480});
    const r=document.createElement("span");r.className="cartring";r.style.left=tx+"px";r.style.top=ty+"px";document.body.appendChild(r);setTimeout(()=>r.remove(),700)};
  if(reduz||!url){bump();return}
  const f=document.createElement("img");f.src=url;f.className="flyimg";f.style.width=w+"px";f.style.left=(sx-w/2)+"px";f.style.top=(sy-w*0.7)+"px";document.body.appendChild(f);
  const dx=tx-sx,dy=ty-sy,alto=Math.min(160,Math.abs(dy)*.5+70);
  const a=f.animate([{transform:"translate(0,0) scale(1) rotate(0)",opacity:1},
    {transform:`translate(${dx*.35}px,${dy*.35-alto}px) scale(.8) rotate(-9deg)`,opacity:1,offset:.4},
    {transform:`translate(${dx}px,${dy}px) scale(.14) rotate(16deg)`,opacity:.7}],{duration:820,easing:"cubic-bezier(.45,.05,.55,.95)"});
  a.onfinish=()=>{f.remove();bump()};a.oncancel=()=>f.remove();
 }catch(e){}}
function rmCart(s){CART=CART.filter(x=>x.slug!==s);cSave();cPaint()}
function qtyCart(s,d){rmCart(s)}
function ctoggle(f,pos){const p=$("#cp");if(!p)return;pos=pos||"bottom";const aberto=p.classList.contains("open"),mesma=p.classList.contains("top")===(pos==="top");const on=f===undefined?!(aberto&&mesma):f;if(on)p.classList.toggle("top",pos==="top");p.classList.toggle("open",on)}
function cTabela(){if(cSoAp()){const na=cNAp(),ln=[1,2,3,4].map(k=>`<tr${Math.min(na,4)===k?' style="font-weight:800;color:#14683d"':''}><td>${k}${k===4?" ou mais":k===1?" apostila":" apostilas"}</td><td style="text-align:right">${cApPct(k)}%</td></tr>`).join("");return `<details style="margin:0 0 8px;font-size:13px"><summary style="cursor:pointer;font-weight:700;color:var(--navy)">Ver tabela de descontos</summary><table style="width:100%;margin-top:4px;border-collapse:collapse">${ln}</table><div style="color:var(--mut);margin-top:4px">Máximo de ${AP_MAX}% nas apostilas.</div></details>`}const l=[];for(let n=1;n<=10;n++)l.push(`<tr${cVale().length>=10?(n===10?' style="font-weight:800;color:#14683d"':''):(n===cVale().length?' style="font-weight:800;color:#14683d"':'')}><td>${n}${n===10?" ou mais":n===1?" material":" materiais"}</td><td style="text-align:right">${cBasePct(n)}%</td></tr>`);return `<details style="margin:0 0 8px;font-size:13px"><summary style="cursor:pointer;font-weight:700;color:var(--navy)">Ver tabela de descontos</summary><table style="width:100%;margin-top:4px;border-collapse:collapse">${l.join("")}</table><div style="color:var(--mut);margin-top:4px">Máximo de 35% pela quantidade. O cupom soma +15%, chegando a 50%.${cNAp()?" Apostilas: 2 = 15%, 3 = 30%, 4 ou mais = 45%; vale o maior desconto, até 45%.":""}</div></details>`}
function cPaint(){
  const n=cCount();document.querySelectorAll(".cn").forEach(e=>e.textContent=n);const fb=$("#cartfab");if(fb){$("#cartn").textContent=n;fb.classList.toggle("on",n>0)}
  const pct=cDescPct(),sub=cSubtotal(),desc=cDesconto();
  const cx=document.querySelector(".cup");if(cx)cx.style.display=cSoAp()?"none":"";
  $("#ctot").innerHTML="R$ "+brl(cTotal())+(pct>0?` <small style="color:#86efac;font-weight:800">−${brl(pct).replace(",00","")}%</small>`:"");
  const ci=$("#cupIn");if(ci&&!ci._on){ci._on=1;ci.addEventListener("keydown",e=>{if(e.key==="Enter")cupAplicar()})}
  const cb=document.querySelector(".cupbal");if(cb)cb.style.display=cupomOk()?"none":"";
  const cs=$("#cupSt");if(cs)cs.innerHTML=cupomOk()?`<svg class="ic16" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg> Cupom aplicado (+${CUPOM_PCT}%) <button type="button" class="cupx" onclick="cupRemover()">remover</button>`:"";
  const linhaDesc=(pct>0?`<div style="font-size:13px;color:var(--mut);margin:0 0 4px">Subtotal R$ ${brl(sub)} · desconto de ${cPctTxt()} (−R$ ${brl(desc)})</div>`:"")+(CART.length>cVale().length?`<div class="cbreve" role="status">${AVISO_BREVE} Ele não entra no total nem no pedido.</div>`:"")+(cVale().length?`<div style="font-size:13px;font-weight:700;color:#14683d;background:#eaf7f0;border-radius:8px;padding:6px 9px;margin:0 0 8px">${cDica()}</div>`:"")+cTabela();
  $("#cbody").innerHTML=linhaDesc+(CART.length?CART.map(x=>{const i=cFind(x.slug);if(!i)return"";
    return `<div class="citem"><img src="${i.imgs[0]||''}" alt=""><div class="cn">${i.nome}<small>${i.breve?'<b class="cbtag">Em breve · ainda não disponível</b>':i.grupoNome+" · R$ "+brl(cPreco(x))}</small>${temExtra(x.slug)?`<label style="display:flex;gap:6px;align-items:center;margin-top:5px;font-size:12px;font-weight:700;color:#14683d;cursor:pointer"><input type="checkbox" style="width:18px;height:18px;flex:none;accent-color:#00a650" ${x.e?"checked":""} onchange="extraCart('${i.slug}',this.checked)">+ ${EXTRA_NOME} por R$ 2,00</label>`:""}</div><div class="cq"><button onclick="rmCart('${i.slug}')" aria-label="Remover" style="width:auto;padding:0 10px;color:#b91c1c">Remover</button></div></div>`}).join("")
    :`<p style="color:var(--mut);font-size:14px">Carrinho vazio. Toque em <b>Adicionar ao carrinho</b> no material que quiser.</p>`);
}
const EM_KEY="loja.email.v1",EM_DOMS=["gmail.com","googlemail.com","escola.pv.gov.br"],EM_GOOGLE=/@(gmail\.com|googlemail\.com|escola\.pv\.gov\.br)$/i,EM_FMT=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
function emVal(){const i=$("#emIn");return i?i.value.trim():""}
function emCheck(){const v=emVal(),w=$("#emWarn"),o=$("#emOk");if(!w||!o)return;const d=(v.split("@")[1]||"").toLowerCase(),g=EM_GOOGLE.test(v),pre=!!d&&EM_DOMS.some(x=>x.startsWith(d));w.classList.toggle("on",v.includes("@")&&!!d&&!g&&!pre);o.classList.toggle("on",g);try{localStorage.setItem(EM_KEY,v)}catch(e){}}
(function(){try{const i=$("#emIn"),v=localStorage.getItem(EM_KEY);if(i&&v){i.value=v;emCheck()}}catch(e){}})();
function cPedido(){
  const itens=cVale().map(x=>{const i=cFind(x.slug);return i?{slug:i.slug,av:i.av,nome:i.nome,grupo:i.grupoNome,preco:cPreco(x),e:x.e&&temExtra(x.slug)?1:0,q:x.q}:null}).filter(Boolean);
  return {email:emVal(),criado:new Date().toISOString(),itens:itens,subtotal:cSubtotal(),pct:cDescPct(),desconto:cDesconto(),total:cTotal(),pctTxt:cPctTxt(),cupom:cCupAtivo()?CUPOM:""};
}
function cTexto(p){
  const cods=[];p.itens.forEach(i=>{for(let k=0;k<i.q;k++)cods.push(i.av+(i.e?".e":""))});
  const base=location.origin+location.pathname.replace(/index\.html$/,"");
  const L=p.itens.map(i=>i.av+(i.q>1?" ("+i.q+"x)":"")+" "+i.nome+(i.e?" + "+EXTRA_NOME.toLowerCase():"")+" — R$ "+brl(i.preco*i.q));
  const desc=p.pct>0?("\nSubtotal: R$ "+brl(p.subtotal)+"\nDesconto ("+p.pctTxt+(p.cupom?", com cupom":"")+"): −R$ "+brl(p.desconto)):"";
  return "O meu email é: "+(p.email||"")+(p.email&&!EM_GOOGLE.test(p.email)?" (não é Gmail — confirmar se é conta Google)":"")+"\n"+"\n"+"Tenho interesse em adquirir os itens a seguir:"+"\n"+"\n"+L.join("\n")+"\n"+desc+"\n"+"\n"+"Total: R$ "+brl(p.total)+"\n"+"\n"+"Abrir o carrinho na loja: "+base+"?c="+cods.join(",")+"\n"+"\n"+"Pix: +55 45 99969-9444 (Rodrigo Gonçalves Pereira)"+"\n"+"Depois de pagar o Pix, envie o comprovante aqui.\n"+"A entrega será feita assim que o Prof. Rodrigo estiver online.";
}
async function cfinal(){
  if(!CART.length){toast("Carrinho vazio");return}
  if(!cVale().length){avisoBreve();return}
  if(!EM_FMT.test(emVal())){toast("Informe seu e-mail para a entrega");const i=$("#emIn");if(i)i.focus();return}
  const p=cPedido();
  window.open("https://wa.me/"+WNUM+"?text="+encodeURIComponent(cTexto(p)),"_blank");
  toast("Pedido enviado");
}
function cDoLink(){
  try{
    const c=QC;if(!c)return;
    const novo=[];c.split(/[,\s]+/).filter(Boolean).forEach(t=>{const ex=/\.e$/i.test(t);t=t.replace(/\.e$/i,"");const i=ITENS.find(x=>x.av.toLowerCase()===t.toLowerCase()||x.slug===t);if(!i)return;const e=novo.find(x=>x.slug===i.slug);if(!e)novo.push(ex?{slug:i.slug,q:1,e:1}:{slug:i.slug,q:1})});
    if(novo.length){CART=novo;cSave();cPaint();ctoggle(true)}
  }catch(e){}
}
cPaint();
cDoLink();
addEventListener("storage",e=>{if(e.key!==CKEY)return;CART=cLoad().filter((x,k,a)=>a.findIndex(y=>y.slug===x.slug)===k).map(x=>x.e?{slug:x.slug,q:1,e:1}:{slug:x.slug,q:1});cPaint()});
function tornaArrastavel(el){
  if(!el)return;
  const h=el.querySelector("header");if(!h)return;
  h.style.cursor="move";h.style.touchAction="none";
  let d=false,sx=0,sy=0,ox=0,oy=0;
  h.addEventListener("pointerdown",e=>{
    if(e.target.closest("button"))return;
    const r=el.getBoundingClientRect();
    el.style.left=r.left+"px";el.style.top=r.top+"px";el.style.right="auto";el.style.bottom="auto";
    d=true;sx=e.clientX;sy=e.clientY;ox=r.left;oy=r.top;
    try{h.setPointerCapture(e.pointerId)}catch(x){}
    e.preventDefault();
  });
  h.addEventListener("pointermove",e=>{
    if(!d)return;
    const x=Math.min(Math.max(4,ox+e.clientX-sx),innerWidth-el.offsetWidth-4);
    const y=Math.min(Math.max(4,oy+e.clientY-sy),innerHeight-el.offsetHeight-4);
    el.style.left=x+"px";el.style.top=y+"px";
  });
  const fim=()=>{d=false};
  h.addEventListener("pointerup",fim);h.addEventListener("pointercancel",fim);
}
tornaArrastavel(document.getElementById("wp"));
tornaArrastavel(document.getElementById("cp"));
winit();
(function(){var mb=document.getElementById("minibar"),h=document.querySelector("header.hero");if(!mb||!h)return;var on=false;function t(){var lim=h.offsetHeight-40,y=window.scrollY||document.documentElement.scrollTop;var n=on?y>lim-60:y>lim;if(n!==on){on=n;mb.classList.toggle("on",on);mb.setAttribute("aria-hidden",on?"false":"true")}}addEventListener("scroll",t,{passive:true});addEventListener("resize",t);t()})();
</script>
<script>
(function(){
  var ids=["chips","tipos","series"],VEL=22,PAUSA=4000,st=[];
  function vis(n){return n.offsetParent!==null}
  function fixar(o){
    var el=o.el,k,pad=parseFloat(getComputedStyle(el).paddingLeft)||0;o.pin=-1;
    for(k=0;k<el.children.length;k++){if(el.children[k].tagName==="BUTTON"){o.pin=k;break}}
    var sl=el.scrollLeft;el.scrollLeft=0;
    for(k=0;k<=o.pin;k++){var n=el.children[k];if(!vis(n))continue;n.style.position="sticky";n.style.left=Math.round(n.getBoundingClientRect().left-el.getBoundingClientRect().left-el.clientLeft)+"px";n.style.zIndex="3";if(n.tagName!=="BUTTON")n.style.background="#fff";n.style.boxShadow="0 0 0 6px #fff,10px 0 0 6px #fff"}
    el.scrollLeft=sl;
  }
  ids.forEach(function(id){
    var el=document.getElementById(id);if(!el)return;
    var o={el:el,pos:0,ate:0,down:false,dir:1,pin:0};st.push(o);
    function toca(){o.ate=Date.now()+PAUSA}
    ["pointerdown","touchstart","mousedown"].forEach(function(ev){el.addEventListener(ev,function(){o.down=true;toca()},{passive:true})});
    ["pointerup","pointercancel","touchend","touchcancel","mouseup","mouseleave"].forEach(function(ev){el.addEventListener(ev,function(){o.down=false;toca()},{passive:true})});
    ["wheel","keydown","focusin"].forEach(function(ev){el.addEventListener(ev,toca,{passive:true})});
    el.addEventListener("wheel",function(ev){
      if(el.scrollWidth<=el.clientWidth+4)return;ev.preventDefault();toca();
      var d=Math.abs(ev.deltaX)>Math.abs(ev.deltaY)?ev.deltaX:ev.deltaY;
      if(ev.deltaMode===1)d*=32;
      el.scrollLeft+=d;
    },{passive:false});
    new MutationObserver(function(){setTimeout(function(){fixar(o)},0)}).observe(el,{childList:true});
    window.addEventListener("resize",function(){fixar(o)});
    setTimeout(function(){fixar(o)},300);setTimeout(function(){fixar(o)},1500);
  });
  var gz=document.querySelector(".led"),gw=document.querySelector(".ledw"),G={pos:0,ate:0,down:false,x:0,g:0};
  if(gz&&gw){
    gz.style.animation="none";gw.style.touchAction="pan-y";gw.style.cursor="grab";
    var medir=function(){var c=gz.children[0];G.g=c?c.getBoundingClientRect().width:0};
    medir();window.addEventListener("resize",medir);
    var pausa=function(){G.ate=Date.now()+PAUSA};
    gw.addEventListener("pointerdown",function(ev){G.down=true;G.x=ev.clientX;pausa();try{gw.setPointerCapture(ev.pointerId)}catch(e){}});
    gw.addEventListener("pointermove",function(ev){if(!G.down)return;G.pos-=ev.clientX-G.x;G.x=ev.clientX;pausa()});
    ["pointerup","pointercancel"].forEach(function(e){gw.addEventListener(e,function(){G.down=false;pausa()})});
    gw.addEventListener("wheel",function(ev){ev.preventDefault();pausa();var d=Math.abs(ev.deltaX)>Math.abs(ev.deltaY)?ev.deltaX:ev.deltaY;if(ev.deltaMode===1)d*=32;G.pos+=d},{passive:false});
  }
  var ult=performance.now();
  function tick(t){
    var dt=Math.min(.1,(t-ult)/1000);ult=t;var agora=Date.now();
    if(gz&&G.g){
      if(!G.down&&agora>=G.ate)G.pos+=(G.g/7)*dt;
      G.pos=((G.pos%G.g)+G.g)%G.g;
      gz.style.transform="translateX("+(-G.pos)+"px)";
    }
    st.forEach(function(o){
      var el=o.el,max=el.scrollWidth-el.clientWidth;if(max<=4)return;
      if(el.style.scrollSnapType!=="none")el.style.scrollSnapType="none";
      if(o.down||agora<o.ate){o.pos=el.scrollLeft;return}
      if(agora<(o.espera||0))return;
      o.pos+=o.dir*VEL*dt;
      if(o.pos>=max){o.pos=max;o.dir=-1;o.espera=agora+900}
      else if(o.pos<=0){o.pos=0;o.dir=1;o.espera=agora+900}
      el.scrollLeft=o.pos;
    });
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();
</script>
<script src="conta.js?v=3"></script>
</body>
</html>'''
def _indice_atividades():
    cn = sorted([x for x in items if x["tipo"] in ("cn","caca")], key=lambda x: int(x["av"][2:]) if x["av"].startswith("Av") else 0)
    r = ['    <b>Férias</b>', '    <a data-cat="ferias" href="#cat-ferias">Atividades de férias</a>', '    <hr>', '    <b>Por disciplina</b>']
    for k, n in [("todos", "Todas as atividades"), ("matematica", "Matemática"), ("financeira", "Educação Financeira"), ("historia", "História"), ("portugues", "Língua Portuguesa"), ("ingles", "Inglês"), ("ciencias", "Ciências")]:
        r.append('    <a data-cat="%s" href="%s">%s</a>' % (k, "#cat-" + k if k != "todos" else "#", n))
    r.append('    <hr>\n    <b>Por série</b>')
    for k, n in [("3", "3º ano"), ("5", "5º ano"), ("6", "6º ano"), ("7", "7º ano"), ("8", "8º ano"), ("9", "9º ano"), ("em", "Ensino Médio")]:
        r.append('    <a data-serie="%s" href="#serie-%s">%s</a>' % (k, k, n))
    r.append('    <hr>\n    <b>Coleções</b>')
    for k, n in [("caca", "Caça-palavras"), ("se-liga", "Se Liga de Matemática"), ("se-liga-ef", "Se Liga de Educação Financeira"), ("se-liga-ing", "Se Liga de Inglês"), ("resumos", "Resumos por conteúdo · R$ 3"), ("sei", "Semanas de Estudos"), ("saeb", "Simulados SAEB"), ("volumes", "Volumes"), ("album", "Álbuns")]:
        r.append('    <a data-tipo="%s" href="#col-%s">%s</a>' % (k, k, n))
    r.append('    <hr>')
    r += ['    <b>Dia da Consciência Negra</b>', '    <a data-cat="consciencia" href="#cat-consciencia">Ver todas as atividades</a>']
    for x in cn:
        nm = x["nome"].replace("Consciência Negra · ", "").replace("Consciência Negra — ", "")
        r.append('    <a class="sub" href="%s/">%s</a>' % (x["av"], nm))
    r.append('    <hr>\n    <a class="sec-link" style="font-size:12.5px;color:var(--mut);opacity:1" href="concursos.html">Apostilas para concursos →</a>')
    return "\n".join(r)


def _indice_concursos():
    r = ['    <b>Certames</b>', '    <a data-grupo="todos" onclick="setGrupo(\'todos\')">Todos os certames</a>']
    for k, n in [("pss", "PSS SEED-PR"), ("cisop", "CISOP Cascavel"), ("cascavel2027", "Prefeitura de Cascavel 2027"), ("prefeitura", "Prefeitura de Cascavel 2026"), ("outros", "Outros concursos"), ("breve440", "Cascavel 2027 · Em breve")]:
        r.append('    <a data-grupo="%s" onclick="setGrupo(\'%s\')">%s</a>' % (k, k, n))
    r.append('    <hr>\n    <a class="sec-link" style="font-size:12.5px;color:var(--mut);opacity:1" href="index.html">← Atividades para imprimir</a>')
    return "\n".join(r)


MODOS = {
    "atividades": dict(
        arq="index.html", canon="https://eduloja.com/", og="https://eduloja.com/og.jpg?v=10",
        title="Loja de Educação e Matemática — Atividades Educativas para Imprimir",
        desc="Atividades educativas prontas para imprimir, com gabarito, do 3º ano do Fundamental ao Ensino Médio: Matemática, Educação Financeira, História, Língua Portuguesa e mais. Veja as páginas antes de comprar.",
        h1='<h1>Loja de <em>Educação e Matemática</em><br>Atividades Educativas para Imprimir</h1>',
        hp='<span class="ledw"><span class="led"><span class="ledg"><span class="gb">Atividades prontas para imprimir, com gabarito.</span> <span class="gy">Confira as amostras antes de comprar.</span></span><span class="ledg" aria-hidden="true"><span class="gb">Atividades prontas para imprimir, com gabarito.</span> <span class="gy">Confira as amostras antes de comprar.</span></span></span></span>',
        nav='<a class="sec-link" href="concursos.html">Estuda para concurso? Veja as apostilas →</a>',
        busca="Buscar atividade…", indice=_indice_atividades(),
        foot='<p class="foot-sec">Estuda para concurso? <a href="concursos.html">Apostilas para concursos (PSS SEED-PR, CISOP e outros) →</a></p>'),
    "concursos": dict(
        arq="concursos.html", canon="https://eduloja.com/concursos", og="https://lh3.googleusercontent.com/drive-storage/AJQWtBNfLR8wc5_wmhuqApvrT5qwwP8WdwGeeI2S8ZXGdCrZz6qsvwCQsK1jCO-2UaC_-ZJG9s6bmCQRI2ioy873WSrqmx52aHy_FdBsF4D6G3aXMXQ1=w1200",
        title="Apostilas para Concursos — Loja de Educação e Matemática",
        desc="Apostilas atualizadas com os editais para concursos e processos seletivos: PSS SEED-PR 2027, CISOP Cascavel, Prefeitura de Cascavel e outros. Veja as páginas antes de comprar.",
        h1='<h1><em>Apostilas para Concursos</em><br>PSS SEED-PR, CISOP e Prefeituras</h1>',
        hp="Apostilas atualizadas com os editais, para professores e candidatos: PSS SEED-PR 2027, CISOP Cascavel, Prefeitura de Cascavel e outros certames. Confira as páginas reais antes de comprar.<br><b>Prefeitura de Cascavel 2027 (edital 440/2026, banca FAFIPA):</b> inscrições 01–31/01/2027 · prova 28/02/2027.<br><b>Professor de Educação Infantil 40h:</b> R$ 4.255,90 a R$ 7.477,16 · <b>Professor 20h:</b> R$ 2.808,84 a R$ 3.738,59.<br>Cada apostila tem 146 páginas, uma por disciplina (Português, Matemática, História, Geografia e Ciências), redação com modelos e folhas, e <b>60 questões</b> (30 comentadas + 30 com gabarito). PDF para celular ou imprimir, com versões em alto contraste e preto e branco.<br><a href='https://chk.eduzz.com/hxhc3oll' target='_blank' rel='noopener' style='display:inline-block;margin:10px 8px 0 0;background:#f5b301;color:#111;font-weight:800;padding:14px 20px;border-radius:99px;text-decoration:none;font-size:17px'>Professor Anos Iniciais — R$ 20 · Comprar</a><a href='https://chk.eduzz.com/ui6lyxnx' target='_blank' rel='noopener' style='display:inline-block;margin:10px 0 0;background:#f5b301;color:#111;font-weight:800;padding:14px 20px;border-radius:99px;text-decoration:none;font-size:17px'>Educação Infantil — R$ 20 · Comprar</a><br><small>Entrega imediata no seu e-mail pela Eduzz · veja as páginas reais de cada apostila abaixo antes de comprar · material de estudo, sem promessa de aprovação.</small>",
        nav='<a class="sec-link" href="index.html">← Atividades educativas para imprimir</a>',
        busca="Buscar apostila…", indice=_indice_concursos(),
        foot='<p class="foot-sec"><a href="index.html">← Voltar às atividades educativas para imprimir</a></p>'),
}
DADOS = json.dumps(items, ensure_ascii=False)
for modo, m in MODOS.items():
    out = (HTML.replace("__TITLE__", m["title"]).replace("__CANON__", m["canon"]).replace("__DESC__", m["desc"])
           .replace("__H1__", m["h1"]).replace("__HP__", m["hp"]).replace("__NAVLINK__", m["nav"])
           .replace("__BUSCA__", m["busca"]).replace("__INDICE__", m["indice"]).replace("__FOOTLINK__", m["foot"])
           .replace("__OG__", m["og"]).replace("__MODO__", modo).replace("__DATA__", DADOS).replace("__WA__", WA))
    open(os.path.join(HERE, m["arq"]), "w", encoding="utf-8").write(out)
print("ok", len(items), "itens · index.html + concursos.html")
