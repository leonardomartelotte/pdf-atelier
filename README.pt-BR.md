<p align="center"><img src="store/icon-512.png" alt="" width="112"></p>

<h1 align="center">PDF Atelier</h1>

<p align="center">Uma caixa de ferramentas de PDF simples e 100% offline, para Linux.</p>

<p align="center">
<a href="https://snapcraft.io/pdf-atelier"><img src="https://img.shields.io/snapcraft/v/pdf-atelier/latest/stable?label=Snap%20Store&color=FFD60A&labelColor=000" alt="Snap Store"></a>
<a href="https://github.com/leonardomartelotte/pdf-atelier/actions/workflows/snap.yml"><img src="https://github.com/leonardomartelotte/pdf-atelier/actions/workflows/snap.yml/badge.svg?branch=main" alt="CI"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FFD60A?labelColor=000" alt="MIT"></a>
</p>

<p align="center"><a href="README.md">English</a> · <b>Português</b></p>

<p align="center"><img src="store/screenshots/pt-organize.png" alt="Organizar páginas: miniaturas de um PDF com duas páginas selecionadas" width="820"></p>

Escolha a ferramenta, solte os arquivos e clique em **Executar**. O PDF Atelier reúne 15 ferramentas em uma janela e nunca altera os originais: cada resultado é salvo como um arquivo novo.

- **Privado.** Sem conta, sem anúncios, sem rastreamento. Os arquivos são processados no seu computador, e o snap não pede acesso à rede.
- **Visual onde importa.** Mude a ordem das páginas arrastando miniaturas e escreva ou assine direto na página.
- **Bilíngue.** A interface está em português e inglês e segue o idioma do sistema.

