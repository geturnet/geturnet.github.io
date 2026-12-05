#!/usr/bin/env python3
"""Generator situs statis Geturnet / ISLAMIC ke folder web/dist."""

from __future__ import annotations

import html
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from articles2 import ARTICLES_2
from articles3 import ARTICLES_3

BASE_DIR = Path(__file__).resolve().parent
DIST_DIR = BASE_DIR / "dist"

SITE_NAME = "Geturnet"
APP_NAME = "ISLAMIC"
BASE_URL = "https://geturnet.github.io"
ADSENSE_CLIENT = "ca-pub-4549220738609468"
ADSENSE_PUB_ID = "pub-4549220738609468"
AD_SLOT_DISPLAY = "2679669770"
AD_SLOT_AUTORELAXED = "5445174341"
GA4_MEASUREMENT_ID = "G-L925W0XS2V"

NETWORK_LINKS = [
    "web.alhikmah.eu.org",
    "app.alhikmah.eu.org",
    "us.alhikmah.eu.org",
    "alhikmah.my.id",
    "www.alhikmah.my.id",
    "app.alhikmah.my.id",
    "awdev.my.id",
    "www.awdev.my.id",
    "app.awdev.my.id",
    "awdev.eu.org",
    "www.awdev.eu.org",
    "waumkm.xyz",
    "relmusic.github.io",
    "geturnet.github.io",
    "rumus-music.github.io",
    "wahyu9kdl.github.io",
    "indoinves.github.io",
    "mikrodinet.eu.org",
    "www.mikrodinet.eu.org",
    "ai.alhikmah.eu.org",
    "ar.alhikmah.eu.org",
    "blog.alhikmah.eu.org",
    "id.alhikmah.eu.org",
    "islamiaplication.alhikmah.eu.org",
]

FAVICON_DATA_URI = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%230f766e'/%3E"
    "%3Cpath d='M39 14a18 18 0 1 0 11 33 15 15 0 1 1-11-33z' fill='%23fef3c7'/%3E"
    "%3C/svg%3E"
)


def load_articles() -> list[dict]:
    """Menggabungkan artikel dari articles2.py dan articles3.py."""
    combined: list[dict] = []
    for item in list(ARTICLES_2) + list(ARTICLES_3):
        slug = item["slug"].strip("/")
        combined.append({
            "slug": slug,
            "title": item["title"].strip(),
            "category": item.get("category", "Umum").strip(),
            "date": item.get("date", "2026-12-01").strip(),
            "author": item.get("author", "Redaksi Geturnet").strip(),
            "summary": item["summary"].strip(),
            "content": [p.strip() for p in item.get("content", []) if p.strip()],
        })
    return combined


