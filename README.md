# CASA VISTA MAR 360 — V05.11 · Demonstração para avaliação

Protótipo de validação, não versão publicada. Os registros abaixo preservam o histórico; para o estado atual e publicação de demonstração, consultar `docs/PUBLICACAO-V05.11.md`. Base: V03 parcialmente aprovada; referência `252.mp4`; autorização explícita para stack e coreografia V04.

## Abrir sem instalar nada (Windows)
1. Extraia todo este ZIP para uma pasta de projeto (por exemplo, Documentos/Projetos/casa-v04).
2. Execute `ABRIR-PREVIEW.cmd`. Ele procura o ZIP oficial `Switzer_Complete.zip` já baixado por você nos Downloads, Desktop ou junto ao projeto. Se não encontrar, copie o ZIP original para a pasta do projeto e execute novamente. O arquivo WOFF2 é copiado sem modificações. O navegador abre `PREVIEW.html`.
3. Role devagar e depois para cima; experimente Menu, as três marcações aéreas e o controle de movimento. Para mobile, use o dispositivo ou modo responsivo do navegador.

A prévia HTML usa a mesma estrutura, CSS, mídias e funções de progresso do código-fonte React, mas com controlador nativo de contingência (sem GSAP), para permitir inspeção offline. Não substitui a implementação GSAP aprovada. Não há servidor, cadastro, reserva, calendário ou contato falso.

## Rodar a versão React/TypeScript/Vite/GSAP (Windows, VS Code)
Com Node.js instalado, abra o terminal na pasta extraída. O launcher anterior prepara a fonte local, sem redistribuição do binário. Depois:

```powershell
npm install
npm run dev
```

