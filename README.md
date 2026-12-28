<p align="center"><img src="logo.svg" width="96" alt="Símbolo do VentanIa"></p>

# VentanIa Lab 1.0.1

**Continuação independente do Vodka.** O VentanIa mantém modificações comunitárias para a versão Windows x64 do Vodka 0.9.2. A numeração do VentanIa é independente. O VODKA original foi criado por **skuza**.

[Baixar a versão 1.0.1 para Windows x64](https://github.com/Eric55757/VentanIa/releases/tag/v1.0.1) · [Novidades, requisitos e modos de compatibilidade](RELEASE-1.0.1.md)

## Créditos do projeto original

- **[alerthw e colaboradores do SandyPascal](https://github.com/alerthw/SandyPascal/tree/v1.0.9)** desenvolveram o motor de compatibilidade integrado ao Lab.

- **skuza e colaboradores do VODKA** desenvolveram a versão para Windows x64 da qual o VentanIa deriva.
- **[roystonfernz21](https://github.com/roystonfernz21) e colaboradores do larp (CNF build)** forneceram a base de código usada diretamente pelo VODKA.
- **Marvisak e colaboradores do VIctory** desenvolveram a camada original de compatibilidade com Xbox Series.
- **ivall e colaboradores do XCL** forneceram uma referência para o comportamento do jogo.
- **TrustNo1 e colaboradores do Darner** contribuíram com os controles de teclado e mouse e a interação com o mapa e os menus.

O [guia original do VODKA, preservado pelo Vodka Continued](https://git.gtahub.st/ClemEsBot1/vodka-continued/src/branch/main/docs/vodka-guide.md#license-and-credits), reúne os créditos completos e detalha as contribuições de cada projeto.

## Escopo e respeito aos direitos autorais

O objetivo do VentanIa é permitir que a comunidade examine, teste e melhore o controle de FPS e a interface do Vodka. Para isso, publicamos o código que aplica as alterações localmente e a identidade visual do VentanIa. Quem quiser revisar o temporizador, por exemplo, pode ler [intro.s](intro.s) sem baixar o jogo.

O repositório contém o código das modificações do VentanIa. O pacote Windows na seção Releases inclui os executáveis e componentes necessários ao launcher. Os arquivos do jogo ficam fora do pacote. As licenças e os avisos dos componentes de terceiros acompanham a distribuição.

O VentanIa é independente da Rockstar Games e da Take-Two Interactive. As referências a GTA VI identificam o contexto de uso. A licença deste projeto cobre as modificações aqui publicadas e não concede direitos sobre conteúdo de terceiros.

Se você representa um titular de direitos e identificou material específico que merece revisão, abra uma [issue](https://github.com/Eric55757/VentanIa/issues/new) indicando o arquivo, as linhas ou o commit e a obra em questão. Isso permite avaliar o trecho apontado e corrigir o problema sem expor dados pessoais em público.

## O que mudou desde a 1.0.0

- **Stop Game** agora encerra o motor de compatibilidade junto com o processo que o iniciou. Salve a partida antes de usar o botão, pois o encerramento é forçado.
- **Intro a 30 FPS** nos dois motores. Ative a opção de intro e escolha um limite numérico. Os 15 segundos começam com a inicialização do decodificador de áudio Opus. Ao terminar, o limite escolhido volta.
- **Mapa a 30 FPS** nos dois motores. Com um limite numérico abaixo de 30, abrir o mapa eleva o limite para 30 e fechar restaura o valor anterior. Outros menus e o modo foto ficam fora do ajuste.
- **Limites personalizados** de 10, 12, 15 e 120 FPS também chegam ao motor de compatibilidade. As trocas de limite desse motor ficam registradas em `Compatibility/LabData/adapters.log`.

| Exemplo com a opção de intro ligada | Limite |
| --- | ---: |
| Durante o jogo | 15 FPS |
| Primeiros 15 segundos da intro | 30 FPS |
| Mapa aberto | 30 FPS |
| Ao sair do mapa | 15 FPS |

Esses valores são limites. O FPS efetivo depende do hardware e da cena.

### Modos e requisitos

Em **Settings → Adapters**, escolha **Auto**, **Native** ou **Emulated** separadamente para AVX2 e Mesh Shaders. Com ambos em Native, o Play usa o motor original do VentanIa Lab. Qualquer outra combinação usa a versão adaptada do [SandyPascal 1.0.9](https://github.com/alerthw/SandyPascal/tree/v1.0.9) de alerthw e colaboradores, diretamente pelo VentanIa.

O modo de compatibilidade tem como alvo Series S 1.0.2.1 e mantém saves e cache separados em `Compatibility/LabData`. A tradução de CPU ainda exige AVX e SSE4.2. A GPU precisa de suporte a DirectX 12, Enhanced Barriers, Shader Model 6.6 e Wave32. A emulação pode aumentar o uso de CPU e memória.

**Frame Generation:** nos testes anteriores do projeto, limitar a 15 FPS melhorou a estabilidade e a fluidez. Com 10 FPS, o Frame Generation não funcionou nos testes. Algumas artes e animações ainda usam a identidade do Vodka.

## Diferenças em relação ao Vodka

O VentanIa adiciona os limites de 10, 12 e 15 FPS e as opções de intro e mapa descritas acima. O launcher inclui a aba Adapters com explicações, o tema Arcade e a identidade visual do VentanIa. Os botões promocionais foram removidos e o botão de atualização do rodapé ficou inativo.

## Estrutura

O [patch do motor de compatibilidade](lab/sandy/ventania.patch) registra as mudanças sobre o SandyPascal 1.0.9.

- [lab/](lab/) contém as mudanças da versão 1.0.1, incluindo a interface, o controle do mapa e a integração com o motor de compatibilidade.
- Na raiz, build.py verifica os arquivos, monta as tabelas de FPS e gera os executáveis.
- launcher.cjs adapta localmente a interface compactada no launcher.
- intro.s implementa o temporizador x86-64 e a restauração do limite.
- logo.svg contém o símbolo do VentanIa. icon.ps1 gera sete tamanhos pelo WPF e icon_resource.py incorpora o ícone ao launcher e grava dist/VentanIa.ico.

## Licença

O código das modificações deste repositório é disponibilizado sob a GNU GPL v3. Consulte [LICENSE](LICENSE). Os componentes externos mantêm suas respectivas licenças. Não inclua a pasta dist, arquivos de jogo, logs pessoais ou executáveis em contribuições.

