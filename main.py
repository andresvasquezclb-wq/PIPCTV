import os, sys, json, threading, time, webbrowser, re
from pathlib import Path
from datetime import datetime
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QPlainTextEdit, QSpinBox, QLineEdit, QMessageBox, QGroupBox, QSplashScreen)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QFont, QIcon, QPixmap
from flask import Flask, jsonify, send_from_directory
import feedparser

ROOT = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
RESOURCE_ROOT = Path(getattr(sys, "_MEIPASS", ROOT))
if sys.platform == "linux" and getattr(sys, "frozen", False):
    CONFIG_ROOT = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "PIPCTV"
else:
    CONFIG_ROOT = ROOT
CONFIG = CONFIG_ROOT / "config.json"
BUNDLED_CONFIG = RESOURCE_ROOT / "config.json"
if not CONFIG.exists() and BUNDLED_CONFIG.exists() and BUNDLED_CONFIG != CONFIG:
    try:
        CONFIG.parent.mkdir(parents=True, exist_ok=True)
        CONFIG.write_bytes(BUNDLED_CONFIG.read_bytes())
    except Exception:
        pass
STATE = {"items": [], "updated": None, "status": "Esperando primera actualización", "refresh_seconds": 180}
DEFAULT_FEEDS = [
    {"name": "BioBioChile", "category": "Nacional", "url": "http://feeds.feedburner.com/radiobiobio/NNeJ"},
    {"name": "Cooperativa", "category": "Nacional", "url": "https://www.cooperativa.cl/noticias/site/tax/port/all/rss____1.xml"},
    {"name": "La Tercera", "category": "Nacional", "url": "https://www.latercera.com/arcio/rss/"}
]
app = Flask(__name__, static_folder=str(RESOURCE_ROOT / "web"))

def load_config():
    if CONFIG.exists():
        try:
            cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
            if not isinstance(cfg, dict):
                cfg = {}
        except Exception:
            cfg = {}
    else:
        cfg = {}
    # En una instalación nueva no dejar el overlay vacío: cargar fuentes iniciales.
    if not cfg.get("feeds"):
        cfg["feeds"] = DEFAULT_FEEDS.copy()
        cfg.setdefault("refresh_seconds", 180)
        cfg.setdefault("max_items", 30)
        try:
            CONFIG.parent.mkdir(parents=True, exist_ok=True)
            CONFIG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
    cfg.setdefault("refresh_seconds", 180)
    cfg.setdefault("max_items", 30)
    return cfg

def save_config(cfg):
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")


def fetch_feed(url):
    """Descarga RSS/Atom o descubre el feed real desde una URL de página/directorio."""
    import requests, re
    from html.parser import HTMLParser
    headers = {"User-Agent": "TV-CAL-Noticias/1.0 (+RSS reader)", "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, text/html;q=0.9, */*;q=0.8"}
    response = requests.get(url, headers=headers, timeout=18, allow_redirects=True)
    response.raise_for_status()
    content_type = response.headers.get("Content-Type", "").lower()
    body = response.content
    parsed = feedparser.parse(body)
    if parsed.entries:
        return parsed
    # Si el usuario pegó la página de un directorio o medio, intenta descubrir su RSS.
    class FeedLinks(HTMLParser):
        def __init__(self):
            super().__init__(); self.links=[]; self.anchor=None
        def handle_starttag(self, tag, attrs):
            a=dict(attrs)
            if tag.lower()=="link" and ("rss" in a.get("type","").lower() or "atom" in a.get("type","").lower()):
                self.links.append(a.get("href",""))
            if tag.lower()=="a":
                self.anchor=(a.get("href",""), "")
        def handle_data(self, data):
            if self.anchor: self.anchor=(self.anchor[0],self.anchor[1]+" "+data)
        def handle_endtag(self, tag):
            if tag.lower()=="a" and self.anchor:
                href,label=self.anchor
                if "source feed" in label.lower() or "rss" in label.lower() or "atom" in label.lower():
                    self.links.append(href)
                self.anchor=None
    parser=FeedLinks()
    try: parser.feed(body.decode(response.encoding or "utf-8",errors="replace"))
    except Exception: pass
    from urllib.parse import urljoin
    candidates = list(parser.links)
    # Fallback para medios que publican RSS de WordPress sin declarar el enlace en el HTML.
    if response.url.rstrip("/").endswith("/"):
        candidates.extend(["feed/", "feed", "rss/", "rss.xml"])
    else:
        candidates.extend(["/feed/", "/feed", "/rss/", "/rss.xml"])
    tried = set()
    for candidate in candidates:
        if not candidate:
            continue
        target=urljoin(response.url,candidate)
        if target in tried:
            continue
        tried.add(target)
        try:
            rr=requests.get(target,headers=headers,timeout=18)
            rr.raise_for_status()
            fp=feedparser.parse(rr.content)
            if fp.entries:
                return fp
        except Exception:
            continue
    raise ValueError(f"La dirección respondió, pero no se encontró un RSS/Atom válido (tipo: {content_type or 'desconocido'}).")