Abra a URL indicada pelo Vite (normalmente http://127.0.0.1:5173). Para validar: `npm run typecheck`, `npm run lint`, `npm run build`, `npx playwright install chromium`, `npm test`. A instalação e o build completo não puderam ser executados no ambiente de criação por erro de DNS do npm. Nenhum lockfile foi inventado. Versões fixadas para reproducibilidade inicial, dependências transitivas dependem da resolução do npm. Os testes Playwright da versão GSAP foram escritos, não executados.

## Documentação e evidências
- `docs/casa-vista-mar-360/`: skill original com histórico V04 acrescentado.
- `docs/MOTION-V04.md`: partitura e adaptação da gravação.
- `docs/QA.md`: resultados, limites e pendências.
- `docs/evidence/`: capturas reais do Chromium isolado e relatório JSON de testes com posters.
- `docs/media-frames.jpg` e `docs/villora-study.jpg`: inventário visual.

## Licença e publicação
Switzer: use o ZIP original Fontshare recebido pelo usuário; nenhum binário tipográfico é redistribuído neste pacote. Os vídeos e imagens são derivados/cortes dos materiais enviados, sem geração de cenas. Não publicar antes de validação de direitos, layout, textos, mídia regional, feedbacks, contatos, QA completo e autorização do usuário. Não incluir mídia de referência da Villora em uma publicação.

## Atualização V05.1
Refinamento apenas do menu. Consulte `docs/V05.1-MENU.md` e `docs/evidence-v05-1/`. Para rodar o projeto já instalado: `npm run dev -- --port 5174 --strictPort`. A fonte original continua sendo preparada pelo launcher, se necessária. Nenhuma dependência nova.

## Atualização V05.2
Apenas tipografia cinética; menu e demais áreas preservados. Consulte `docs/V05.2-TIPOGRAFIA.md` e `docs/evidence-v05-2/`. Projeto já instalado: `npm run dev -- --port 5174 --strictPort`. Sem novas dependências ou mudanças de fonte.

## Atualização V05.3A/B
Máscaras de galeria e vídeo nas letras. Consulte `docs/V05.3-IMAGENS-TIPOGRAFIA-AUDIOVISUAL.md`. Na versão já instalada, preserve a fonte e node_modules e execute `npm run dev -- --port 5174 --strictPort`.

## Atualização agrupada V05.4–V05.7
Com o projeto já instalado, faça backup, substitua os arquivos da atualização na raiz e execute `npm run dev -- --port 5174 --strictPort`. Abra http://127.0.0.1:5174. Para avaliar o estudo de conversão, abra `ESTUDO-CONVERSAO.html` diretamente no navegador (arquivo separado, sem integração). Consulte `docs/V05.4-A-V05.7.md` e `docs/evidence-v05-7/`. Para verificar a stack no seu ambiente: `npm run typecheck`, `npm run build` e `npm test` (Playwright instalado). Não é versão final aprovada.

## V05.8 — revisão global (estudo separado)
Execute `ABRIR-REVISAO.cmd` para visualizar o conjunto V05.7 com o estudo flutuante e a proposta regional em contexto. A fotografia candidata é externa e depende de internet; créditos e fallback incluídos. Para a versão React/GSAP use a execução já instalada da V05.7, preservada. Consulte `docs/revisao/ROTEIRO-DE-REVISAO.md`. As duas propostas não integram o site principal e não têm aprovação definitiva. Nenhum sistema de reservas, contato ou publicação foi iniciado.

## V05.9 — revisão corretiva consolidada (substitui a V05.8 de revisão)
A atualização integra as correções na página principal, em vez de escondê-las em um estudo separado. Faça backup, extraia o ZIP na raiz da V05.8 e execute `npm run dev -- --port 5174 --strictPort`. Não é necessário reinstalar dependências. O predev tenta obter a foto licenciada de Jacumã (até 7 segundos); se não for possível, a página tenta a URL original e oferece link de origem. Sem download de terceiros sem licença. A prévia nativa continua disponível em `ABRIR-PREVIEW.cmd`, com o mesmo HTML/CSS/controlador. O formulário de reservas é exclusivamente demonstrativo, não consulta nem grava dados. As avaliações reais continuam pendentes; a seção existente está oculta no protótipo para o cliente. Não publicar. Consulte `docs/V05.9-CORRECOES.md`.

### V05.10 — revisão de Explore a casa
Atualização localizada sobre V05.9. Confirmar `npm pkg get version` → `"0.5.10"`. Abra `http://127.0.0.1:5175/#ambientes` após iniciar `npm run dev -- --port 5175 --strictPort --force`. Consulte `docs/V05.10-EXPLORE-A-CASA.md`.

### V05.11 — sobreposição de capítulos
Atualização sobre V05.10. Ver `docs/V05.11-SCROLL-EMPILHADO.md`. Confirmar versão `0.5.11` e usar `npm run dev -- --port 5175 --strictPort --force`; acessar `http://127.0.0.1:5175/#ambientes`.


## Checkpoint V05.11 — demonstração ao cliente (03/12/2026)
O usuário solicitou consolidar a documentação, versionar no Git e publicar um link para avaliação pelo cliente. A autorização limita-se à preparação de uma demonstração, não ao lançamento comercial definitivo. A composição V05.10 foi elogiada; o efeito de sobreposição de capítulos V05.11 foi entregue e ainda não recebeu confirmação visual específica. Manter uma foto principal e duas secundárias iguais, sem sobreposição entre fotografias; os capítulos completos se cobrem durante a rolagem, com reversão e alternativa sem movimento. Preservar identidade, stack, mídias e demais seções. Reserva é interface demonstrativa, sem disponibilidade, envio ou pagamento. Feedbacks, contato, mídia regional definitiva, direitos de publicação dos materiais e QA integral continuam pendentes. Manter noindex (não é controle de acesso). A publicação depende da verificação local do build React/GSAP e da autorização de uso público das mídias. Não redistribuir arquivos de fonte em repositórios; usar a cópia oficial do usuário apenas como webfont no site, conforme FFL. Referências e gravações não são assets de produção. Consultar `docs/PUBLICACAO-V05.11.md` na raiz. V06 permanece bloqueada.
