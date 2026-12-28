Baixe vídeos (MP4) ou só o áudio (MP3) do YouTube e de outros sites: é só colar o link.

## Downloads

| Sistema | Arquivo |
|---|---|
| Windows 10 ou 11 | `SnapYou-Windows.exe` |
| Mac com chip Apple (M1, M2, M3, M4…), macOS 14 Sonoma ou mais novo | `SnapYou-Mac-AppleSilicon.zip` |
| Mac com processador Intel, macOS 15 Sequoia ou mais novo | `SnapYou-Mac-Intel.zip` |

Não sabe qual é o seu Mac? Clique na maçã () → **Sobre Este Mac**. Se aparecer "Chip", use o *AppleSilicon*; se aparecer "Processador" com a palavra Intel, use o *Intel*. A mesma tela mostra a versão do macOS.

Não precisa instalar nada: o ffmpeg e o Deno já vão dentro do aplicativo.

## Na primeira vez que abrir

O aplicativo não é assinado, então o sistema pede uma confirmação.

- **Windows:** se aparecer o aviso do SmartScreen, clique em **Mais informações → Executar assim mesmo**.
- **Mac:** descompacte o `.zip` e arraste o **SnapYou** para a pasta Aplicativos. Ao abrir, o Mac vai bloquear. Vá em **Ajustes do Sistema → Privacidade e Segurança**, role até o aviso do SnapYou e clique em **Abrir Mesmo Assim**. Se aparecer "está danificado", rode no Terminal:

  ```
  xattr -dr com.apple.quarantine /Applications/SnapYou.app
  ```

## Novidades na 2.1

- Corrigido: vídeos do YouTube que falhavam com "Sign in to confirm you're not a bot"
- Motor de download atualizado (yt-dlp)
- Barra de progresso sem voltar para trás em vídeos entregues em pedaços
- Os arquivos ficaram maiores porque agora levam o Deno, necessário para o YouTube

O YouTube muda com frequência. Alguns vídeos ainda podem ser bloqueados, em especial os que não permitem exibição em outros sites.

## O que veio na 2.0

- Novo nome e visual: **SnapYou**
- Cartão com miniatura, título, duração e melhor qualidade antes de baixar
- Progresso com porcentagem, velocidade, tempo restante e etapas
- Opção de baixar só o áudio (MP3)
- Agora também para Mac

Baixe apenas conteúdo que você tem direito de baixar.
