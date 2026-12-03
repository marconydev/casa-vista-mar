# QA V04 — 03/12/2026

## Executado
- Reabertura dos 6 arquivos do ZIP V03 FINAL, inspeção da gravação 252.mp4, mockups, imagens e vídeos 237–240.
- FFprobe dos originais; FFmpeg para derivados; fonte Switzer original carregada nos testes locais.
- TypeScript 5.8 global: compilação estrita isolada de `src/motion-core.ts` para JS sem dependências. Prévia gerada a partir deste controlador e da mesma estrutura HTML/CSS.
- Playwright Python com Chromium gerenciado: navegação para file:// e loopback bloqueada por política do ambiente. Renderização local em documento isolado com fontes e mídias inline em memória. Primeira execução com vídeos alcançou capturas desktop de hero, expansão (0, 50, 95%), galeria, mapa aéreo e encerramento; a execução total excedeu o limite e não há resultado integral de vídeo.
- Segunda execução de documento isolado, apenas posters e fonte original, passou em 1440×900, 1280×800, 1024×768, 768×1024 e 390×844. Assertivas: título sem overflow, largura da página sem overflow, menu e Escape, expansão de 0→0,61→1→0,24 com reversão, galeria horizontal desktop/vertical mobile, seleção dos três pontos, final expandido, reduced motion e ausência de erros JavaScript. Ver `evidence/qa-native.json`.
- Capturas desktop da primeira execução e mobile da segunda são evidência parcial, não gravação contínua nem aprovação visual.

## Não executado / limitações
- `npm install`: registro npm indisponível (DNS EAI_AGAIN). Não foi possível compilar ou executar React/GSAP/Vite nem os testes Playwright TypeScript. Não foi gerado lockfile. Não testados Safari/iOS, Android real, FPS, LCP/CLS/INP, latência de decodificação e falha real de vídeo em todos os dispositivos.
- A abertura do launcher Windows e a navegação pelo arquivo local no PC do usuário não foram testadas neste Linux; os arquivos foram revisados estaticamente. O teste isolado não prova funcionamento de URLs no navegador final.
- O fallback nativo serve para validação visual inicial e não foi aprovado como substituto definitivo da stack. Coreografia e posicionamento de hotspots pendem de revisão do usuário; pontos são associados apenas a elementos visíveis no quadro. No desktop, a mídia vertical exige recorte relevante. As marcas gráficas originais permanecem; não houve remoção artificial. Não foi simulada mídia de Jacumã ou feedback.
- Paleta e proporções seguem a base raster V02/V03 por aproximação; textos e escalas reais precisam de revisão. Seção de feedback e notas de pendência são de protótipo, não publicáveis. O contato continua bloqueado.

## Arquivos criados
`src/page.html`, `src/motion-core.ts`, `src/App.tsx`, `src/main.tsx`, `public/site.css`, `public/media/*`, `index.html`, `PREVIEW.html`, `ABRIR-PREVIEW.cmd`, `package.json`, `tsconfig.json`, `vite.config.ts`, `playwright.config.ts`, `tests/*`, `docs/*`. Não houve publicação ou alteração de projeto externo. Originais intactos.

## Próximo gate
Usuário valida experiência local e textos; executar instalação/build e testes GSAP em ambiente com npm, corrigir fidelidade e validar mídias/contato antes de publicação. Nenhum desenvolvimento de reserva ou painel autorizado.
