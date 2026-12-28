## VentanIa Lab 1.0.1 para Windows x64

Continuação independente do Vodka 0.9.2, criado por skuza e colaboradores. Esta versão leva os ajustes de FPS ao motor de compatibilidade e corrige o encerramento pelo launcher. Não espere ganhos gerais de desempenho.

### O que mudou desde a 1.0.0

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

### Instalação e atualização

1. Baixe **VentanIa-Lab-1.0.1-win64.rar** nos anexos e extraia em uma pasta nova. Os arquivos “Source code” são para desenvolvimento.
2. Guarde a instalação anterior e faça backup dos saves. Para continuar no modo de compatibilidade, copie a pasta `Compatibility/LabData/data` da versão anterior para a mesma posição na pasta nova, com o jogo fechado.
3. Abra `VentanIa Launcher.exe`. Em Launcher, selecione o `ventania.exe` da nova pasta e confira o caminho do jogo. Mantenha as subpastas Adapters e Compatibility junto ao launcher.
4. Escolha os modos em Adapters e clique em Play.

**Verificação desta versão:** testes de temporização e de seleção da biblioteca gráfica no executável, além de Stop Game com um processo simulado. A detecção das cenas durante uma partida completa e o desempenho em PCs antigos ainda precisam de validação.

Créditos ao Vodka, LARP, VIctory, XCL, Darner, SandyPascal e aos demais colaboradores identificados no README e nas licenças do pacote. Projeto independente da Rockstar Games e da Take-Two Interactive.
