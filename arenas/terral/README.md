# Terral Beach Tennis — material para post e banner

Arquivos copiados do Storage de produção do Smatch (versão grande das fotos).

| Arquivo | Tamanho |
|---|---|
| logo.jpg | 512 × 512 |
| foto-1.jpg | 852 × 1280 (vertical) |
| foto-2.jpg | 852 × 1280 (vertical) |
| foto-3.jpg | 1280 × 852 (horizontal) |

## Banner do topo da Home (home_top)

- O app mostra o banner na proporção **7:2** (largura 3,5× a altura), cortando o
  que sobrar pelo centro (`object-cover`). Não há recorte nem regra de tamanho no
  envio pelo admin: o corte acontece só na tela.
- Tamanho sugerido: **1400 × 400** ou **2100 × 600**. Deixe texto e logo longe das
  bordas de cima e de baixo.
- Referências que já rodam na Home: Ceret 1600 × 457 (7:2, sem corte) e
  BZ 2172 × 724 (3:1, perde ~7% em cima e ~7% embaixo).
