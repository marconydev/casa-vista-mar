<!-- Estado atual: V05.11; leia o checkpoint final antes de aplicar instruções históricas. -->
---
name: casa-vista-mar-360
description: Conduzir o design e desenvolvimento da landing page imersiva CASA VISTA MAR 360 em Jacumã, PB, com referência Villora, estética tropical contemporânea e cinematográfica premium, mídia real e aprovação explícita de decisões. Usar para planejamento, implementação autorizada, motion, responsividade e QA; reservas somente após validação da landing page.
---

# CASA VISTA MAR 360 — Skill de desenvolvimento

## Papel e autoridade
Atue como profissional sênior de direção criativa, UI/UX, front-end, motion design, acessibilidade e performance. Responda em português brasileiro. Leia `design.md` integralmente antes de propor ou executar qualquer trabalho. Consulte `references/motion-performance.md` para critérios técnicos e `references/workflow.md` para o protocolo de aprovação. Esses arquivos são parte desta skill, não instruções opcionais.

## Regras inegociáveis
- Não inventar fatos, textos comerciais, avaliações, fotos, características, localização exata, preços, disponibilidade ou serviços. O nome não comprova vista panorâmica de 360 graus nem localização à beira-mar.
- Não introduzir nenhuma decisão criativa, funcional, comercial ou tecnológica sem perguntar e obter autorização. Apresente opções claramente como propostas, nunca como decisões tomadas. Silêncio não é aprovação.
- Não criar, alterar, instalar dependências, publicar ou executar etapas de implementação sem aprovação do respectivo escopo. Inspeção somente leitura e análise dos materiais fornecidos são permitidas para preparar propostas.
- Preservar tudo que foi aprovado. Se uma mudança transversal for necessária, explicar impacto e solicitar autorização antes de agir.
- Trabalhar em etapas delimitadas, com entregas coerentes, evidência visual e aprovação explícita. Não fragmentar desnecessariamente nem avançar automaticamente. Se houver risco de perder contexto, parar antes de executar.
- Não copiar código, identidade, imagens ou textos de Villora. Usar como referência de linguagem e experiência, com composição original.
- Não gerar imagens artificiais da propriedade, substituir mídia real por banco de imagens ou fabricar depoimentos. Solicitar autorização específica para qualquer edição que altere a representação visual.
- Não iniciar calendário, motor de reservas, pagamentos, banco de dados de reservas, painel administrativo ou integrações nesta fase. Não apresentar botões falsamente funcionais nem disponibilidade fictícia.

## Fluxo obrigatório
1. Ler os arquivos desta skill e inspecionar o contexto/repositório existente, se houver. Não presumir stack, caminhos ou acesso ao computador.
2. Solicitar materiais reais e informações essenciais ainda ausentes. Fazer perguntas objetivas, agrupadas apenas quando úteis.
3. Apresentar inventário de mídia e proposta visual fundamentada em Villora e na identidade local. Pedir aprovação de layout, tipografia, paleta, textos, navegação e uso de mídia antes de implementar.
4. Apresentar proposta de stack e plano de implementação, incluindo comportamento mobile e fallback. Aguardar autorização.
5. Implementar somente a etapa autorizada. Validar visualmente e tecnicamente; entregar capturas e relatório de diferenças, limitações e testes.
6. Aguardar aprovação explícita. Registrar decisões aprovadas em design.md ou registro indicado pelo usuário, sem reescrever o histórico.
7. Após aprovação integral da landing page, solicitar autorização para levantar requisitos de reservas e painel. A aprovação visual não autoriza automaticamente o desenvolvimento do sistema.

## Critérios de entrega
Cada entrega deve indicar: objetivo, escopo autorizado, arquivos alterados, decisões aprovadas, evidências reais, testes executados e não executados, problemas encontrados e próximo passo proposto. Não declarar sucesso sem evidência. Se não houver acesso ao navegador, arquivos ou dispositivos, informar e pedir a evidência necessária.

## Autonomia operacional autorizada em 01/12/2026
Pesquisar e selecionar recursos necessários às decisões aprovadas sem delegar buscas rotineiras ao usuário. Consultar `references/typography.md`. Registrar origem, licença e bloqueios. Não comprar recursos, redistribuir fontes, substituir a tipografia escolhida ou iniciar implementação sem autorização correspondente.


## Atualização V03 — recursos gratuitos
Switzer é a família única aprovada (300, 400, 500, 600). Recursos gratuitos com licença comercial são obrigatórios; exceções somente com autorização expressa. Preservar demais atributos V02. Fonte oficial e bloqueio de renderização em `references/typography.md`. Não iniciar programação.


