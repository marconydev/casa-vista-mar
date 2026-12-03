<!-- Estado atual: V05.11; leia o checkpoint final antes de aplicar instruções históricas. -->
# Diretrizes técnicas — motion, mídia e performance

Aplicar somente dentro do escopo autorizado. Estas são regras de qualidade e opções técnicas, não uma stack aprovada. Baseadas nas skills Creative Dev 3D & Motion: coreografias-scroll-gsap, performance-webgl-threejs e blender-motion-video.

## Mídia real
Inventariar arquivos: origem, duração, resolução, proporção, FPS, codec, orientação, áudio, cena, nitidez e direitos. Preservar originais; propor derivados otimizados e posters reais. Não presumir que exista um plano aéreo ou interno específico. Propor storyboard com clipe, trecho, enquadramento, conteúdo, transição e fallback. Validar cortes em desktop e mobile antes de exportar versões finais. Não alterar a realidade física da casa. Blender não é necessário por padrão; usar apenas se houver necessidade aprovada, sem render caro não autorizado.

## GSAP / ScrollTrigger (candidatos, não dependências aprovadas)
- Inspecionar stack e versões antes de propor instalação. Manter scroll nativo; não introduzir smooth scroll ou WebGL por conveniência.
- Descrever cada beat com intervalo, foco, movimento, estado final, comportamento reverso e acesso por âncora. Usar scrub apenas quando o progresso realmente depender da rolagem; pin somente quando necessário à narrativa.
- Conteúdo semântico e legível mesmo sem JS/animação. Separar elemento fixado de elemento animado. Reservar dimensões de mídia, priorizar transform/opacity, evitar reflow e will-change indiscriminado.
- Uma timeline por sequência coesa; evitar controladores concorrentes. Definir start/end e medidas responsivas; refresh após fontes/mídia ou mudança real de layout, nunca a cada frame.
- Galeria horizontal: calcular deslocamento real do track; não fixar se não houver deslocamento. Propor alternativa vertical no mobile se a leitura ou o foco forem prejudicados.
- Usar matchMedia/context ou integração oficial adequada; limpar triggers, listeners e observers no teardown. Não destruir recursos de outras seções.
- Reduced motion: remover parallax, pins e scrub prolongados; oferecer conteúdo estático completo. Testar scroll reverso, rápido, resize, âncoras, teclado, remount e orientação.

## Vídeo web
Propor codecs e resolução conforme os arquivos e dispositivos; não fixar parâmetros sem inspeção. Poster estático e fallback para falha de reprodução. Autoplay decorativo somente sem som, inline e respeitando preferências e restrições do navegador; oferecer controle de pausa quando aplicável. Não carregar todos os vídeos de uma vez. Priorizar mídia inicial, lazy load das demais e pausar mídia fora de uso. Medir bytes, tempo de carregamento e custo de decodificação. Se houver vídeo controlado pelo scroll, testar seek e keyframes; evitar buscas concorrentes e fornecer alternativa se o dispositivo não sustentar fluidez.

## WebGL / Three.js — somente mediante aprovação específica
Justificar benefício que vídeo e CSS não entregam. Medir linha de base, frame times, long tasks, draw calls, memória e carregamento; não confundir FPS médio com fluidez. Um único loop, DPR controlado, render sob demanda quando possível, suspensão fora de vista e descarte de recursos próprios. Não criar geometrias ou texturas a cada frame. Comparar antes/depois em condições iguais e preservar fallback sem WebGL. Não prometer desempenho não medido.

## Acessibilidade e qualidade
Testar contraste, foco visível, ordem de teclado, semântica, textos alternativos reais, zoom, navegação touch e controles de movimento. Não ocultar informações essenciais em hover ou animações. Medir LCP, CLS e INP quando houver ferramentas; distinguir laboratório de dados reais. Não prometer metas sem medição. Conferir SEO técnico e metadados somente com informações aprovadas; não inventar avaliações estruturadas ou endereço.

## Referências técnicas oficiais
- https://gsap.com/docs/v3/Plugins/ScrollTrigger/
- https://gsap.com/docs/v3/GSAP/gsap.matchMedia()/
- https://gsap.com/resources/React/
- https://threejs.org/manual/en/responsive.html
- https://threejs.org/manual/en/cleanup.html

## Dependência tipográfica e exploração aérea
Consultar `typography.md` antes de renderizar V03. Após futura implementação autorizada, atualizar medições de scroll somente após carregamento das fontes. Exploração aérea interativa aprovada conceitualmente: pontos reais verificados, acessíveis por teclado e toque, alternativa textual, sem inferir cômodos não identificáveis. Não introduzir WebGL por padrão.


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

## Registro V05.9 — correção global autorizada (03/12/2026)
V05.8 reprovada parcialmente: formatos de imagens e exploração aérea, máscara de vídeo ausente na prática, reserva ausente da landing principal, Jacumã vazio, frase final coberta, contraste de menu baixo. Usuário autorizou a revisão agrupada e pesquisa de mídia regional real. Ver `docs/V05.9-CORRECOES.md` na raiz do projeto. Menu escuro legível, composição editorial, máscara CSS de vídeo HTML5 com contorno Switzer da frase, três fotos por ponto aéreo, seção regional com foto licenciada e créditos, encerramento sem sobreposição, demonstração de reserva integrada sem backend. V05.9 é proposta para avaliação; nenhuma aprovação definitiva, novos serviços, disponibilidade fictícia, reservas reais ou publicação. Preservar as referências Villora, Spell UI, Codrops, Costeira Palace, stack e família Switzer. V06 permanece bloqueada; pendentes QA React/GSAP, mídia regional local, feedbacks, contato e aprovação integral.


## Checkpoint V05.11 — demonstração ao cliente (03/12/2026)
O usuário solicitou consolidar a documentação, versionar no Git e publicar um link para avaliação pelo cliente. A autorização limita-se à preparação de uma demonstração, não ao lançamento comercial definitivo. A composição V05.10 foi elogiada; o efeito de sobreposição de capítulos V05.11 foi entregue e ainda não recebeu confirmação visual específica. Manter uma foto principal e duas secundárias iguais, sem sobreposição entre fotografias; os capítulos completos se cobrem durante a rolagem, com reversão e alternativa sem movimento. Preservar identidade, stack, mídias e demais seções. Reserva é interface demonstrativa, sem disponibilidade, envio ou pagamento. Feedbacks, contato, mídia regional definitiva, direitos de publicação dos materiais e QA integral continuam pendentes. Manter noindex (não é controle de acesso). A publicação depende da verificação local do build React/GSAP e da autorização de uso público das mídias. Não redistribuir arquivos de fonte em repositórios; usar a cópia oficial do usuário apenas como webfont no site, conforme FFL. Referências e gravações não são assets de produção. Consultar `docs/PUBLICACAO-V05.11.md` na raiz. V06 permanece bloqueada.