def head_block(
    title: str,
    description: str,
    canonical_path: str,
    og_type: str = "website",
    json_ld: dict | None = None,
) -> str:
    """Membuat bagian <head> lengkap dengan AdSense, Funding Choices, GA4 + deteksi WebView, OG, dan JSON-LD."""
    esc_title = html.escape(title)
    esc_desc = html.escape(description)
    canonical_url = f"{BASE_URL}{canonical_path if canonical_path.startswith('/') else '/' + canonical_path}"
    if canonical_path == "/":
        canonical_url = f"{BASE_URL}/"

    json_ld_tag = ""
    if json_ld is not None:
        safe_json = json.dumps(json_ld, ensure_ascii=False).replace("</", "<\\/")
        json_ld_tag = f'\n  <script type="application/ld+json">{safe_json}</script>'

    return f"""<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc_title}</title>
  <meta name="description" content="{esc_desc}" />
  <link rel="canonical" href="{html.escape(canonical_url)}" />
  <link rel="icon" type="image/svg+xml" href="{FAVICON_DATA_URI}" />

  <!-- Open Graph -->
  <meta property="og:site_name" content="{html.escape(SITE_NAME)} ({html.escape(APP_NAME)})" />
  <meta property="og:title" content="{esc_title}" />
  <meta property="og:description" content="{esc_desc}" />
  <meta property="og:type" content="{html.escape(og_type)}" />
  <meta property="og:url" content="{html.escape(canonical_url)}" />

  <!-- Google Funding Choices (Persetujuan Web) -->
  <script async src="https://fundingchoicesmessages.google.com/i/{ADSENSE_PUB_ID}?ers=1"></script>
  <script>
    (function() {{
      function signalGooglefcPresent() {{
        if (!window.frames["googlefcPresent"]) {{
          if (document.body) {{
            const iframe = document.createElement("iframe");
            iframe.style = "width: 0; height: 0; border: none; z-index: -1000; left: -1000px; top: -1000px;";
            iframe.style.display = "none";
            iframe.name = "googlefcPresent";
            document.body.appendChild(iframe);
          }} else {{
            setTimeout(signalGooglefcPresent, 0);
          }}
        }}
      }}
      signalGooglefcPresent();
    }})();
  </script>

  <!-- Google AdSense Loader -->
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>

  <!-- Google Analytics 4 (gtag.js) + Deteksi WebView -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    (function() {{
      var ua = navigator.userAgent || "";
      var isWebView = ua.indexOf("GeturnetApp") !== -1 || ua.indexOf("; wv)") !== -1;
      var platformValue = isWebView ? "webview_app" : "web";
      gtag("js", new Date());
      gtag("config", "{GA4_MEASUREMENT_ID}", {{
        "platform_type": platformValue,
        "is_webview": isWebView ? "true" : "false"
      }});
      gtag("event", "page_context", {{
        "platform": platformValue,
        "app_brand": "{APP_NAME}",
        "site_brand": "{SITE_NAME}"
      }});
    }})();
  </script>{json_ld_tag}

  <style>
    :root {{
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-alt: #f1f5f9;
      --text: #0f172a;
      --muted: #475569;
      --border: #e2e8f0;
      --primary: #0f766e;
      --primary-hover: #115e59;
      --accent: #b45309;
      --accent-soft: #fef3c7;
      --radius: 12px;
      --shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
    }}

    [data-theme="dark"] {{
      --bg: #0b1120;
      --surface: #111827;
      --surface-alt: #1e293b;
      --text: #f8fafc;
      --muted: #94a3b8;
      --border: #334155;
      --primary: #2dd4bf;
      --primary-hover: #5eead4;
      --accent: #fbbf24;
      --accent-soft: rgba(251, 191, 36, 0.14);
      --shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.65;
      transition: background-color 0.2s ease, color 0.2s ease;
    }}

    a {{ color: var(--primary); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}

    .container {{
      max-width: 1080px;
      margin: 0 auto;
      padding: 0 18px;
    }}

    header.site-header {{
      position: sticky;
      top: 0;
      z-index: 20;
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      backdrop-filter: blur(8px);
    }}

    .header-inner {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 14px 0;
    }}

    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 700;
      font-size: 1.15rem;
      color: var(--text);
    }}

    .brand-badge {{
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 0.75rem;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 999px;
      border: 1px solid currentColor;
    }}

    nav.main-nav {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 14px;
      font-size: 0.95rem;
    }}

    .btn-theme {{
      background: var(--surface-alt);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 6px 12px;
      font-size: 0.85rem;
      cursor: pointer;
      font-weight: 600;
    }}

    main {{ padding: 28px 0 36px; }}

    .hero {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 24px;
      box-shadow: var(--shadow);
      margin-bottom: 24px;
    }}

    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 18px;
    }}

    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 12px;
    }}

    .meta {{
      font-size: 0.82rem;
      color: var(--muted);
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }}

    .tag {{
      background: var(--surface-alt);
      color: var(--primary);
      padding: 2px 8px;
      border-radius: 6px;
      font-weight: 600;
      font-size: 0.78rem;
    }}

    .ad-zone {{
      margin: 28px 0;
      padding: 12px;
      background: var(--surface);
      border: 1px dashed var(--border);
      border-radius: var(--radius);
    }}

    .ad-label {{
      font-size: 0.72rem;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 8px;
    }}

    footer.site-footer {{
      background: var(--surface);
      border-top: 1px solid var(--border);
      padding: 32px 0 40px;
      margin-top: 24px;
    }}

    .network-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
      gap: 8px 14px;
      margin: 14px 0 22px;
      font-size: 0.88rem;
    }}

    .tool-box {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px;
      margin-bottom: 18px;
    }}

    input, textarea, select, button.action-btn {{
      font: inherit;
      border-radius: 8px;
      border: 1px solid var(--border);
      padding: 10px 12px;
      background: var(--bg);
      color: var(--text);
    }}

    button.action-btn {{
      background: var(--primary);
      color: #ffffff;
      border: none;
      font-weight: 600;
      cursor: pointer;
    }}

    [data-theme="dark"] button.action-btn {{
      color: #0b1120;
    }}

    @media (max-width: 640px) {{
      .header-inner {{ flex-direction: column; align-items: flex-start; }}
    }}
  </style>
</head>"""