def classify_story(title, summary, feed_category):
    """Clasifica el contexto de cada noticia, no solo la categoría general del RSS."""
    import re
    text = f"{title} {summary}".casefold()
    rules = [
        ("ESTADOS UNIDOS · INTERNACIONAL", "internacional", [
            r"\bestados unidos\b", r"\beeuu\b", r"\bu\.s\.\b", r"\busa\b",
            r"\btrump\b", r"\bpent[aá]gono\b", r"\bpete hegseth\b",
            r"\bwashington\b", r"\bwhite house\b", r"\bcasa blanca\b",
            r"\bcongreso estadounidense\b", r"\bsenado estadounidense\b"
        ]),
        ("ARGENTINA · INTERNACIONAL", "internacional", [
            r"\bargentina\b", r"\bbuenos aires\b", r"\bmilei\b", r"\bmalvinas\b"
        ]),
        ("HAITÍ · INTERNACIONAL", "internacional", [
            r"\bhait[ií]\b", r"\bpuerto pr[ií]ncipe\b"
        ]),
        ("EL SALVADOR · INTERNACIONAL", "internacional", [
            r"\bel salvador\b", r"\bbukele\b"
        ]),
        ("EUROPA · INTERNACIONAL", "internacional", [
            r"\buni[oó]n europea\b", r"\bbruselas\b", r"\bpar[ií]s\b",
            r"\blondres\b", r"\bberl[ií]n\b", r"\bmadrid\b", r"\broma\b",
            r"\bucrania\b", r"\brusia\b", r"\bputin\b"
        ]),
        ("MEDIO ORIENTE · INTERNACIONAL", "internacional", [
            r"\bisrael\b", r"\bgaza\b", r"\bpalestina\b", r"\bir[aá]n\b",
            r"\bl[ií]bano\b", r"\brabat\b"
        ]),
    ]
    # Título tiene prioridad: una mención incidental en el resumen no debe cambiar el rótulo.
    title_text = str(title).casefold()
    for label, scope, patterns in rules:
        if any(re.search(pat, title_text) for pat in patterns):
            return label, scope
    for label, scope, patterns in rules:
        if any(re.search(pat, text) for pat in patterns):
            return label, scope
    local_terms = [
        "calbuco", "puerto montt", "puerto varas", "osorno", "chiloe", "chiloé",
        "castro", "ancud", "quellon", "quellón", "frutillar", "llanquihue",
        "palena", "maullin", "maullín", "fresia", "los muermos", "puyehue"
    ]
    if any(term in text for term in local_terms):
        return "REGIÓN DE LOS LAGOS · REGIONAL", "regional"
    if re.search(r"los lagos|regional", str(feed_category), re.I):
        return "REGIÓN DE LOS LAGOS · REGIONAL", "regional"
    return "CHILE · NACIONAL", "national"

