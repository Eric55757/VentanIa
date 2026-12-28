# Motor de compatibilidade do VentanIa 1.0.1

O arquivo `ventania.patch` aplica as mudanças sobre [SandyPascal v1.0.9](https://github.com/alerthw/SandyPascal/tree/d4aa9ac5fabbcebd3830e9277661603394cba260), commit `d4aa9ac5fabbcebd3830e9277661603394cba260`. Preserve as licenças desse projeto e dos componentes de terceiros.

A partir da raiz dessa revisão, use `git apply --check` e `git apply` com o caminho do patch. O perfil usado é Rust 1.100.1 para x86_64-pc-windows-gnu, MinGW-w64 GCC 16.2 e LLVM-MinGW 20261215 UCRT x64. Defina CXX e LAB_CLANG com o caminho do clang++.exe do LLVM-MinGW, CXXSTDLIB com c++ e LAB_PACKAGED_SHADERS com 1 para reutilizar shader-replace do pacote 1.0.9. Mantenha a pasta launcher/assets da mesma revisão disponível durante a compilação.

No diretório runtime, use `cargo build --locked --release -p larp --bin vodka` com RUSTFLAGS igual a `-C target-cpu=sandybridge -C target-feature=-pclmulqdq`, CARGO_PROFILE_RELEASE_LTO igual a off, CARGO_PROFILE_RELEASE_CODEGEN_UNITS igual a 8 e VODKA_BUILD_ID igual a SandyPascal-1.0.9-VentanIa-Lab-1.0.1. A distribuição remove símbolos de depuração e anonimiza caminhos locais de compilação. libc++.dll e libunwind.dll vêm do LLVM-MinGW com a licença LLVM incluída.

O comando `vodka.exe lab-check` imprime a biblioteca D3D12 selecionada. Com VENTANIA_FPS igual a 15 e VENTANIA_INTRO igual a 1, também simula o áudio e o mapa e imprime os limites 15, 30, 15, 30 e 15. O diagnóstico não abre o jogo.