def header_block(root_prefix: str = "") -> str:
    """Header navigasi dan tombol tema terang/gelap."""
    p = root_prefix
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{p}index.html">
      <span>{html.escape(SITE_NAME)}</span>
      <span class="brand-badge">{html.escape(APP_NAME)}</span>
    </a>
    <nav class="main-nav" aria-label="Navigasi Utama">
      <a href="{p}index.html">Beranda</a>
      <a href="{p}kategori.html">Kategori</a>
      <a href="{p}tools.html">Tools</a>
      <a href="{p}kebijakan-privasi.html">Kebijakan Privasi</a>
      <button id="themeToggle" class="btn-theme" type="button" aria-label="Ganti Tema">Tema</button>
    </nav>
  </div>
</header>"""


def ads_above_footer_block() -> str:
    """Menampilkan unit display dan unit autorelaxed di atas footer dengan push({}}) masing-masing."""
    return f"""<div class="container ad-zone" aria-label="Iklan">
  <div class="ad-label">Iklan Sponsor</div>
  <ins class="adsbygoogle"
       style="display:block"
       data-ad-client="{ADSENSE_CLIENT}"
       data-ad-slot="{AD_SLOT_DISPLAY}"
       data-ad-format="auto"
       data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>

  <div class="ad-label" style="margin-top:18px;">Rekomendasi Konten</div>
  <ins class="adsbygoogle"
       style="display:block"
       data-ad-client="{ADSENSE_CLIENT}"
       data-ad-slot="{AD_SLOT_AUTORELAXED}"
       data-ad-format="autorelaxed"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
</div>"""


def footer_block(root_prefix: str = "") -> str:
    """Footer berisi blok 'Jaringan Kami' (tab baru, rel='noopener') dan kontrol tema."""
    p = root_prefix
    network_items = "\n      ".join(
        f'<a href="https://{html.escape(domain)}" target="_blank" rel="noopener noreferrer">{html.escape(domain)}</a>'
        for domain in NETWORK_LINKS
    )
    return f"""{ads_above_footer_block()}
