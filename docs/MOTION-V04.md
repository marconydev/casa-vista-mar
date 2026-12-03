# Partitura V04 — protótipo para avaliação
Referência: gravação 252.mp4 (50,83 s, 1728×1080) e quadro de estudo incluído. V02/V03 são a base de composição; V03 parcialmente aprovada. Os tempos abaixo são parâmetros propostos para validação, não aprovações definitivas. Sem copiar código ou ativos da Villora.

| Capítulo | Fonte | Comportamento proposto | Reverso/fallback |
|---|---|---|---|
| 01 Chegada | 237, 4–14 s | full-bleed, assinatura monumental inferior, entrada de título de 0,95 s; escala 1→1,06 com scroll | título sempre legível; poster em pausa |
| 02 Conheça a casa | texto editorial + 239, 2–12 s | respiro assimétrico; cena sticky 205svh desktop, 170svh mobile; clip oval→retângulo (0–82%); legenda entra 56–95% | progresso reversível; vídeo estático no modo reduzido |
| 03 Ambientes | 214, 211, 238, 240 | spreads editoriais assimétricos; trilho horizontal calculado pela largura real; profundidade com transformação interna de mídia | vertical abaixo de 768 px e reduced motion |
| Exploração aérea | quadro 237 (aerial-v02) | 3 pontos sobre áreas identificáveis: piscina, cobertura gourmet e acesso; painel atualizado por clique/toque/teclado | controles textuais redundantes, sem planta inferida |
| 04 Jacumã | sem mídia regional | capítulo azul atlântico e título; conteúdo regional pendente | sem imagens fictícias, sem afirmação de vista/distância |
| Feedbacks | sem material | espaço de revisão não publicável | não há avaliações inventadas |
| 05 Estadia | 240, 14,7–16,8 s | vídeo noturno inicialmente entre textos; expansão 5–80%, título 56–95%; sticky 195svh desktop, 160svh mobile | poster e texto no modo reduzido; contato pendente |

Mídias: H.264, 720×1280, 30 fps, originais AAC. Derivados sem áudio H.264 CRF 23–24, faststart, 720×1280; cortes para retirar vinhetas finais, preservando marcas presentes no quadro e sem reconstrução. Fotos 214/211 recortadas acima dos textos. Imagem de quarto verdadeira substitui o quadro de piscina incorretamente rotulado como acomodação na V02. Enquadramentos desktop exigem crop de vídeos verticais; não há como recuperar campo visual fora da captura. Sem mídia regional, a transição tipográfica de mídia foi aplicada no encerramento, não simulada com praia. As cenas finais usam trechos de propriedade, não de Jacumã. Todos os textos são propostas autorais apoiadas nas informações confirmadas.

Implementação: React/Vite/TS; GSAP ScrollTrigger controla progresso, CSS sticky separa o contêiner fixado dos elementos animados. Prévia independente de npm usa o mesmo TypeScript compilado e requestAnimationFrame/passive scroll para progressão. IntersectionObserver ativa vídeos em vista; pausa fora dela e no modo reduzido; fontes locais originais; nenhuma biblioteca extra. Sem smooth scroll ou WebGL. A fidelidade final ao ritmo da Villora permanece em validação, especialmente crop desktop e referência mobile não recebida.
