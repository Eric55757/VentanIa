<p align="center"><img src="logo.svg" width="96" alt="Símbolo do VentanIa"></p>

# VentanIa 0.9.4

**Continuação independente do Vodka.** O VentanIa mantém modificações comunitárias para a versão Windows x64 do Vodka 0.9.2. A numeração 0.9.4 identifica esta edição local. Os créditos pelo projeto original pertencem à equipe do Vodka.

Este repositório contém o código das modificações e o gerador local. O código-fonte original do Vodka, executáveis, DLLs e arquivos de jogo ficam fora do repositório. A compilação requer cópias locais compatíveis.

## Recursos

- Limites de 10, 12, 15, 20, 30, 40, 60 e 120 FPS, além de Auto.
- Com um limite numérico, a opção de intro usa o início da decodificação de áudio como sinal para aplicar 30 FPS por 15 segundos. Depois restaura o limite escolhido. O áudio pode começar antes da cena.
- O limite permanece o mesmo nos menus e no mapa. A geração de quadros continua sob controle do Vodka.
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
4. Abra VentanIa.exe. Confira se o caminho do motor aponta para o vodka.exe da cópia. O nome do motor, as pastas de configuração e algumas referências visuais internas ao Vodka foram mantidos por compatibilidade.

Para testar, escolha 15 FPS e ative a intro. Verifique no F9 a mudança para 30 e o retorno a 15. Repita com a opção desativada. A identificação de quadros gerados depende do contador usado.

## Estrutura

- build.py verifica os arquivos, monta as tabelas de FPS e gera os executáveis.
- launcher.cjs adapta localmente a interface compactada no launcher.
- intro.s implementa o temporizador x86-64 e a restauração do limite.
- logo.svg contém o símbolo do VentanIa. icon.ps1 gera sete tamanhos pelo WPF e icon_resource.py incorpora o ícone ao launcher e grava dist/VentanIa.ico.

## Licença

O código das modificações deste repositório é disponibilizado sob a GNU GPL v3. Consulte [LICENSE](LICENSE). Os componentes externos mantêm suas respectivas licenças. Não inclua a pasta dist, arquivos de jogo, logs pessoais ou executáveis em contribuições.