def refresh_news():
    cfg = load_config()
    feeds = cfg.get("feeds", [])
    collected = []
    errors = []
    for feed in feeds:
        url = feed.get("url", "").strip()
        if not url: continue
        try:
            parsed = fetch_feed(url)
            category = feed.get("category", "Nacional")
            source = feed.get("name", "Fuente")
            for entry in parsed.entries[:20]:
                title = (entry.get("title") or "").strip()
                if not title: continue
                summary = entry.get("summary", entry.get("description", ""))
                import re, html
                summary = html.unescape(re.sub(r"<[^>]+>", " ", summary))
                summary = " ".join(summary.split())
                # Keep complete sentences only. Never cut a feed description mid-word/sentence.
                sentences = re.split(r"(?<=[.!?])\s+", summary)
                complete = []
                for sentence in sentences:
                    sentence = sentence.strip()
                    if not sentence:
                        continue
                    if len(" ".join(complete + [sentence])) <= 520 or not complete:
                        complete.append(sentence)
                    else:
                        break
                    if len(" ".join(complete)) >= 320:
                        break
                summary = " ".join(complete).strip()
                # Some feeds provide fragments without punctuation; preserve the full fragment
                # rather than adding an ellipsis or chopping it arbitrarily.
                if not summary:
                    summary = " ".join(" ".join(html.unescape(re.sub(r"<[^>]+>", " ", entry.get("summary", entry.get("description", "")))).split()).split())
                display_label, scope = classify_story(title, summary, category)
                collected.append({
                    "title": title, "summary": summary or "Consulta la publicación original para más información.",
                    "source": source, "category": category,
                    "display_label": display_label, "scope": scope,
                    "published": entry.get("published", entry.get("updated", "")),
                    "link": entry.get("link", "")
                })
        except Exception as exc:
            errors.append(f"{feed.get('name', url)}: {str(exc)[:180]}")
    seen=set(); unique=[]
    for item in collected:
        key=item["title"].casefold()
        if key not in seen:
            seen.add(key); unique.append(item)
    if unique:
        # Intercalar titulares por fuente para que una sola RSS no monopolice la pantalla.
        by_source = {}
        source_order = []
        for item in unique:
            source = item.get("source", "Fuente")
            if source not in by_source:
                by_source[source] = []
                source_order.append(source)
            by_source[source].append(item)
        mixed = []
        while any(by_source.values()):
            for source in source_order:
                if by_source[source]:
                    mixed.append(by_source[source].pop(0))
        STATE["items"] = mixed[:cfg.get("max_items",30)]
        STATE["status"] = f"{len(unique)} noticias recibidas desde {len(feeds)-len(errors)} de {len(feeds)} fuentes"
        if errors: STATE["status"] += f" · errores: {'; '.join(errors[:3])}"
    elif feeds:
        STATE["status"] = "No se recibieron noticias. " + ("; ".join(errors[:4]) if errors else "Las fuentes no tienen entradas.")
    else:
        STATE["status"] = "Sin fuentes RSS configuradas. Añade fuentes en el panel."
    STATE["updated"] = datetime.now().isoformat(timespec="seconds")

@app.route("/")
def home():
    return send_from_directory(RESOURCE_ROOT / "web", "overlay.html")

@app.route("/overlay")
def overlay():
    return send_from_directory(RESOURCE_ROOT / "web", "overlay.html")

@app.route("/api/news")
def news():
    return jsonify({"items": STATE["items"], "updated": STATE["updated"], "status": STATE["status"]})

