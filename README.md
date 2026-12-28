<p align="center"><img src="logo.svg" width="96" alt="Símbolo do VentanIa"></p>

# VentanIa Lab 1.0.0

**Continuação independente do Vodka.** O VentanIa mantém modificações comunitárias para a versão Windows x64 do Vodka 0.9.2. A numeração do VentanIa é independente. O VODKA original foi criado por **skuza**.

[Baixar a pré-release para Windows x64](https://github.com/Eric55757/VentanIa/releases/tag/v1.0.0-lab) · [Novidades, requisitos e modos de compatibilidade](RELEASE-1.0.0.md)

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

## Novidades desde a 0.9.4

- **Settings → Adapters** traz dois seletores independentes com Auto, Native e Emulated. O painel lateral explica o impacto de cada recurso. As escolhas ficam salvas para a próxima partida.
- **Play** inicia o motor adequado sem abrir um segundo launcher. A integração de compatibilidade usa o [SandyPascal 1.0.9](https://github.com/alerthw/SandyPascal/tree/v1.0.9), de alerthw e colaboradores.
- **Arcade** adiciona fundo pontilhado, cartões com bordas marcadas e detalhes em violeta. Os temas anteriores continuam disponíveis. Em telas largas, a navegação fica na lateral.
- O launcher, o título da janela e o overlay nativo usam a identidade VentanIa. O motor principal agora se chama `ventania.exe`.
- No motor nativo, abrir o mapa eleva limites inferiores a 30 FPS para 30. Ao fechar, o limite escolhido volta. O ajuste não se aplica aos demais menus nem ao modo foto.

### O que muda em relação ao Vodka original

Além dos recursos acima, o VentanIa oferece limites de **10, 12 e 15 FPS**, preserva Auto e os limites de 20, 30, 40, 60 e 120 FPS. Com um limite numérico, a opção de intro aplica 30 FPS por 15 segundos a partir do início da decodificação do áudio e depois restaura o limite. Os botões promocionais foram removidos e o botão de atualização do rodapé ficou inativo.

### Qual modo escolher?

| AVX2 e Mesh Shaders | Comportamento ao jogar |
| --- | --- |
| Ambos em Native | Usa o motor VentanIa com os limites extras e os ajustes da intro e do mapa. |
| Qualquer opção em Auto ou Emulated | Usa o motor de compatibilidade para Series S 1.0.2.1. Auto detecta o suporte ao recurso correspondente. Emulated força a alternativa de compatibilidade. |

O modo de compatibilidade usa saves e cache separados em `Compatibility/LabData`. Não inclui os ajustes da intro e do mapa. Limites menores que 20 FPS e 120 FPS voltam ao padrão do motor. A tradução de CPU ainda requer AVX e SSE4.2. A GPU precisa de driver DirectX 12 com Enhanced Barriers, Shader Model 6.6 e Wave32. A emulação pode aumentar o tempo de quadro e o consumo de memória.

## Estrutura

- [lab/](lab/) contém as mudanças da versão 1.0.0, incluindo a interface, o controle do mapa e a integração com o motor de compatibilidade.
- Na raiz, build.py verifica os arquivos, monta as tabelas de FPS e gera os executáveis.
- launcher.cjs adapta localmente a interface compactada no launcher.
- intro.s implementa o temporizador x86-64 e a restauração do limite.
- logo.svg contém o símbolo do VentanIa. icon.ps1 gera sete tamanhos pelo WPF e icon_resource.py incorpora o ícone ao launcher e grava dist/VentanIa.ico.

## Licença

O código das modificações deste repositório é disponibilizado sob a GNU GPL v3. Consulte [LICENSE](LICENSE). Os componentes externos mantêm suas respectivas licenças. Não inclua a pasta dist, arquivos de jogo, logs pessoais ou executáveis em contribuições.

