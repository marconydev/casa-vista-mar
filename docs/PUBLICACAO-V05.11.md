# Publicação de demonstração — V05.11

## Estado
Versão 0.5.11, após V05.9 corretiva, V05.10 composição editorial e V05.11 scroll empilhado. Não é lançamento comercial. Evidência V05.11: testes em seis larguras na prévia nativa com posters; build React/GSAP ainda não verificado neste ambiente. A confirmação visual do cliente e do usuário permanece pendente.

## Checklist local (Git Bash)
1. Na raiz do projeto, `npm pkg get version` deve retornar `"0.5.11"`.
2. Verificar que a fonte oficial já está em `public/fonts/Switzer-Variable.woff2`. Não adicionar a fonte ao Git; o .gitignore original a exclui. Conferir licença ITF FFL 2.0, seções 01 e 02: self-hosting para uso próprio é permitido, redistribuição em repositórios não.
3. `node scripts/baixar-jacuma.mjs` e conferir a imagem e seus créditos. Confirmar direitos das fotos/vídeos do imóvel antes de expor o link.
4. `npm run typecheck && npm run build`. Se falhar, interromper e corrigir com base no erro. `npm run preview -- --port 4173 --strictPort`. Testar desktop e mobile, menu, scroll empilhado, vídeo nas letras, exploração aérea, Jacumã e reserva demonstrativa. Verificar a fonte no navegador e a existência de `dist/fonts/Switzer-Variable.woff2`, `dist/index.html`, `dist/media/`.
5. Conferir `git status --short`, `git remote -v`, `git branch --show-current`. Criar repositório privado vazio se necessário. Nunca forçar push; não incluir node_modules, dist, fontes, arquivos .env, gravações de referência ou materiais privados. Verificar arquivos staged antes do commit. Guardar package-lock.json local se existente.
6. Commit sugerido: `feat: consolida landing cinematografica v0.5.11 para demonstracao`. Push da branch correta ao remoto verificado.
7. Hospedagem proposta: Cloudflare Pages Direct Upload com a pasta dist produzida localmente (sem publicar código-fonte ou documentação). Não fazer upload da pasta do projeto. O link pages.dev é público por padrão; noindex não restringe acesso. Se confidencial, usar acesso autenticado antes de enviar. Não publicar caso direitos ou QA estejam pendentes.
8. Abrir link gerado em janela anônima e testar o mesmo fluxo. Enviar apenas como demonstração, explicando que reserva ainda não funciona.

## Referências
- https://developers.cloudflare.com/pages/get-started/direct-upload/
- https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- https://www.fontshare.com/licenses

Não foram executados commit, push ou deploy neste ambiente. Nenhum código de interface foi modificado por esta atualização documental.
