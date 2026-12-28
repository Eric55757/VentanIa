## VentanIa Lab 1.0.0 para Windows x64

O VentanIa é uma continuação independente do Vodka 0.9.2, criado por skuza e colaboradores. A edição Lab permite escolher como o jogo usa AVX2 e Mesh Shaders diretamente no launcher.

### Novidades desde a 0.9.4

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

### Como testar

1. Baixe **VentanIa-Lab-1.0.0-win64.rar** nos anexos da release. Os arquivos “Source code” são para desenvolvimento.
2. Extraia em uma pasta nova, mantendo as subpastas. Faça backup dos saves antes de testar.
3. Abra `VentanIa Launcher.exe`. Confira em **Launcher** se o motor selecionado é o `ventania.exe` da pasta extraída, especialmente se houver uma instalação anterior. Configure a pasta do jogo separadamente.
4. Escolha os modos em **Settings → Adapters** e clique em **Play**.

**Estado dos testes.** A seleção das nove combinações foi testada em simulação. O log confirmou a ativação da emulação de Mesh Shaders em uma RTX 3070. Falta validar as combinações em jogo no hardware antigo. A versão é experimental.

Créditos ao projeto Vodka, às equipes de LARP, VIctory, XCL e Darner, ao SandyPascal e aos demais colaboradores identificados nos arquivos de licença. Projeto independente, sem vínculo com a Rockstar Games ou a Take-Two Interactive.
