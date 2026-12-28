<p align="center"><img src="logo.svg" width="96" alt="Símbolo do VentanIa"></p>

# VentanIa 0.9.4

**Continuação independente do Vodka.** O VentanIa mantém modificações comunitárias para a versão Windows x64 do Vodka 0.9.2. A numeração 0.9.4 identifica esta edição local. O VODKA original foi criado por **skuza**.

## Créditos do projeto original

- **skuza e colaboradores do VODKA** desenvolveram a versão para Windows x64 da qual o VentanIa deriva.
- **[roystonfernz21](https://github.com/roystonfernz21) e colaboradores do larp (CNF build)** forneceram a base de código usada diretamente pelo VODKA.
- **Marvisak e colaboradores do VIctory** desenvolveram a camada original de compatibilidade com Xbox Series.
- **ivall e colaboradores do XCL** forneceram uma referência para o comportamento do jogo.
- **TrustNo1 e colaboradores do Darner** contribuíram com os controles de teclado e mouse e a interação com o mapa e os menus.

O [guia original do VODKA, preservado pelo Vodka Continued](https://git.gtahub.st/ClemEsBot1/vodka-continued/src/branch/main/docs/vodka-guide.md#license-and-credits), reúne os créditos completos e detalha as contribuições de cada projeto.

## Escopo e respeito aos direitos autorais

O objetivo do VentanIa é permitir que a comunidade examine, teste e melhore o controle de FPS e a interface do Vodka. Para isso, publicamos o código que aplica as alterações localmente e a identidade visual do VentanIa. Quem quiser revisar o temporizador, por exemplo, pode ler [intro.s](intro.s) sem baixar o jogo.

O [gerador](build.py) verifica os dois executáveis do Vodka por SHA-256, lê os arquivos locais e grava as versões modificadas em `dist/`. Ele não baixa o jogo nem altera seus arquivos. O repositório não hospeda os executáveis originais ou modificados, o código-fonte completo do Vodka, arquivos do GTA VI, músicas, modelos, texturas, chaves de acesso ou links para obter esses materiais.

O VentanIa é independente da Rockstar Games e da Take-Two Interactive. As referências a GTA VI identificam o contexto de uso. A licença deste projeto cobre as modificações aqui publicadas e não concede direitos sobre conteúdo de terceiros.

Se você representa um titular de direitos e identificou material específico que merece revisão, abra uma [issue](https://github.com/Eric55757/VentanIa/issues/new) indicando o arquivo, as linhas ou o commit e a obra em questão. Isso permite avaliar o trecho apontado e corrigir o problema sem expor dados pessoais em público.

## Recursos

- Limites de 10, 12, 15, 20, 30, 40, 60 e 120 FPS, além de Auto.
- Com um limite numérico, a opção de intro usa o início da decodificação de áudio como sinal para aplicar 30 FPS por 15 segundos. Depois restaura o limite escolhido. O áudio pode começar antes da cena.
- O limite permanece o mesmo nos menus e no mapa. A geração de quadros continua sob controle do Vodka.
- O novo [ícone do Windows](VentanIa.ico) vem incorporado ao launcher em sete tamanhos, de 16 a 256 pixels. O arquivo separado é opcional.
- O cabeçalho identifica o VentanIa e dá crédito ao Vodka. O botão de atualização do rodapé fica inativo. Outros componentes originais podem acessar a rede.

## Gerar no Windows x64

Use PowerShell 7 (pwsh), Python 3.10 ou mais recente, Node.js 22 ou mais recente e GNU Binutils do MinGW-w64 com as, ld e objcopy no PATH. O gerador usa as bibliotecas padrão. Ele verifica os hashes SHA-256 dos originais antes de gerar os arquivos.

1. Separe uma pasta com os originais vodka-launcher.exe e vodka.exe da versão 0.9.2. O gerador rejeita versões modificadas.
2. Na raiz deste repositório, execute o comando abaixo, substituindo o caminho pelo da sua pasta.

```powershell
python build.py "D:\Vodka-original"
node --check dist/ui.mjs
```

3. Copie apenas dist/VentanIa.exe e dist/vodka.exe para uma **cópia** da instalação completa. Preserve os arquivos originais.
4. Abra `VentanIa.exe`. Se o Explorador ainda mostrar o ícone antigo, renomeie o launcher para `VentanIa Launcher.exe` e abra-o pelo novo nome. Confira se o caminho do motor aponta para o vodka.exe da cópia. O nome do motor, as pastas de configuração e algumas referências visuais internas ao Vodka foram mantidos por compatibilidade.

Para testar, escolha 15 FPS e ative a intro. Verifique no F9 a mudança para 30 e o retorno a 15. Repita com a opção desativada. A identificação de quadros gerados depende do contador usado.

## Estrutura

- build.py verifica os arquivos, monta as tabelas de FPS e gera os executáveis.
- launcher.cjs adapta localmente a interface compactada no launcher.
- intro.s implementa o temporizador x86-64 e a restauração do limite.
- logo.svg contém o símbolo do VentanIa. icon.ps1 gera sete tamanhos pelo WPF e icon_resource.py incorpora o ícone ao launcher e grava dist/VentanIa.ico.

## Licença

O código das modificações deste repositório é disponibilizado sob a GNU GPL v3. Consulte [LICENSE](LICENSE). Os componentes externos mantêm suas respectivas licenças. Não inclua a pasta dist, arquivos de jogo, logs pessoais ou executáveis em contribuições.

