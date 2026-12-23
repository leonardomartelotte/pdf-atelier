# Publicar o PDF Atelier na loja do Ubuntu (Snap Store)

Textos prontos para a ficha: [store/listing.md](store/listing.md).

## 1. Links do GitHub

Já preenchidos com `leonardomartelotte`.

## 2. Crie o repositório no GitHub

Crie um repositório **público e vazio** chamado `pdf-atelier` em https://github.com/new e envie o projeto (o commit inicial já está feito):

```bash
git remote add origin https://github.com/leonardomartelotte/pdf-atelier.git && git push -u origin main
```

## 3. Crie a conta e registre o nome

1. Entre em https://snapcraft.io com uma conta Ubuntu One e aceite o contrato de desenvolvedor.
2. Em https://snapcraft.io/register-snap registre `pdf-atelier`.
   Se o nome já existir, escolha outro e troque a linha `name:` do `snap/snapcraft.yaml`
   e o `pdf-atelier:removable-media` da descrição.

## 4. Compile e envie

Cada push na `main` roda `.github/workflows/snap.yml`: compila para amd64 e arm64, instala o snap, testa as
ferramentas, o editor (Escrever no PDF) e o Organizar páginas com o isolamento ativo e envia ao canal **edge**. O envio usa o segredo `STORE_LOGIN` do
repositório, gerado com `snapcraft export-login` (a credencial expira; gere outra se o envio falhar por login).

O nome novo passa por revisão manual da loja (até 30 dias). Até lá o snap fica privado.

Alternativa, em um Ubuntu:

```bash
sudo snap install lxd && sudo lxd init --auto && sudo snap install snapcraft --classic
```
```bash
snapcraft pack && snapcraft login && snapcraft upload --release=edge pdf-atelier_1.2.0_amd64.snap
```

## 5. Teste em um Ubuntu de verdade (obrigatório antes do stable)

Pode ser um PC ou uma máquina virtual com Ubuntu Desktop 24.04 (no Mac: UTM).

```bash
sudo snap install pdf-atelier --edge
```

- [ ] O app abre pelo menu, com o ícone correto
- [ ] "Escolher arquivos" e arrastar e soltar funcionam com arquivos da pasta pessoal
- [ ] Comprimir (Equilibrada e Personalizada) reduz o arquivo
- [ ] PDF em imagens e Imagens em PDF
- [ ] Escrever no PDF: preencher um campo, escrever na página, adicionar uma imagem, desenhar uma assinatura, desfazer e salvar
- [ ] Organizar páginas: arrastar, girar, apagar, inserir outro PDF e salvar
- [ ] Reconhecer texto em um PDF escaneado; Numerar páginas; Marca d'água
- [ ] Proteger e depois Desbloquear
- [ ] Escolher uma pasta de destino e salvar nela
- [ ] Em inglês: `PDF_ATELIER_LANG=en snap run pdf-atelier`

Se não abrir, veja a mensagem com `snap run pdf-atelier` e os bloqueios com `journalctl -b | grep DENIED | grep pdf-atelier`.

## 6. Preencha a ficha

Na aba **Listing**, envie o ícone e as capturas, escolha as categorias e confira os textos com `store/listing.md`.

## 7. Publique

Na aba **Releases**, promova a revisão testada (de amd64 e de arm64) de `edge` para `stable`.
O app aparece no App Center do Ubuntu e em https://snapcraft.io/pdf-atelier.

As permissões usadas são comuns e o envio costuma ser aprovado automaticamente. Se cair em revisão manual,
o painel informa o motivo.

## Atualizações

Aumente `version:` no `snap/snapcraft.yaml`, `VERSION` no `pdf_atelier.py` e acrescente a versão no
`data/io.github.pdfatelier.metainfo.xml`. Faça push, teste no `edge` e promova para `stable`.