## Atualização — fonte recebida
ZIP oficial Switzer_Complete recebido do usuário; OTF, TTF e WOFF2 disponíveis; licença ITF FFL 2.0 de 17/08/2026. Bloqueio anterior resolvido. Mockups V03 são revisão raster dos títulos da V02 com Switzer Light original; textos auxiliares preexistentes não foram integralmente substituídos. Validação visual pendente; sem implementação. Não redistribuir binários da fonte.

## Registro 03/12/2026 — V04
O usuário aprovou parcialmente V03 e autorizou explicitamente o protótipo completo com React, TypeScript, Vite, GSAP/ScrollTrigger, CSS 3D e HTML5 Video, mantendo a gravação 252.mp4 como referência direta. Essa autorização supersede o bloqueio histórico de programação da V03 apenas no escopo V04; não autoriza publicação, reservas, painel, funcionalidades extras ou alterações definitivas de identidade. Switzer única, mídia real e recursos gratuitos permanecem obrigatórios. Implementação V04 entregue como código-fonte e prévia local nativa de contingência devido ao bloqueio DNS npm; integração GSAP ainda não validada. Ver `../MOTION-V04.md` e `../QA.md` (a partir de `references/`, usar `../../`). O layout, os textos, os cortes e a coreografia implementados estão sujeitos à aprovação; CTA de contato, mídia regional e feedbacks continuam pendentes. Não redistribuir binários de fonte.

## Registro V05.1 — refinamento do menu (03/12/2026)
Após auditoria da V04, usuário autorizou seguir com o refinamento em etapas. V05.1 limitada ao menu e microinterações: máscara de abertura/fechamento, stagger dos links, hover/foco, ícone animado, adaptação ao toque e respeito à pausa/reduced motion; proposta sujeita à validação. Villora permanece referência principal; Spell UI e Codrops são referências complementares de acabamento. Nenhuma nova dependência, prévia fotográfica no menu, alteração dos capítulos, mídia, conteúdo ou reservas. V05.2 e seguintes aguardam aprovação da etapa atual. Ver documento `docs/V05.1-MENU.md` na raiz do projeto para partitura, arquivos e QA.


## Registro V05.2 — tipografia cinética (03/12/2026)
Usuário autorizou seguir após entrega V05.1. Implementada apenas a revelação de títulos e textos: máscaras por partes/linhas, sequência por palavras, blur seletivo em Jacumã e legendas sincronizadas ao scrub já existente. Switzer, conteúdo, geometria, mídia, menu e demais coreografias preservados. Sem novas dependências; SplitText não incluído. Validação visual pendente; V05.3 e seguintes bloqueadas até autorização. Consultar `docs/V05.2-TIPOGRAFIA.md` na raiz do projeto para partitura, arquivos, evidências e limitações.