<footer class="site-footer">
  <div class="container">
    <h2>Jaringan Kami</h2>
    <p class="meta">Jelajahi ekosistem portal dan aplikasi dalam jaringan kami:</p>
    <div class="network-grid">
      {network_items}
    </div>
    <div class="meta">
      <span>&copy; 2026 {html.escape(SITE_NAME)} ({html.escape(APP_NAME)}).</span>
      <a href="{p}kebijakan-privasi.html">Kebijakan Privasi</a>
      <a href="{p}kategori.html">Kategori</a>
      <a href="{p}tools.html">Tools</a>
    </div>
  </div>
  <script>
    (function() {{
      var STORAGE_KEY = "geturnet_theme";
      var root = document.documentElement;
      var btn = document.getElementById("themeToggle");

      function applyTheme(theme) {{
        if (theme === "dark") {{
          root.setAttribute("data-theme", "dark");
          if (btn) btn.textContent = "Mode Terang";
        }} else {{
          root.removeAttribute("data-theme");
          if (btn) btn.textContent = "Mode Gelap";
        }}
      }}

      var saved = null;
      try {{ saved = localStorage.getItem(STORAGE_KEY); }} catch (e) {{}}
      if (!saved && window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {{
        saved = "dark";
      }}
      applyTheme(saved || "light");

      if (btn) {{
        btn.addEventListener("click", function() {{
          var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
          applyTheme(next);
          try {{ localStorage.setItem(STORAGE_KEY, next); }} catch (e) {{}}
        }});
      }}
    }})();
  </script>
</footer>"""


def wrap_page(head_html: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="id">
{head_html}
<body>
{body_html}
</body>
</html>
"""


def build_site() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    (DIST_DIR / "artikel").mkdir(parents=True, exist_ok=True)

    articles = load_articles()
    categories = sorted({a["category"] for a in articles})

    # 1. Beranda (index.html)
    cards_html = "\n".join(
        f"""<article class="card">
          <div>
            <div class="meta"><span class="tag">{html.escape(a["category"])}</span><span>{html.escape(a["date"])}</span></div>
            <h3><a href="artikel/{html.escape(a["slug"])}.html">{html.escape(a["title"])}</a></h3>
            <p>{html.escape(a["summary"])}</p>
          </div>
          <div class="meta"><a href="artikel/{html.escape(a["slug"])}.html">Baca selengkapnya &rarr;</a></div>
        </article>"""
        for a in articles
    )
    index_body = f"""{header_block("")}
<main class="container">
  <section class="hero">
    <h1>{html.escape(SITE_NAME)} &mdash; {html.escape(APP_NAME)}</h1>
    <p>Portal bacaan, edukasi keislaman, dan utilitas harian yang ringan, cepat, serta nyaman dibaca di perangkat mobile maupun desktop.</p>
  </section>
  <section aria-label="Artikel Terbaru">
    <h2>Artikel Pilihan</h2>
    <div class="grid">
      {cards_html}
    </div>
  </section>
</main>
{footer_block("")}"""
    (DIST_DIR / "index.html").write_text(
        wrap_page(
            head_block(
                f"{SITE_NAME} ({APP_NAME}) - Portal Berita & Konten Islami",
                "Portal berita, edukasi Islami, kategori topik, dan tools ringan Geturnet / ISLAMIC.",
                "/",
            ),
            index_body,
        ),
        encoding="utf-8",
    )

    # 2. Halaman Kategori (kategori.html)
    cat_sections = []
    for cat in categories:
        cat_items = [a for a in articles if a["category"] == cat]
        items_li = "\n".join(
            f'<li><a href="artikel/{html.escape(a["slug"])}.html">{html.escape(a["title"])}</a> <span class="meta">({html.escape(a["date"])})</span></li>'
            for a in cat_items
        )
        cat_sections.append(
            f"""<section class="tool-box">
              <h2>{html.escape(cat)}</h2>
              <ul>{items_li}</ul>
            </section>"""
        )
    kategori_body = f"""{header_block("")}
<main class="container">
  <h1>Kategori Konten</h1>
  <p>Pilih topik bacaan sesuai kebutuhan Anda.</p>
  {"".join(cat_sections)}
</main>
{footer_block("")}"""
    (DIST_DIR / "kategori.html").write_text(
        wrap_page(
            head_block(
                f"Kategori - {SITE_NAME}",
                "Jelajahi artikel berdasarkan kategori ibadah, pendidikan, muamalah, dan tazkiyah.",
                "/kategori.html",
            ),
            kategori_body,
        ),
        encoding="utf-8",
    )

    # 3. Halaman Artikel (/artikel/<slug>.html) dengan JSON-LD Article
    for a in articles:
        paragraphs_html = "\n".join(f"<p>{html.escape(p)}</p>" for p in a["content"])
        article_url = f"{BASE_URL}/artikel/{a['slug']}.html"
        json_ld = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": a["summary"],
            "datePublished": a["date"],
            "author": {"@type": "Organization", "name": a["author"]},
            "publisher": {"@type": "Organization", "name": f"{SITE_NAME} ({APP_NAME})"},
            "mainEntityOfPage": article_url,
        }
        art_body = f"""{header_block("../")}
<main class="container">
  <article class="hero">
    <div class="meta">
      <span class="tag">{html.escape(a["category"])}</span>
      <span>{html.escape(a["date"])}</span>
      <span>Oleh {html.escape(a["author"])}</span>
    </div>
    <h1>{html.escape(a["title"])}</h1>
    <p><strong>Ringkasan:</strong> {html.escape(a["summary"])}</p>
    <hr style="border:none;border-top:1px solid var(--border);margin:18px 0;" />
    {paragraphs_html}
    <p style="margin-top:24px;"><a href="../index.html">&larr; Kembali ke Beranda</a></p>
  </article>
</main>
{footer_block("../")}"""
        (DIST_DIR / "artikel" / f"{a['slug']}.html").write_text(
            wrap_page(
                head_block(
                    f"{a['title']} - {SITE_NAME}",
                    a["summary"],
                    f"/artikel/{a['slug']}.html",
                    og_type="article",
                    json_ld=json_ld,
                ),
                art_body,
            ),
            encoding="utf-8",
        )

    # 4. Halaman Tools (tools.html)
    tools_body = f"""{header_block("")}
<main class="container">
  <h1>Tools Harian</h1>
  <p>Utilitas ringan berbasis browser untuk membantu pencatatan dan perhitungan sederhana.</p>

  <section class="tool-box">
    <h2>Penghitung Dzikir / Tasbih</h2>
    <p>Target saat ini: <strong id="tasbihCount">0</strong> kali</p>
    <button class="action-btn" id="tasbihPlus" type="button">+1 Hitung</button>
    <button class="btn-theme" id="tasbihReset" type="button">Reset</button>
  </section>

  <section class="tool-box">
    <h2>Kalkulator Zakat Mal Sederhana (2,5%)</h2>
    <p class="meta">Masukkan total tabungan/aset bersih yang telah mencapai nisab dan haul (dalam Rupiah).</p>
    <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
      <input id="zakatInput" type="number" min="0" step="1000" placeholder="Contoh: 100000000" />
      <button class="action-btn" id="zakatCalc" type="button">Hitung Zakat (2,5%)</button>
    </div>
    <p id="zakatResult" style="margin-top:12px;font-weight:600;"></p>
  </section>

  <script>
    (function() {{
      var count = 0;
      var countEl = document.getElementById("tasbihCount");
      var plusBtn = document.getElementById("tasbihPlus");
      var resetBtn = document.getElementById("tasbihReset");
      if (plusBtn && countEl) {{
        plusBtn.addEventListener("click", function() {{
          count += 1;
          countEl.textContent = String(count);
        }});
      }}
      if (resetBtn && countEl) {{
        resetBtn.addEventListener("click", function() {{
          count = 0;
          countEl.textContent = "0";
        }});
      }}

      var zakatInput = document.getElementById("zakatInput");
      var zakatBtn = document.getElementById("zakatCalc");
      var zakatRes = document.getElementById("zakatResult");
      if (zakatBtn && zakatInput && zakatRes) {{
        zakatBtn.addEventListener("click", function() {{
          var val = parseFloat(zakatInput.value || "0");
          if (isNaN(val) || val < 0) {{
            zakatRes.textContent = "Masukkan nilai aset yang valid.";
            return;
          }}
          var zakat = val * 0.025;
          zakatRes.textContent = "Perkiraan zakat (2,5%): Rp " + zakat.toLocaleString("id-ID");
        }});
      }}
    }})();
  </script>
</main>
{footer_block("")}"""
    (DIST_DIR / "tools.html").write_text(
        wrap_page(
            head_block(
                f"Tools - {SITE_NAME}",
                "Penghitung dzikir dan kalkulator zakat mal sederhana dari Geturnet.",
                "/tools.html",
            ),
            tools_body,
        ),
        encoding="utf-8",
    )

    # 5. Halaman Kebijakan Privasi (/kebijakan-privasi.html)
    privacy_body = f"""{header_block("")}
<main class="container">
  <article class="hero">
    <h1>Kebijakan Privasi</h1>
    <p>Terakhir diperbarui: Desember 2026 &mdash; Berlaku untuk situs <strong>{html.escape(SITE_NAME)}</strong> dan aplikasi <strong>{html.escape(APP_NAME)}</strong> (ID paket: <code>com.sd.freeapp</code>).</p>

    <h2>1. Informasi yang Dikumpulkan</h2>
    <p>Kami tidak mewajibkan pendaftaran akun untuk membaca konten. Preferensi tampilan (seperti mode terang/gelap) dapat disimpan secara lokal di perangkat Anda.</p>

    <h2>2. Iklan (Google AdSense &amp; Google AdMob)</h2>
    <p>Kami menayangkan iklan melalui Google AdSense (pada web) dan Google AdMob (pada aplikasi Android dan iOS) menggunakan ID penerbit <code>{ADSENSE_PUB_ID}</code>. Mitra iklan dapat menggunakan cookie atau pengidentifikasi perangkat sesuai pengaturan persetujuan Anda untuk menampilkan iklan dan mengukur performa.</p>
    <p>Batas frekuensi tayangan iklan pada aplikasi diterapkan maksimal 4 tayangan per pengguna per 9 menit. Pengguna dilarang mengklik iklan secara tidak sah.</p>

    <h2>3. Analytics</h2>
    <p>Situs web menggunakan Google Analytics 4 (<code>{GA4_MEASUREMENT_ID}</code>) untuk memahami kunjungan halaman serta membedakan akses melalui browser web (<code>web</code>) dan WebView aplikasi (<code>webview_app</code>). Aplikasi Android dan iOS menggunakan Firebase Analytics untuk statistik penggunaan agregat dan stabilitas.</p>

    <h2>4. Persetujuan Pengguna (CMP / UMP / ATT)</h2>
    <p>Untuk wilayah dan regulasi yang berlaku, kami menampilkan formulir persetujuan melalui Google Funding Choices pada web serta Google User Messaging Platform (UMP) dan App Tracking Transparency (ATT) pada aplikasi sebelum meminta iklan yang dipersonalisasi atau pelacakan yang relevan.</p>

    <h2>5. Kontak</h2>
    <p>Untuk pertanyaan terkait privasi atau penghapusan data analitik terkait perangkat, silakan hubungi pengelola melalui situs resmi <a href="{BASE_URL}/">{BASE_URL}/</a>.</p>
  </article>
</main>
{footer_block("")}"""
    (DIST_DIR / "kebijakan-privasi.html").write_text(
        wrap_page(
            head_block(
                f"Kebijakan Privasi - {SITE_NAME}",
                "Kebijakan privasi Geturnet dan aplikasi ISLAMIC mengenai iklan, analytics, dan persetujuan pengguna.",
                "/kebijakan-privasi.html",
            ),
            privacy_body,
        ),
        encoding="utf-8",
    )

    # 6. Halaman 404.html
    not_found_body = f"""{header_block("")}
<main class="container">
  <section class="hero">
    <h1>404 &mdash; Halaman Tidak Ditemukan</h1>
    <p>Halaman yang Anda cari mungkin telah dipindahkan atau tautannya tidak lagi aktif.</p>
    <p><a class="action-btn" href="index.html" style="display:inline-block;">Kembali ke Beranda</a></p>
  </section>
</main>
{footer_block("")}"""
    (DIST_DIR / "404.html").write_text(
        wrap_page(
            head_block(
                f"404 Tidak Ditemukan - {SITE_NAME}",
                "Halaman tidak ditemukan di situs Geturnet.",
                "/404.html",
            ),
            not_found_body,
        ),
        encoding="utf-8",
    )

    # 7. sitemap.xml
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    urls = [
        f"{BASE_URL}/",
        f"{BASE_URL}/kategori.html",
        f"{BASE_URL}/tools.html",
        f"{BASE_URL}/kebijakan-privasi.html",
    ] + [f"{BASE_URL}/artikel/{a['slug']}.html" for a in articles]

    url_entries = "\n  ".join(
        f"<url><loc>{html.escape(u)}</loc><lastmod>{now_iso}</lastmod></url>"
        for u in urls
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  {url_entries}
</urlset>
"""
    (DIST_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    # 8. robots.txt
    robots_txt = f"""User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""
    (DIST_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")

    # 9. ads.txt & app-ads.txt
    ads_line = f"google.com, {ADSENSE_PUB_ID}, DIRECT, f08c47fec0942fa0\n"
    (DIST_DIR / "ads.txt").write_text(ads_line, encoding="utf-8")
    (DIST_DIR / "app-ads.txt").write_text(ads_line, encoding="utf-8")

    print(f"Build selesai: {len(articles)} artikel dan seluruh halaman statis tersimpan di {DIST_DIR}")


if __name__ == "__main__":
    build_site()
