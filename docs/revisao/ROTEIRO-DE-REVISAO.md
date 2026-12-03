# CASA VISTA MAR 360 — roteiro de revisão global

Versão V05.8, exclusivamente para revisão, **não aprovada para publicação**. O objetivo é reunir as etapas V04–V05.7 e visualizar em contexto duas propostas que estavam separadas. A versão React/Vite existente e o PREVIEW.html foram preservados byte a byte; `REVISAO-EXPERIENCIA.html` é a variante de estudo local (controlador nativo, não GSAP).

## Abra primeiro
- No Windows, execute `ABRIR-REVISAO.cmd` a partir da raiz do projeto. Se a fonte estiver preparada na versão anterior, ela é reutilizada. Se não estiver, o inicializador procura o ZIP original já fornecido pelo usuário. O estudo regional precisa de internet para carregar a foto candidata do Wikimedia Commons. Não há envio de formulários, autenticação, dados de reserva ou contato.
- Para verificar a versão principal com GSAP no ambiente já instalado: `npm run dev -- --port 5174 --strictPort` e http://127.0.0.1:5174. Esta versão não inclui as duas propostas de estudo; elas dependem de aprovação específica. Não instalar novamente se já funciona.

## Revisão — marcar o que não agrada
| Capítulo | O que avaliar | Observações / alteração desejada |
|---|---|---|
| 01 A chegada | Enquadramento do drone, escala da Switzer, entrada do título, navegação e contraste | |
| 02 Conheça a casa | Ritmo editorial, legibilidade, duração e continuidade da expansão da piscina | |
| 03 Explore os ambientes | Assimetria, formatos, máscaras, velocidade horizontal e ordem das mídias | |
| 03B Tipografia audiovisual | Frase, peso, escala, vídeo visível apenas nas letras, entrada e saída | |
| 03C Exploração aérea | Enquadramento, pontos, troca de fotografia, clareza dos controles | |
| 04 Descubra Jacumã | Foto candidata, crédito, composição e transição; não é uma vista da casa | |
| Feedbacks | Posição e espaço previsto; nenhum depoimento fictício | |
| 05 Encerramento | Vídeo, ritmo, tipografia, passagem para o rodapé | |
| Interface flutuante (estudo) | Posição, tamanho, comportamento e convivência com menu/mídia | |
| Mobile | Legibilidade, toque, rolagem, composição e desempenho real | |

Sugestão de registro: seção + minuto/segundo ou captura + o que incomoda + como deveria funcionar + trecho da referência. Não precisa preencher todos os itens; pode enviar uma gravação única e comentários na ordem em que aparecem.

## Pendências que não podem ser inventadas
- Avaliações reais de hóspedes: aguardando material e autorização de publicação.
- Canal de contato: indefinido. Não há botão comercial ativo; o painel de estudo abre/fecha, mas as duas ações estão desabilitadas.
- Mídia regional definitiva: proposta abaixo, dependente de aprovação e obtenção local. Não declarar vista, distância, localização à beira-mar ou relação geográfica não confirmada.
- Textos, enquadramentos, paleta e direção de arte ainda em revisão; não marcar V05 como aprovada.
- Sistema de reservas, pagamentos, disponibilidade e painel administrativo permanecem bloqueados até aprovação da landing page e levantamento posterior.

## Fonte regional candidata
Praia de Jacumã.jpg, Gustavolopes175, 13/05/2014, 2592 × 1456, CC BY-SA 3.0. Fonte: https://commons.wikimedia.org/wiki/File:Praia_de_Jacum%C3%A3.jpg ; licença https://creativecommons.org/licenses/by-sa/3.0/ ; original https://upload.wikimedia.org/wikipedia/commons/2/2a/Praia_de_Jacum%C3%A3.jpg . Foto de arquivo, não comprova aparência atual nem vista da propriedade. Uso gratuito com crédito, link de licença, indicação de alterações e compartilhamento sob licença compatível quando aplicável. A imagem foi visualizada no resultado web, mas não foi possível baixar os bytes para este ambiente. Somente o estudo HTML referencia o endereço remoto, com crédito e fallback de texto. O site principal não foi modificado. Se o usuário aprovar, obter o arquivo original e incluir localmente antes de publicar.
Alternativa para análise: Coqueirinho beach Paraíba.jpg, Matti Blume, 03/08/2015, licença CC BY-SA 4.0 selecionável. https://commons.wikimedia.org/wiki/File:Coqueirinho_beach_Para%C3%ADba.jpg . Não incorporada.

## Evidências desta entrega
- Reexecução do teste de reprodução da V05.7 final: 4/4 arquivos (arrival, pool, house, evening), avanço do currentTime e pausa em reduced motion; `../evidence-v05-7/qa-playback.json` atualizado nesta cópia.
- `qa-review.json`: 5/5 viewports com posters e Switzer original; abertura/fechamento do painel, Escape e foco, ações bloqueadas, fallback regional em caso de erro de rede, ausência de overflow e pageerrors. Foto externa deliberadamente bloqueada nesse teste, portanto seu carregamento visual no navegador não foi verificado. Capturas 1440 e 390 do estudo.
- `npm install` reexperimentado: EAI_AGAIN no registro npm. Build React/Vite/GSAP, QA real GSAP, Safari, aparelhos físicos e performance integral não validados. Não há alegação de paridade exata com Villora.
- Nenhuma fonte redistribuída; ZIP da fonte original permanece com o usuário. Nenhuma nova dependência ou alteração nos arquivos de implementação principal. O estudo não é a versão publicada.