**Conteúdo:** [Instalação](#instalação) · [Ferramentas](#ferramentas) · [Intervalos de páginas](#intervalos-de-páginas) · [Atalhos de teclado](#atalhos-de-teclado) · [Arquivos gerados](#arquivos-gerados) · [Privacidade](#privacidade) · [Desenvolvimento](#desenvolvimento) · [Licença](#licença)

## Instalação

### Snap (recomendado)

```bash
sudo snap install pdf-atelier
```

O app também está na Central de Aplicativos do Ubuntu, para amd64 e arm64. Para usar arquivos em pendrives ou discos externos, libere o acesso uma vez:

```bash
sudo snap connect pdf-atelier:removable-media
```

### Pelo código-fonte

Primeiro, clone o repositório:

```bash
git clone https://github.com/leonardomartelotte/pdf-atelier.git && cd pdf-atelier
```

| Sistema | Comando | O que faz |
|---|---|---|
| Ubuntu | `./install.sh` | Instala as dependências com o apt e adiciona o app ao menu |
| macOS | `./run-mac.sh` | Instala as dependências com o [Homebrew](https://brew.sh) e abre o app (pensado para testes rápidos) |

## Ferramentas

### Organizar páginas

Veja todas as páginas em miniaturas, como na imagem do topo. Arraste para mudar a ordem, gire, apague ou insira outro PDF depois da seleção. **Salvar seleção** exporta só as páginas selecionadas. Toda mudança pode ser desfeita.

### Escrever no PDF

<p align="center"><img src="store/screenshots/pt-write.png" alt="Escrever no PDF: formulário preenchido e assinado" width="820"></p>

Preencha campos de formulário (texto, caixas de seleção e listas), clique em qualquer lugar da página para escrever e adicione imagens. Dá para ajustar o tamanho e a cor da letra e mover, redimensionar ou apagar os itens.

### Assinar

<p align="center"><img src="store/screenshots/pt-sign.png" alt="Menu de assinaturas com uma assinatura salva e a assinatura aplicada na página" width="820"></p>

Em Escrever no PDF, o botão **Assinatura** guarda suas assinaturas para reutilizar com um clique. Desenhe com o mouse, a caneta ou o dedo, ou importe uma foto ou digitalização: o fundo de papel fica transparente.

<p align="center"><img src="store/screenshots/pt-signature-pad.png" alt="Quadro para desenhar a assinatura" width="520"></p>

> Isto coloca uma imagem da sua assinatura na página. Não é uma assinatura digital com certificado.

<table>
<tr>
<td width="50%" valign="top">

### Agrupar

<a href="store/screenshots/pt-merge.png"><img src="store/screenshots/pt-merge.png" alt="Agrupar"></a>

Une vários PDFs em um só. Use ↑ e ↓ para definir a ordem.

</td>
<td width="50%" valign="top">

### Dividir

<a href="store/screenshots/pt-split.png"><img src="store/screenshots/pt-split.png" alt="Dividir"></a>

Salva uma página por arquivo ou usa intervalos à sua escolha. Separe os arquivos com `;`.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Comprimir

<a href="store/screenshots/pt-compress.png"><img src="store/screenshots/pt-compress.png" alt="Comprimir"></a>

Três níveis prontos, ou **Personalizada** para definir a resolução das imagens, a qualidade JPEG e os tons de cinza. Também otimiza para a web e remove metadados e marcadores. Se o resultado ficar maior, nenhum arquivo é criado.

</td>
<td width="50%" valign="top">

### Extrair páginas

<a href="store/screenshots/pt-extract.png"><img src="store/screenshots/pt-extract.png" alt="Extrair páginas"></a>

Cria um PDF só com as páginas escolhidas, na ordem em que você digitar.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Remover páginas

<a href="store/screenshots/pt-delete.png"><img src="store/screenshots/pt-delete.png" alt="Remover páginas"></a>

Apaga as páginas escolhidas e mantém o resto.

</td>
<td width="50%" valign="top">

### Girar

<a href="store/screenshots/pt-rotate.png"><img src="store/screenshots/pt-rotate.png" alt="Girar"></a>

Gira todas as páginas, ou só algumas, em 90°, 180° ou 270°.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Proteger

<a href="store/screenshots/pt-protect.png"><img src="store/screenshots/pt-protect.png" alt="Proteger"></a>

Adiciona senha com criptografia AES-256. Guarde bem a senha: ela não pode ser recuperada.

</td>
<td width="50%" valign="top">

### Desbloquear

<a href="store/screenshots/pt-unlock.png"><img src="store/screenshots/pt-unlock.png" alt="Desbloquear"></a>

Remove a senha de um PDF. É preciso saber a senha atual.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### PDF em imagens

<a href="store/screenshots/pt-to-images.png"><img src="store/screenshots/pt-to-images.png" alt="PDF em imagens"></a>

Converte cada página em PNG ou JPEG, em 72, 150 ou 300 dpi.

</td>
<td width="50%" valign="top">

### Imagens em PDF

<a href="store/screenshots/pt-from-images.png"><img src="store/screenshots/pt-from-images.png" alt="Imagens em PDF"></a>

Junta imagens PNG, JPEG, WebP e BMP em um PDF, uma por página.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Numerar páginas

<a href="store/screenshots/pt-numbers.png"><img src="store/screenshots/pt-numbers.png" alt="Numerar páginas"></a>

Seis posições e três formatos (`1`, `1 / 10`, `Página 1`). Escolha o número inicial e quais páginas numerar.

</td>
<td width="50%" valign="top">

### Marca d'água

<a href="store/screenshots/pt-watermark.png"><img src="store/screenshots/pt-watermark.png" alt="Marca d'água"></a>

Escreve um texto translúcido sobre as páginas, na diagonal ou na horizontal, com a cor e a opacidade que você escolher.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Reconhecer texto (OCR)

<a href="store/screenshots/pt-ocr.png"><img src="store/screenshots/pt-ocr.png" alt="Reconhecer texto (OCR)"></a>

Deixa um PDF escaneado pesquisável, em português, inglês ou ambos, sem mudar a aparência. Páginas que já têm texto são puladas.

</td>
</tr>
</table>

## Intervalos de páginas

| Você digita | Resultado |
|---|---|
| `1-3,5` | Páginas 1, 2, 3 e 5 |
| `8-` | Da página 8 até o fim |
| `-4` | Do início até a página 4 |
| `5-1` | Páginas 5 a 1, em ordem inversa (em Extrair e Dividir) |
| `1-3;4-6;7-` | Três arquivos (em Dividir) |

## Atalhos de teclado

| Onde | Teclas | Ação |
|---|---|---|
| Organizar e Escrever | <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Desfazer |
| Organizar e Escrever | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Z</kbd> ou <kbd>Ctrl</kbd>+<kbd>Y</kbd> | Refazer |
| Organizar e Escrever | <kbd>Delete</kbd> | Apagar a seleção |
| Organizar | <kbd>Ctrl</kbd> ou <kbd>Shift</kbd> + clique | Selecionar várias páginas |
| Organizar | <kbd>Alt</kbd>+<kbd>←</kbd> / <kbd>→</kbd> | Mover as páginas selecionadas |
| Escrever | Setas | Ajustar a posição do item selecionado |
| Escrever | <kbd>Tab</kbd> / <kbd>Shift</kbd>+<kbd>Tab</kbd> | Próximo campo de texto ou anterior, ao digitar em um campo |
| Escrever | <kbd>Esc</kbd> | Terminar de digitar ou tirar a seleção |

## Arquivos gerados

Os resultados ficam ao lado do original, a menos que você escolha outra pasta no botão **Salvar ao lado do original**. O nome indica o que foi feito, como `Relatorio-compressed.pdf` ou `Relatorio-numerado.pdf`. Para usar outro, digite no campo de nome antes de executar; com vários arquivos em uma ferramenta que trata um por vez, cada um mantém o próprio nome. Se o nome já existir, o app acrescenta um número, e nada é sobrescrito.

## Privacidade

O PDF Atelier não coleta nem envia dados. As assinaturas salvas ficam no seu computador, na pasta do próprio app, e podem ser removidas a qualquer momento no menu Assinatura.

## Desenvolvimento

O app inteiro é um único arquivo Python, [`pdf_atelier.py`](pdf_atelier.py), feito com GTK 4.

| Componente | Usado para |
|---|---|
| [pypdf](https://github.com/py-pdf/pypdf) e cryptography | Ler, gravar e criptografar PDFs |
| [Ghostscript](https://ghostscript.com) | Compressão |
| [Poppler](https://poppler.freedesktop.org) | Visualização das páginas e PDF em imagens |
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | Reconhecimento de texto |
| [Pillow](https://python-pillow.org) | Imagens em PDF e assinaturas importadas |

Com as dependências instaladas, execute o app, escolhendo o idioma se quiser (`pt` ou `en`):

```bash
PDF_ATELIER_LANG=pt python3 pdf_atelier.py
```

Rode os testes, que abrem a janela e exercitam todas as ferramentas:

```bash
mkdir -p /tmp/atelier && python3 tests/smoke.py pdf_atelier.py /tmp/atelier
```

Compile o snap:

```bash
snapcraft pack
```

Cada push na `main` compila o snap para amd64 e arm64, testa com o isolamento ativo e envia ao canal `edge`. Os passos de publicação estão em [STORE.md](STORE.md).

Encontrou um problema ou tem uma ideia? [Abra uma issue](https://github.com/leonardomartelotte/pdf-atelier/issues).

## Licença

[MIT](LICENSE) © Leonardo Martelotte.

O snap inclui Ghostscript (AGPL-3.0), Poppler (GPL) e Tesseract (Apache-2.0), executados como programas separados.
