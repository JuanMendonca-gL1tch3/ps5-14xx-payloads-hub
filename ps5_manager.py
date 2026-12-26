import socket
import os
import urllib.request
import json
import threading
import webbrowser
import urllib.error
from concurrent.futures import ThreadPoolExecutor
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# ==========================================
# SETUP CONFIGURATION (Edit your PS5 IP & Raw URL)
# ==========================================
PS5_IP_PADRAO = "192.168.1.100"
URL_MEU_REPOS_JSON = "https://raw." + "githubusercontent.com/JuanMendonca-gL1tch3/ps5-14xx-payloads-hub/refs/heads/main/repos.json"

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_CONFIG = os.path.join(PASTA, "config.json")
ARQ_REPOS = os.path.join(PASTA, "repos.json")
PASTA_PAYLOADS = os.path.join(PASTA, "payloads")


def ler_json(caminho, padrao):
    try:
        with open(caminho, encoding="utf-8-sig") as f:
            return json.load(f)
    except (OSError, ValueError):
        return padrao


def salvar_json(caminho, dados):
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    except OSError:
        pass  # pasta somente leitura: segue sem salvar


def github_api(caminho):
    headers = {"User-Agent": "PS5-Manager-UI", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")  # opcional: aumenta o limite da API
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request("https://api.github.com/repos/" + caminho, headers=headers)
    with urllib.request.urlopen(req, timeout=8) as resp:
        return json.load(resp)


PORTAS_SETUP = [
    (8084, "PS5 Payload Manager (PLDMGR)", "http://{ip}:8084"),
    (9021, "ELF Loader / PS5Upload Helper", None),
    (9120, "PS5Upload (Control)", None),
    (19113, "PS5Upload (Data Transfer)", None),
    (2121, "FTP Server (ftpsrv / zftpd)", None),
    (2812, "ps5debug-NG (Cheats / Trainers)", None),
    (1923, "BlackBox v2.1.8 (TV App)", "http://{ip}:1923"),
    (8081, "ps5-app-dumper (TV App)", "http://{ip}:8081"),
    (9024, "Save Garage JB-PS5", None),
]

REPOS_PADRAO = [
    {"nome": "Offline Host 14.xx", "repo": "Edigax/ps5-14xx-host", "categoria": "01. Base Exploit"},
    {"nome": "elfldr (Persistent Loader)", "repo": "ps5-payload-dev/elfldr", "categoria": "01. Base Exploit"},
    {"nome": "PS5 Payload Manager", "repo": "shahrilnet/ps5-payload-manager", "categoria": "01. Base Exploit"},
    {"nome": "1st nanoDNS (Sony Block)", "repo": "drakmor/nanoDNS", "categoria": "02. PS5 Autoload"},
    {"nome": "2nd OffAct (Offline Act)", "repo": "ps5-payload-dev/offact", "categoria": "02. PS5 Autoload"},
    {"nome": "3rd PS5Upload (Transfer)", "repo": "phantomptr/ps5upload", "categoria": "02. PS5 Autoload"},
    {"nome": "4th ftpsrv (FTP Server)", "repo": "ps5-payload-dev/ftpsrv", "categoria": "02. PS5 Autoload"},
    {"nome": "5th ShadowMountPlus", "repo": "drakmor/shadowMountPlus", "categoria": "02. PS5 Autoload"},
    {"nome": "6th nexHEN (XOM Fix 14.x)", "repo": "ReSo72/nexHEN", "categoria": "02. PS5 Autoload"},
    {"nome": "ps5debug-NG (Cheats)", "repo": "Pharaoh2k/ps5debug-NG", "categoria": "03. On-Demand"},
    {"nome": "Save Garage JB-PS5", "repo": "n0llptr/Save-Garage-JB-PS5", "categoria": "03. On-Demand"},
    {"nome": "BlackBox PS5", "repo": "DrYenyen/BlackBox-PS5", "categoria": "04. Homebrew App"},
    {"nome": "PS5 Mariachii (NX2)", "repo": "mihawk-99/PS5_Mariachii", "categoria": "04. Homebrew App"},
    {"nome": "EVO Media Player", "repo": "sainsaji/EVO-PLAYER-PS5", "categoria": "04. Homebrew App"},
    {"nome": "Jelly5", "repo": "02dnot/Jelly5", "categoria": "04. Homebrew App"},
]

BG_MAIN = "#090d16"
BG_SIDEBAR = "#0e1422"
BG_CARD = "#131b2e"
BG_CARD_HOVER = "#19243d"
ACCENT_BLUE = "#0072ce"
ACCENT_GLOW = "#2693ff"
TEXT_PRIMARY = "#f8fafc"
TEXT_MUTED = "#94a3b8"
STATUS_ONLINE = "#10b981"
STATUS_OFFLINE = "#ef4444"
BORDER_SUBTLE = "#1e293b"

def desenhar_retangulo_arredondado(canvas, x1, y1, x2, y2, raio=16, **kwargs):
    pontos = [
        x1 + raio, y1, x1 + raio, y1, x2 - raio, y1, x2 - raio, y1,
        x2, y1, x2, y1 + raio, x2, y1 + raio, x2, y2 - raio,
        x2, y2 - raio, x2, y2, x2 - raio, y2, x2 - raio, y2,
        x1 + raio, y2, x1 + raio, y2, x1, y2, x1, y2 - raio,
        x1, y2 - raio, x1, y1 + raio, x1, y1 + raio, x1, y1,
    ]
    return canvas.create_polygon(pontos, smooth=True, **kwargs)


class PillButton(tk.Canvas):
    def __init__(self, parent, text, command, width=150, height=36, bg_color=ACCENT_BLUE, hover_color=ACCENT_GLOW, text_color="#ffffff", parent_bg=BG_MAIN):
        super().__init__(parent, width=width, height=height, bg=parent_bg, highlightthickness=0, cursor="hand2")
        self.command = command
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.rect = desenhar_retangulo_arredondado(
            self, 2, 2, width - 2, height - 2, raio=height // 2, fill=bg_color, outline=""
        )
        self.create_text(width // 2, height // 2, text=text, fill=text_color, font=("Segoe UI", 9, "bold"))
        self.bind("<Enter>", lambda e: self.itemconfig(self.rect, fill=self.hover_color))
        self.bind("<Leave>", lambda e: self.itemconfig(self.rect, fill=self.bg_color))
        self.bind("<Button-1>", lambda e: self.command() if self.command else None)


class RoundedCard(tk.Canvas):
    def __init__(self, parent, width=220, height=118, bg_color=BG_CARD, border_color=BORDER_SUBTLE, parent_bg=BG_MAIN, radius=18):
        super().__init__(parent, width=width, height=height, bg=parent_bg, highlightthickness=0)
        self.bg_color = bg_color
        self.border_color = border_color
        self.radius = radius
        self.inner = tk.Frame(self, bg=bg_color)
        self.janela = self.create_window(14, 12, window=self.inner, anchor="nw")
        self.bind("<Configure>", self._redesenhar)

    def _redesenhar(self, event):
        self.delete("bg_shape")
        w, h = event.width, event.height
        desenhar_retangulo_arredondado(
            self, 2, 2, w - 2, h - 2, raio=self.radius, fill=self.bg_color, outline=self.border_color, width=1, tags="bg_shape"
        )
        self.itemconfig(self.janela, width=w - 28, height=h - 24)


class PS5ManagerUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PS5 Payload & Setup Manager — FW 14.00–14.42")
        self.root.geometry("940x640")
        self.root.minsize(860, 580)
        self.root.configure(bg=BG_MAIN)

        self.ip_var = tk.StringVar(value=ler_json(ARQ_CONFIG, {}).get("ip", PS5_IP_PADRAO))
        self.arquivo_var = tk.StringVar(value="")
        self.status_bar_var = tk.StringVar(value="Ready • Set your PS5 IP above.")
        self.port_badges = {}
        self.nav_buttons = {}
        self.repos_carregados = ler_json(ARQ_REPOS, REPOS_PADRAO)

        self._configurar_estilos()
        self._construir_layout()
        self._preencher_tabela_repos(self.repos_carregados)
        self.mostrar_pagina("portas")
        self.atualizar_portas_async()

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background=BG_CARD, foreground=TEXT_PRIMARY, fieldbackground=BG_CARD,
            rowheight=32, borderwidth=0, font=("Segoe UI", 9),
        )
        style.configure(
            "Treeview.Heading", background=BG_SIDEBAR, foreground=TEXT_MUTED,
            font=("Segoe UI", 9, "bold"), borderwidth=0, padding=[8, 6],
        )
        style.map("Treeview", background=[("selected", ACCENT_BLUE)], foreground=[("selected", "#ffffff")])

    def _construir_layout(self):
        self.sidebar = tk.Frame(self.root, bg=BG_SIDEBAR, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg=BG_SIDEBAR, pady=24, padx=20)
        brand.pack(fill="x")
        tk.Label(brand, text="PS5 HUB", font=("Segoe UI", 16, "bold"), bg=BG_SIDEBAR, fg=TEXT_PRIMARY).pack(anchor="w")
        tk.Label(brand, text="FW 14.00 — 14.42", font=("Consolas", 9, "bold"), bg=BG_SIDEBAR, fg=ACCENT_GLOW).pack(anchor="w")

        nav_items = [
            ("portas", "●  Status & Ports"),
            ("payload", "▲  Send Payload"),
            ("repos", "◆  Repos & Releases"),
        ]
        for key, label in nav_items:
            btn = tk.Button(
                self.sidebar, text=label, command=lambda k=key: self.mostrar_pagina(k),
                bg=BG_SIDEBAR, fg=TEXT_MUTED, activebackground=BG_CARD, activeforeground=TEXT_PRIMARY,
                relief="flat", anchor="w", padx=22, pady=12, font=("Segoe UI", 10, "bold"), cursor="hand2",
            )
            btn.pack(fill="x", pady=2)
            self.nav_buttons[key] = btn

        tk.Label(
            self.sidebar, textvariable=self.status_bar_var, font=("Segoe UI", 8),
            bg=BG_SIDEBAR, fg=TEXT_MUTED, wraplength=185, justify="left",
        ).pack(side="bottom", anchor="w", padx=20, pady=20)

        self.main_area = tk.Frame(self.root, bg=BG_MAIN)
        self.main_area.pack(side="right", fill="both", expand=True, padx=22, pady=18)

        self._construir_topbar()

        self.pages = {
            "portas": tk.Frame(self.main_area, bg=BG_MAIN),
            "payload": tk.Frame(self.main_area, bg=BG_MAIN),
            "repos": tk.Frame(self.main_area, bg=BG_MAIN),
        }
        self._construir_pagina_portas()
        self._construir_pagina_payload()
        self._construir_pagina_repos()

    def _construir_topbar(self):
        topbar = tk.Frame(self.main_area, bg=BG_MAIN)
        topbar.pack(fill="x", pady=(0, 16))

        self.page_title_var = tk.StringVar(value="Active Ports & Services")
        tk.Label(topbar, textvariable=self.page_title_var, font=("Segoe UI", 15, "bold"), bg=BG_MAIN, fg=TEXT_PRIMARY).pack(side="left")

        ip_box = tk.Frame(topbar, bg=BG_CARD, padx=12, pady=6)
        ip_box.pack(side="right")
        tk.Label(ip_box, text="PS5 IP:", font=("Segoe UI", 8, "bold"), bg=BG_CARD, fg=TEXT_MUTED).pack(side="left", padx=(0, 6))
        tk.Entry(
            ip_box, textvariable=self.ip_var, font=("Consolas", 10, "bold"),
            bg=BG_MAIN, fg=TEXT_PRIMARY, insertbackground=TEXT_PRIMARY, relief="flat", width=15,
        ).pack(side="left", padx=(0, 10), ipady=3)
        PillButton(ip_box, "Scan Ports", self.atualizar_portas_async, width=100, height=30, parent_bg=BG_CARD).pack(side="left")
        
    def mostrar_pagina(self, key):
        titulos = {
            "portas": "Autoload Ports & Services Status",
            "payload": "Direct Payload Injection (Port 9021)",
            "repos": "Tracked GitHub Repositories & Releases",
        }
        self.page_title_var.set(titulos[key])
        for k, frame in self.pages.items():
            frame.pack_forget()
            self.nav_buttons[k].configure(bg=BG_SIDEBAR, fg=TEXT_MUTED)
        self.pages[key].pack(fill="both", expand=True)
        self.nav_buttons[key].configure(bg=BG_CARD, fg=ACCENT_GLOW)

    def _construir_pagina_portas(self):
        grid = tk.Frame(self.pages["portas"], bg=BG_MAIN)
        grid.pack(fill="both", expand=True)

        for idx, (porta, nome, url_template) in enumerate(PORTAS_SETUP):
            row, col = idx // 3, idx % 3
            grid.columnconfigure(col, weight=1)
            grid.rowconfigure(row, weight=1)

            card = RoundedCard(grid, width=210, height=130)
            card.grid(row=row, column=col, padx=7, pady=7, sticky="nsew")

            top = tk.Frame(card.inner, bg=BG_CARD)
            top.pack(fill="x")
            tk.Label(top, text=f":{porta}", font=("Consolas", 12, "bold"), bg=BG_CARD, fg=ACCENT_GLOW).pack(side="left")

            badge_canvas = tk.Canvas(top, width=82, height=22, bg=BG_CARD, highlightthickness=0)
            badge_canvas.pack(side="right")
            pill_id = desenhar_retangulo_arredondado(badge_canvas, 1, 1, 81, 21, raio=11, fill="#334155")
            text_id = badge_canvas.create_text(41, 11, text="CHECKING", fill="#ffffff", font=("Segoe UI", 7, "bold"))
            self.port_badges[porta] = (badge_canvas, pill_id, text_id)

            tk.Label(
                card.inner, text=nome, font=("Segoe UI", 9), bg=BG_CARD, fg=TEXT_PRIMARY, wraplength=185, justify="left"
            ).pack(anchor="w", pady=(8, 6))

            if url_template:
                btn_web = tk.Label(
                    card.inner, text="Open Web UI ↗", font=("Segoe UI", 8, "bold"), bg=BG_CARD, fg=ACCENT_GLOW, cursor="hand2"
                )
                btn_web.pack(anchor="w")
                btn_web.bind("<Button-1>", lambda e, u=url_template: webbrowser.open(u.format(ip=self.ip_var.get().strip())))

    def _construir_pagina_payload(self):
        card = RoundedCard(self.pages["payload"], width=640, height=250)
        card.pack(fill="x", pady=10)

        tk.Label(
            card.inner, text="Send .ELF or .BIN Payload over TCP", font=("Segoe UI", 12, "bold"), bg=BG_CARD, fg=TEXT_PRIMARY
        ).pack(anchor="w", pady=(4, 4))

        tk.Label(
            card.inner,
            text="Streams raw bytes directly to the ELF Loader / PS5Upload Helper on port 9021.\nIdeal for loading ps5debug-NG on demand or updating nexHEN-PS5.elf.",
            font=("Segoe UI", 9), bg=BG_CARD, fg=TEXT_MUTED, justify="left",
        ).pack(anchor="w", pady=(0, 18))

        row = tk.Frame(card.inner, bg=BG_CARD)
        row.pack(fill="x", pady=(0, 18))
        tk.Entry(
            row, textvariable=self.arquivo_var, font=("Consolas", 9), bg=BG_MAIN, fg=TEXT_PRIMARY, insertbackground=TEXT_PRIMARY, relief="flat"
        ).pack(side="left", fill="x", expand=True, ipady=7, padx=(0, 12))

        PillButton(row, "Browse File", self._selecionar_arquivo, width=130, height=34, bg_color=BG_CARD_HOVER, parent_bg=BG_CARD).pack(side="right")
        PillButton(card.inner, "Send to PS5 (Port 9021)", self._enviar_payload_async, width=210, height=38, parent_bg=BG_CARD).pack(anchor="w")

    def _construir_pagina_repos(self):
        bar = tk.Frame(self.pages["repos"], bg=BG_MAIN)
        bar.pack(fill="x", pady=(0, 12))
        PillButton(bar, "Sync repos.json", self._sincronizar_repos_async, width=155, height=34, bg_color=BG_CARD_HOVER).pack(side="left", padx=(0, 10))
        PillButton(bar, "Check GitHub Releases", self._checar_releases_async, width=185, height=34).pack(side="left")
        PillButton(bar, "Download Latest", self._baixar_selecionado_async, width=150, height=34).pack(side="left", padx=(10, 0))
        tk.Label(bar, text="Double-click row to open Releases", font=("Segoe UI", 8), bg=BG_MAIN, fg=TEXT_MUTED).pack(side="right")

        table_card = RoundedCard(self.pages["repos"], width=640, height=430)
        table_card.pack(fill="both", expand=True)

        cols = ("categoria", "nome", "repo", "versao", "data")
        self.tree = ttk.Treeview(table_card.inner, columns=cols, show="headings")
        self.tree.heading("categoria", text="Order / Category")
        self.tree.heading("nome", text="Tool / Payload")
        self.tree.heading("repo", text="Repository")
        self.tree.heading("versao", text="Latest Release")
        self.tree.heading("data", text="Date")

        self.tree.column("categoria", width=130, anchor="w")
        self.tree.column("nome", width=165, anchor="w")
        self.tree.column("repo", width=185, anchor="w")
        self.tree.column("versao", width=120, anchor="center")
        self.tree.column("data", width=85, anchor="center")

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Double-1>", self._abrir_repo_selecionado)
    
    def _set_status(self, texto):
        self.root.after(0, lambda: self.status_bar_var.set(texto))

    def atualizar_portas_async(self):
        ip = self.ip_var.get().strip()
        self._set_status(f"Scanning {ip}...")
        salvar_json(ARQ_CONFIG, {"ip": ip})

        def testar(item):
            porta = item[0]
            try:
                with socket.create_connection((ip, porta), timeout=0.8):
                    online = True
            except OSError:
                online = False
            self.root.after(0, self._atualizar_badge, porta, online)
            return online

        def worker():
            with ThreadPoolExecutor(len(PORTAS_SETUP)) as pool:
                ativos = sum(pool.map(testar, PORTAS_SETUP))
            self._set_status(f"Done: {ativos}/{len(PORTAS_SETUP)} ports active on {ip}.")

        threading.Thread(target=worker, daemon=True).start()

    def _atualizar_badge(self, porta, online):
        if porta in self.port_badges:
            canvas, pill_id, text_id = self.port_badges[porta]
            if online:
                canvas.itemconfig(pill_id, fill=STATUS_ONLINE)
                canvas.itemconfig(text_id, text="ONLINE")
            else:
                canvas.itemconfig(pill_id, fill=STATUS_OFFLINE)
                canvas.itemconfig(text_id, text="CLOSED")

    def _selecionar_arquivo(self):
        caminho = filedialog.askopenfilename(
            title="Select Payload (.elf or .bin)",
            filetypes=[("PS5 Payloads", "*.elf *.bin"), ("All Files", "*.*")],
        )
        if caminho:
            self.arquivo_var.set(caminho)

    def _enviar_payload_async(self):
        ip = self.ip_var.get().strip()
        caminho = self.arquivo_var.get().strip()

        if not caminho or not os.path.isfile(caminho):
            messagebox.showwarning("Invalid File", "Please select a valid .elf or .bin file.")
            return

        self._set_status(f"Sending {os.path.basename(caminho)}...")

        def worker():
            try:
                with open(caminho, "rb") as f:
                    dados = f.read()
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(5.0)
                    s.connect((ip, 9021))
                    s.sendall(dados)
                self._set_status("Payload sent successfully!")
                self.root.after(0, lambda: messagebox.showinfo("Success", "Payload injected into PS5!"))
            except OSError as e:
                erro = str(e)  # "e" deixa de existir ao sair do except
                self._set_status(f"Send failed: {erro}")
                self.root.after(0, lambda: messagebox.showerror("Connection Error", f"Could not send to port 9021:\n{erro}"))

        threading.Thread(target=worker, daemon=True).start()

    def _preencher_tabela_repos(self, lista):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for r in lista:
            self.tree.insert("", "end", values=(r["categoria"], r["nome"], r["repo"], "—", "—"))

    def _sincronizar_repos_async(self):
        if "SEU_USUARIO" in URL_MEU_REPOS_JSON:
            messagebox.showinfo(
                "Setup Pending",
                "Paste your GitHub Raw URL for repos.json into URL_MEU_REPOS_JSON at the top of the script.",
            )
            return

        self._set_status("Syncing repos.json...")

        def worker():
            try:
                req = urllib.request.Request(URL_MEU_REPOS_JSON, headers={"User-Agent": "PS5-Manager-UI"})
                with urllib.request.urlopen(req, timeout=6) as resp:
                    nova_lista = json.loads(resp.read().decode("utf-8"))
                self.repos_carregados = nova_lista
                salvar_json(ARQ_REPOS, nova_lista)
                self.root.after(0, lambda: self._preencher_tabela_repos(nova_lista))
                self._set_status(f"Synced: {len(nova_lista)} repositories.")
            except Exception as e:
                self._set_status(f"Sync error: {e}")

        threading.Thread(target=worker, daemon=True).start()

    def _checar_releases_async(self):
        self._set_status("Checking GitHub releases...")
        linhas = [(i, self.tree.set(i, "repo")) for i in self.tree.get_children()]

        def checar(linha):
            iid, repo = linha
            ok = False
            try:
                dados = github_api(repo + "/releases?per_page=1")
                ok = True
                if dados:
                    tag = dados[0]["tag_name"] + (" (Pre)" if dados[0].get("prerelease") else "")
                    data = (dados[0].get("published_at") or "")[:10]
                else:
                    tag, data = "No release", "—"
            except urllib.error.HTTPError as e:
                tag = {403: "Rate limit", 429: "Rate limit", 404: "Not found"}.get(e.code, f"HTTP {e.code}")
                data = "—"
            except (OSError, ValueError):
                tag, data = "Network error", "—"
            self.root.after(0, self._atualizar_linha, iid, tag, data)
            return ok

        def worker():
            with ThreadPoolExecutor(6) as pool:
                total = sum(pool.map(checar, linhas))
            self._set_status(f"Releases checked: {total}/{len(linhas)} OK.")

        threading.Thread(target=worker, daemon=True).start()

    def _atualizar_linha(self, iid, tag, data):
        if self.tree.exists(iid):  # a lista pode ter sido sincronizada no meio
            self.tree.set(iid, "versao", tag)
            self.tree.set(iid, "data", data)

    def _baixar_selecionado_async(self):
        selecionado = self.tree.selection()
        if not selecionado:
            self._set_status("Select a tool in the table first.")
            return
        repo = self.tree.set(selecionado[0], "repo")
        self._set_status(f"Downloading from {repo}...")

        def worker():
            try:
                releases = github_api(repo + "/releases?per_page=1")
                assets = releases[0]["assets"] if releases else []
                escolhido = next((a for ext in (".elf", ".bin", ".zip") for a in assets
                                  if a["name"].lower().endswith(ext)), None)
                if not escolhido:
                    self._set_status("No .elf/.bin/.zip in the latest release. Double-click to check.")
                    return
                pasta = os.path.join(PASTA_PAYLOADS, repo.replace("/", "_"), releases[0]["tag_name"].replace("/", "_"))
                os.makedirs(pasta, exist_ok=True)
                destino = os.path.join(pasta, os.path.basename(escolhido["name"]))
                req = urllib.request.Request(escolhido["browser_download_url"], headers={"User-Agent": "PS5-Manager-UI"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    conteudo = resp.read()
                with open(destino, "wb") as f:
                    f.write(conteudo)
                if not destino.lower().endswith(".zip"):
                    self.root.after(0, self.arquivo_var.set, destino)
                self._set_status(f"Saved: {os.path.relpath(destino, PASTA)}")
            except (OSError, ValueError, KeyError) as e:
                self._set_status(f"Download failed: {e}")

        threading.Thread(target=worker, daemon=True).start()

    def _abrir_repo_selecionado(self, event):
        selecionado = self.tree.selection()
        if selecionado:
            repo = self.tree.set(selecionado[0], "repo")
            webbrowser.open(f"https://github.com/{repo}/releases")


if __name__ == "__main__":
    root = tk.Tk()
    app = PS5ManagerUI(root)
    root.mainloop()