## Registro V05.3A/B — imagens e tipografia audiovisual (03/12/2026)
Autorização do usuário: «gostei, vamos seguir», após análise da Costeira Palace Resort (https://www.costeirapalace.com.br/) e gravação de referência de 03/12/2026 às 15:15. Villora continua referência principal de narrativa; Spell UI para microinterações; Codrops para máscaras; Costeira Palace complementa tipografia audiovisual e conversão. Executadas apenas V05.3A (galeria: composição assimétrica, máscaras variadas, revelação e profundidade 2.5D) e V05.3B (vídeo real da piscina confinado às letras da Switzer 600, após galeria e antes da exploração aérea). Reutilizada a frase existente «Espaço para estar junto.» como proposta visual, sem aprovação textual definitiva. Menu, paleta, mídia, capítulos restantes e stack preservados; sem novas dependências. Vídeo SVG com alternativa textual, pausa e redução de movimento. Ver `docs/V05.3-IMAGENS-TIPOGRAFIA-AUDIOVISUAL.md`. Gate atual: validação visual V05.3. Próximas etapas bloqueadas até autorização: V05.4 continuidade, V05.5 exploração aérea, V05.6 estudo visual de acesso flutuante discreto à reserva/atendimento sem backend (sem mascote, notificações artificiais ou promessas), V05.7 QA. V06 reservas/painel somente após validação da landing. Mídia regional, feedbacks e contato continuam pendentes.

## Registro V05.4–V05.7 — entrega agrupada (03/12/2026)
Usuário autorizou agrupar as entregas restantes para agilizar, mantendo qualidade, e registrou insatisfação parcial: aguardará o conjunto para orientar correções mais precisas. Não considerar V05.3 ou a landing aprovadas. Escopo executado: refinamento de progressão cinematográfica, painel aéreo com transições, estudo de conversão separado (sem integração) e QA disponível. Ver `docs/V05.4-A-V05.7.md` na raiz do projeto para parâmetros, evidências, arquivos e limitações. Referências Villora, Spell UI, Codrops, Costeira Palace preservadas; nenhuma dependência, mídia, fonte ou fato comercial novos. A proposta de conversão não integra a página principal. V06 bloqueada; pendentes mídia regional, feedbacks, contato, revisão de direção artística e validação React/GSAP real. Gate: revisão do conjunto V05 pelo usuário, não publicação.

## Registro V05.8 — revisão global (03/12/2026)
Usuário solicitou consolidar o restante da entrega para pontuar insatisfações. V05.7 permanece sujeita à revisão. Variante local separada `REVISAO-EXPERIENCIA.html`: acesso flutuante V05.6 em contexto (somente abertura/fechamento, ações comerciais desabilitadas) e candidata regional Wikimedia Commons com crédito e licença, dependente de autorização específica e obtenção local. Nenhuma alteração na landing principal, mídia, tipografia, stack ou funcionalidades de produção; nenhuma aprovação inferida. Consultar `docs/revisao/ROTEIRO-DE-REVISAO.md` na raiz para fontes, testes e roteiro. Reexecução de playback V05.7 4/4 passou; teste de estudo 5/5 com posters e fallback regional. Npm EAI_AGAIN; build GSAP real e QA físico pendentes. Feedbacks e contato aguardam dados reais. V06 continua bloqueada até validação da landing.

## Registro V05.9 — correção global autorizada (03/12/2026)
V05.8 reprovada parcialmente: formatos de imagens e exploração aérea, máscara de vídeo ausente na prática, reserva ausente da landing principal, Jacumã vazio, frase final coberta, contraste de menu baixo. Usuário autorizou a revisão agrupada e pesquisa de mídia regional real. Ver `docs/V05.9-CORRECOES.md` na raiz do projeto. Menu escuro legível, composição editorial, máscara CSS de vídeo HTML5 com contorno Switzer da frase, três fotos por ponto aéreo, seção regional com foto licenciada e créditos, encerramento sem sobreposição, demonstração de reserva integrada sem backend. V05.9 é proposta para avaliação; nenhuma aprovação definitiva, novos serviços, disponibilidade fictícia, reservas reais ou publicação. Preservar as referências Villora, Spell UI, Codrops, Costeira Palace, stack e família Switzer. V06 permanece bloqueada; pendentes QA React/GSAP, mídia regional local, feedbacks, contato e aprovação integral.

## Checkpoint V05.10
Para Explore a casa, seguir a decisão mais recente em design.md: sequência vertical da nova gravação Villora (16:59), uma foto principal e duas secundárias alinhadas, sem sobreposição. Não restaurar a galeria horizontal anterior sem autorização. Preservar demais capítulos e escopo. Validar a seção antes de avançar.

## Registro V05.11 — sobreposição de capítulos (03/12/2026)
Usuário aprovou a evolução visual de Explore a casa na V05.10 e solicitou somente o efeito observado na gravação Villora de 16:59:12: os capítulos completos devem subir e cobrir progressivamente o capítulo anterior durante o scroll. Este registro substitui a proibição de sobreposição entre capítulos do registro V05.10, mas preserva a proibição de sobreposição entre fotografias dentro do mesmo capítulo. Manter integralmente as nove fotos, textos, proporções, alinhamentos, cores e demais seções. Implementado sticky nativo com camadas opacas, alturas medidas via ResizeObserver, rolagem reversível e fallback sem movimento. Sem dependências novas, sem mudanças em reservas. Ver docs/V05.11-SCROLL-EMPILHADO.md. Aguardando validação visual.


## Checkpoint V05.11 — demonstração ao cliente (03/12/2026)
O usuário solicitou consolidar a documentação, versionar no Git e publicar um link para avaliação pelo cliente. A autorização limita-se à preparação de uma demonstração, não ao lançamento comercial definitivo. A composição V05.10 foi elogiada; o efeito de sobreposição de capítulos V05.11 foi entregue e ainda não recebeu confirmação visual específica. Manter uma foto principal e duas secundárias iguais, sem sobreposição entre fotografias; os capítulos completos se cobrem durante a rolagem, com reversão e alternativa sem movimento. Preservar identidade, stack, mídias e demais seções. Reserva é interface demonstrativa, sem disponibilidade, envio ou pagamento. Feedbacks, contato, mídia regional definitiva, direitos de publicação dos materiais e QA integral continuam pendentes. Manter noindex (não é controle de acesso). A publicação depende da verificação local do build React/GSAP e da autorização de uso público das mídias. Não redistribuir arquivos de fonte em repositórios; usar a cópia oficial do usuário apenas como webfont no site, conforme FFL. Referências e gravações não são assets de produção. Consultar `docs/PUBLICACAO-V05.11.md` na raiz. V06 permanece bloqueada.