def server_thread():
    app.run(host="127.0.0.1", port=8765, debug=False, use_reloader=False, threaded=True)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PIPCTV · Control de emisión")
        self.resize(760, 720)
        cfg=load_config()
        root=QWidget(); self.setCentralWidget(root)
        layout=QVBoxLayout(root)
        title=QLabel("PIPCTV")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color:#0d2b5c")
        layout.addWidget(title)
        desc=QLabel("Sistema de noticias RSS · Salida gráfica local para OBS · Windows, macOS y Linux")
        desc.setWordWrap(True); layout.addWidget(desc)

        box=QGroupBox("Fuentes RSS")
        bl=QVBoxLayout(box)
        bl.addWidget(QLabel("Una fuente por línea: NOMBRE | CATEGORÍA | URL\nCategorías sugeridas: Los Lagos, Nacional"))
        self.sources=QPlainTextEdit()
        self.sources.setPlaceholderText("Ejemplo: Radio Bío-Bío | Nacional | https://...")
        self.sources.setPlainText("\n".join(f'{x.get("name","Fuente")} | {x.get("category","Nacional")} | {x.get("url","")}' for x in cfg.get("feeds",[])))
        self.sources.setMinimumHeight(170); bl.addWidget(self.sources)
        row=QHBoxLayout(); row.addWidget(QLabel("Actualizar cada (segundos):"))
        self.interval=QSpinBox(); self.interval.setRange(60,3600); self.interval.setValue(int(cfg.get("refresh_seconds",180)))
        row.addWidget(self.interval); row.addStretch(); bl.addLayout(row)
        layout.addWidget(box)

        self.status=QLabel("Iniciando…"); self.status.setWordWrap(True)
        layout.addWidget(self.status)
        url=QLabel("OBS Browser Source:  http://127.0.0.1:8765/overlay")
        url.setTextInteractionFlags(Qt.TextSelectableByMouse)
        url.setStyleSheet("font-weight:bold;color:#b51d2a")
        layout.addWidget(url)

        buttons=QHBoxLayout()
        save=QPushButton("Guardar configuración"); save.clicked.connect(self.save)
        refresh=QPushButton("Actualizar noticias ahora"); refresh.clicked.connect(self.refresh)
        openb=QPushButton("Abrir vista de emisión"); openb.clicked.connect(lambda: webbrowser.open("http://127.0.0.1:8765/overlay"))
        buttons.addWidget(save); buttons.addWidget(refresh); buttons.addWidget(openb)
        layout.addLayout(buttons)
        note=QLabel("La salida /overlay es transparente y no muestra controles. Colócala sobre tu video en OBS. Las noticias dependen de la disponibilidad y permisos de cada fuente RSS.")
        note.setWordWrap(True); note.setStyleSheet("color:#555")
        layout.addWidget(note)

        self.timer=QTimer(self); self.timer.timeout.connect(self.refresh); self.timer.start(1000)
        self.last_refresh=0
        self.refresh()
        QTimer.singleShot(1500, self.refresh)
        self.poll=QTimer(self); self.poll.timeout.connect(self.update_status); self.poll.start(1500)

    def save(self):
        feeds=[]
        for line in self.sources.toPlainText().splitlines():
            line=line.strip()
            if not line or line.startswith("#"): continue
            parts=[p.strip() for p in line.split("|",2)]
            if len(parts)==1 and parts[0].startswith(("http://","https://")):
                url=parts[0]
                host=url.lower()
                if "biobiochile" in host or "radiobiobio" in host:
                    name,category="BioBioChile","Nacional"
                elif "cooperativa" in host:
                    name,category="Cooperativa","Nacional"
                elif "latercera" in host:
                    name,category="La Tercera","Nacional"
                elif "eha.cl" in host:
                    name,category="El Heraldo Austral","Los Lagos"
                elif "puertomontt" in host or "soychile" in host:
                    name,category="Medio regional","Los Lagos"
                else:
                    name,category="Fuente RSS","Nacional"
                feeds.append({"name":name,"category":category,"url":url})
            elif len(parts)==3 and parts[2].startswith(("http://","https://")):
                feeds.append({"name":parts[0] or "Fuente","category":parts[1] or "Nacional","url":parts[2]})
            else:
                self.status.setText("Línea ignorada: usa una URL http(s) o NOMBRE | CATEGORÍA | URL.")
        save_config({"feeds":feeds,"refresh_seconds":self.interval.value(),"max_items":30})
        STATE["refresh_seconds"]=self.interval.value()
        self.status.setText(f"Configuración guardada: {len(feeds)} fuente(s). Iniciando actualización…")
        self.last_refresh=0
        self.refresh()

    def refresh(self):
        now=time.time()
        cfg=load_config()
        interval=int(cfg.get("refresh_seconds",180))
        if now-self.last_refresh < interval and self.last_refresh != 0:
            return
        self.last_refresh=now
        threading.Thread(target=refresh_news,daemon=True).start()
        self.status.setText("Consultando fuentes RSS…")

    def update_status(self):
        self.status.setText(f"Estado: {STATE['status']}  |  Última actualización: {STATE['updated'] or 'pendiente'}")

if __name__=="__main__":
    appqt=QApplication(sys.argv)
    appqt.setApplicationName("PIPCTV")
    appqt.setOrganizationName("Comvasquez Ltda.")
    icon_path = RESOURCE_ROOT / "assets" / "PIPCTV_icon.png"
    splash_path = RESOURCE_ROOT / "assets" / "PIPCTV_splash.png"
    if icon_path.exists():
        appqt.setWindowIcon(QIcon(str(icon_path)))
    threading.Thread(target=server_thread,daemon=True).start()
    splash = None
    if splash_path.exists():
        pix = QPixmap(str(splash_path))
        if not pix.isNull():
            splash = QSplashScreen(pix.scaled(960,640,Qt.KeepAspectRatio,Qt.SmoothTransformation))
            splash.show()
            appqt.processEvents()
    w=MainWindow()
    if icon_path.exists():
        w.setWindowIcon(QIcon(str(icon_path)))
    def show_main():
        w.show()
        if splash is not None:
            splash.finish(w)
    QTimer.singleShot(4000, show_main)
    sys.exit(appqt.exec())
