# ps5-14xx-payloads-hub
# 🎮 PS5 14.xx Payloads Hub & Setup Manager (FW 14.00 – 14.42)

<p align="center">
  <a href="#-português-br">🇧🇷 Português (Brasil)</a> •
  <a href="#-english">🇺🇸 English</a>
</p>

---

## 🇧🇷 Português (BR)

Repositório centralizado de ferramentas, payloads, homebrews e mapa de portas de rede para **PS5 nos firmwares 14.00 a 14.42** (exploit **ElNino**).

Este projeto alimenta automaticamente o gerenciador desktop **`ps5_manager.py`** através do arquivo [`repos.json`](./repos.json) para verificar novas *releases* diretamente pela API oficial do GitHub.

### 🔰 Guia Passo a Passo (Para Iniciantes)

Não precisa entender de programação para usar este projeto. Siga apenas os 3 passos abaixo no seu computador Windows:

#### Passo 1: Baixar os arquivos para o seu PC
1. No topo desta página no GitHub, clique no botão verde **`<> Code`** e depois em **`Download ZIP`**.
2. Extraia a pasta baixada para a sua Área de Trabalho (clique com o botão direito no arquivo `.zip` > **Extrair Tudo**).

#### Passo 2: Instalar o Python (Apenas na primeira vez)
O programa precisa do Python instalado no Windows para abrir a janela:
1. Acesse [python.org/downloads](https://python.org) e clique no botão amarelo **Download Python**.
2. Abra o instalador baixado.
3. **⚠️ MUITO IMPORTANTE:** Antes de clicar em *Install Now*, marque a caixinha lá embaixo chamada **`Add python.exe to PATH`**.
4. Clique em **Install Now**, espere terminar e feche o instalador.

#### Passo 3: Abrir o Gerenciador do PS5
1. Abra a pasta que você extraiu no Passo 1.
2. Dê dois cliques no arquivo **`Iniciar_PS5_Manager.bat`**.
3. Uma janela escura moderna vai abrir na tela:
   * **Colocar o IP do PS5:** Olhe o endereço de IP nas configurações de rede do seu PS5 (ex: `192.168.1.105`), digite na caixa **IP PS5** no canto superior direito e clique em **Escanear**.
   * **Ver quais ferramentas estão ligadas:** As pílulas verdes (**ONLINE**) mostram o que já está rodando no console; as vermelhas (**FECHADA**) mostram o que está desligado.
   * **Enviar um arquivo para o PS5:** Clique em **Enviar Payload** no menu da esquerda, escolha o arquivo `.elf` ou `.bin` no seu PC e clique em **Enviar para o PS5**.
   * **Ver se há atualizações:** Clique em **Repositórios & GitHub** no menu da esquerda e aperte **Checar Releases GitHub**. Dê **dois cliques** em qualquer item da tabela para abrir a página de download no navegador.

---

### 🚀 Ordem Segura de Execução (Autoload no PLDMGR)

Para evitar *kernel panics* (como `SYSTEM_XO_VIOLATION` nos firmwares 14.x) e conflitos entre HENs, configure a fila do **PS5 Payload Manager** (`http://<IP-DO-PS5>:8084`) exatamente nesta ordem:

| Ordem | Payload / Serviço | Delay Recomendado | Função |
| :--- | :--- | :--- | :--- |
| **1º** | **nanoDNS** | `5s` | Bloqueia domínios da Sony (`127.0.0.1`) e libera GitHub/rede local. |
| **2º** | **kstuff ng fastrace** | `30s – 40s` | Aplica patches de kernel e suporte a fPKG (aguarde concluir). |
| **3º** | **ShadowMountPlus** | `5s` | Monta pastas e imagens `.exfat` em `/data/homebrew/`. |
| **4º** | **nexHEN** *(ou AniketosHEN)* | `5s` | Ativa o ambiente HEN *(nunca rode dois HENs simultaneamente)*. |
| **5º** | **PS5Upload / ftpsrv** | — | Serviços de transferência de arquivos (carregue apenas o que for usar). |

---

### 🔌 Mapa de Portas de Rede Local

| Porta | Protocolo | Serviço / Ferramenta | Observação |
| :--- | :--- | :--- | :--- |
| **`53`** | UDP/TCP | **nanoDNS** | DNS local (`127.0.0.1`) configurado nas opções de rede do PS5. |
| **`1923`** | HTTP | **BlackBox (v2.1.8)** | Painel web (funciona apenas com o app aberto na TV). |
| **`2121`** | TCP | **ftpsrv / zftpd** | Servidor FTP anônimo para FileZilla / WinSCP. |
| **`2812`** | TCP | **ps5debug-NG** | Conexão principal de depuração para trainers de PC. |
| **`2813`** | TCP | **ps5debug-NG** | Canal de notificações e logs na tela do console. |
| **`8081`** | HTTP | **ps5-app-dumper** | Painel web para extração (*dump*) de mídia original. |
| **`8084`** | HTTP | **PS5 Payload Manager** | Painel web (`PLDMGR`) para gerenciar fontes `.json` e Autoload. |
| **`8130`** | HTTP | **PS5 Download Manager** | Painel web de downloads direto no console. |
| **`9020`** | TCP | **BinLoader / WebKit** | Porta inicial do exploit para injetar payloads. |
| **`9021`** | TCP | **elfldr / PS5Upload Helper** | Loader persistente para envio de payloads `.elf`/`.bin` pela rede. |
| **`9024`** | TCP | **Save Garage JB-PS5** | Gerenciamento e edição de saves via PC ou Android. |
| **`9025`** | TCP | **klog** | Monitoramento do log do kernel em tempo real. |
| **`9120`** | TCP | **PS5Upload (Controle)** | Canal de comandos do cliente PS5Upload. |
| **`19113`** | TCP | **PS5Upload (Dados)** | Canal de transferência rápida de pastas, `.pkg` e `.zip`. |

---

## 🇺🇸 English

Centralized hub of tools, payloads, homebrews, and network port maps for **PS5 on firmwares 14.00 through 14.42** (**ElNino** exploit).

This repository automatically feeds the **`ps5_manager.py`** desktop tool via [`repos.json`](./repos.json) to check for the latest releases directly from the official GitHub API.

### 🔰 Step-by-Step Guide (For Beginners)

No coding knowledge is required to use this tool. Just follow these 3 simple steps on your Windows PC:

#### Step 1: Download the files to your PC
1. At the top of this GitHub page, click the green **`<> Code`** button and select **`Download ZIP`**.
2. Extract the downloaded folder to your Desktop (right-click the `.zip` file > **Extract All**).

#### Step 2: Install Python (First time only)
The desktop manager requires Python installed on Windows to open its interface:
1. Go to [python.org/downloads](https://python.org) and click the yellow **Download Python** button.
2. Run the downloaded installer.
3. **⚠️ VERY IMPORTANT:** Before clicking *Install Now*, check the box at the bottom labeled **`Add python.exe to PATH`**.
4. Click **Install Now**, wait for the setup to finish, and close the installer.

#### Step 3: Launch the PS5 Manager
1. Open the folder you extracted in Step 1.
2. Double-click the **`Iniciar_PS5_Manager.bat`** file.
3. A modern dark window will open:
   * **Set your PS5 IP:** Check your console's IP address in the PS5 Network Settings (e.g., `192.168.1.105`), type it into the **IP PS5** box at the top right, and click **Escanear** (Scan).
   * **Check active services:** Green pills (**ONLINE**) indicate active services on your PS5; red pills (**FECHADA** / Closed) indicate inactive ports.
   * **Send a payload to PS5:** Click **Enviar Payload** in the left sidebar, pick your `.elf` or `.bin` file on your PC, and click **Enviar para o PS5**.
   * **Check for updates:** Click **Repositórios & GitHub** in the left sidebar and press **Checar Releases GitHub**. **Double-click** any row in the table to open its GitHub Releases page in your browser.

---

### 🚀 Safe Execution Order (PLDMGR Autoload)

To prevent kernel panics (such as `SYSTEM_XO_VIOLATION` on 14.x firmwares) and HEN conflicts, set up your **PS5 Payload Manager** (`http://<PS5-IP>:8084`) autoload queue in this exact order:

| Order | Payload / Service | Recommended Delay | Purpose |
| :--- | :--- | :--- | :--- |
| **1st** | **nanoDNS** | `5s` | Blocks Sony domains (`127.0.0.1`) while keeping GitHub/LAN accessible. |
| **2nd** | **kstuff ng fastrace** | `30s – 40s` | Applies kernel patches and fPKG support (allow time to finish). |
| **3rd** | **ShadowMountPlus** | `5s` | Mounts game folders and `.exfat` images in `/data/homebrew/`. |
| **4th** | **nexHEN** *(or AniketosHEN)* | `5s` | Enables the HEN environment *(never run two HENs at the same time)*. |
| **5th** | **PS5Upload / ftpsrv** | — | File transfer servers (only autoload the one you actively use). |

---

### 🔌 Local Network Port Map

| Port | Protocol | Service / Tool | Notes |
| :--- | :--- | :--- | :--- |
| **`53`** | UDP/TCP | **nanoDNS** | Local DNS (`127.0.0.1`) configured in PS5 network settings. |
| **`1923`** | HTTP | **BlackBox (v2.1.8)** | Web UI (only reachable while the app is open on TV). |
| **`2121`** | TCP | **ftpsrv / zftpd** | Anonymous FTP server for FileZilla / WinSCP. |
| **`2812`** | TCP | **ps5debug-NG** | Main debugging port for PC trainers. |
| **`2813`** | TCP | **ps5debug-NG** | On-screen notification and log channel. |
| **`8081`** | HTTP | **ps5-app-dumper** | Web UI for dumping retail disc/digital games. |
| **`8084`** | HTTP | **PS5 Payload Manager** | Web dashboard (`PLDMGR`) for `.json` sources and Autoload. |
| **`8130`** | HTTP | **PS5 Download Manager** | Web UI for direct console download queues. |
| **`9020`** | TCP | **BinLoader / WebKit** | Initial exploit entry port for payload injection. |
| **`9021`** | TCP | **elfldr / PS5Upload Helper** | Persistent ELF loader for `.elf`/`.bin` network injection. |
| **`9024`** | TCP | **Save Garage JB-PS5** | Save-game manager and editor over LAN. |
| **`9025`** | TCP | **klog** | Real-time kernel log output over TCP. |
| **`9120`** | TCP | **PS5Upload (Control)** | Command channel for the PS5Upload client. |
| **`19113`** | TCP | **PS5Upload (Data)** | High-speed transfer channel for folders, `.pkg`, and `.zip`. |

---

## 📦 Tracked Official Repositories (`repos.json`)

* **Exploit & Loaders:** [Edigax/ps5-14xx-host](https://github.com) • [ps5-payload-dev/elfldr](https://github.com) • [shahrilnet/ps5-payload-manager](https://github.com)
* **Autoload & Core:** [drakmor/nanoDNS](https://github.com) • [ps5-payload-dev/offact](https://github.com) • [drakmor/shadowMountPlus](https://github.com) • [ReSo72/nexHEN](https://github.com) • [ItsJokerZz/nexHEN](https://github.com)
• Transfer & Dump: phantomptr/ps5upload • ps5-payload-dev/ftpsrv • ps5-payload-dev/zftpd • EchoStretch/ps5-app-dumper • quer3q/ps5-dump-forge
• Debug, Saves & System: Pharaoh2k/ps5debug-NG • n0llptr/Save-Garage-JB-PS5 • astrelsky/ps5-fan-control • ps5-payload-dev/klog • ps5-payload-dev/shsrv
• Homebrew Apps & Media: DrYenyen/BlackBox-PS5 • astrelsky/ps5-download-manager • Yahballon/JB_STORE • mihawk-99/PS5_Mariachii • ps5-payload-dev/RetroArch • sainsaji/EVO-PLAYER-PS5 • 02dnot/Jelly5 • ramalhoboss/BrowserPS5 • kvaps/ProsperoWeb • ps5xploit/WBrowser

