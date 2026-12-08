with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Ensure viewport meta supports mobile nicely
html = html.replace(
    '<meta name="viewport" content="width=device-width, initial-scale=1.0" />',
    '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, viewport-fit=cover" />'
)

# 2. Add comprehensive responsive CSS before </style>
responsive_css = """
    /* ── Responsive & Touch-Friendly Enhancements ── */
    html, body {
      height: 100dvh;
      width: 100vw;
      overflow: hidden;
      -webkit-tap-highlight-color: transparent;
    }

    /* Keep Leaflet zoom controls clear of desktop right sidebar */
    .leaflet-bottom.leaflet-right {
      right: 452px;
      bottom: 20px;
      transition: right 0.25s ease, bottom 0.25s ease;
    }

    /* Mobile/Tablet control buttons (hidden on desktop) */
    #btn-layers-mobile,
    #sidebar-sheet-toggle {
      display: none;
    }

    /* Filter bar horizontal scroll on narrow screens */
    #filter-bar {
      scrollbar-width: none;
      -ms-overflow-style: none;
    }
    #filter-bar::-webkit-scrollbar {
      display: none;
    }

    /* Ultrawide monitors (>= 1600px) */
    @media (min-width: 1600px) {
      #sidebar { width: 480px; }
      #topbar { right: 496px; }
      #nav-panel { width: 400px; max-width: calc(100vw - 520px); }
      .leaflet-bottom.leaflet-right { right: 492px; }
    }

    /* Laptops & smaller desktops (1024px - 1279px) */
    @media (max-width: 1279px) and (min-width: 1024px) {
      #sidebar { width: 370px; }
      #topbar { right: 386px; }
      #nav-panel { width: 330px; max-width: calc(100vw - 400px); }
      .leaflet-bottom.leaflet-right { right: 382px; }
    }

    /* Short-height laptops (e.g. 1366x768, 1280x720) */
    @media (max-height: 780px) and (min-width: 1024px) {
      #nav-panel { bottom: 14px; }
      #accordion-body { max-height: 36vh !important; }
      .brand-subtitle { display: none; }
    }

    /* Tablets & Smartphones (< 1024px) */
    @media (max-width: 1023px) {
      #topbar {
        top: 10px;
        left: 10px;
        right: 10px;
        gap: 6px;
      }

      .tb-pill {
        border-radius: 10px;
      }

      #search-pill {
        order: 10;
        flex: 1 1 100% !important;
        padding-top: 7px !important;
        padding-bottom: 7px !important;
      }

      #btn-layers-mobile {
        display: flex;
      }

      /* Navigation panel becomes a toggleable overlay drawer on mobile/tablet */
      #nav-panel {
        left: 10px;
        right: 10px;
        bottom: auto;
        top: 112px;
        width: auto;
        max-width: none;
        z-index: 960;
        display: none;
      }
      #nav-panel.mobile-open {
        display: block;
      }
      #accordion-body {
        max-height: 44dvh !important;
      }

      /* Filter bar stays visible above the bottom sheet */
      #mobile-filter-host {
        position: fixed;
        left: 10px;
        right: 10px;
        bottom: calc(44dvh + 8px);
        z-index: 890;
        transition: bottom 0.25s ease;
      }

      /* Sidebar becomes a smooth bottom sheet */
      #sidebar {
        top: auto;
        left: 0;
        right: 0;
        bottom: 0;
        width: 100%;
        height: 44dvh;
        border-radius: 20px 20px 0 0;
        box-shadow: 0 -8px 35px rgba(0, 0, 0, 0.45);
        transition: height 0.28s cubic-bezier(0.16, 1, 0.3, 1);
      }
      #sidebar.sheet-minimized {
        height: 64px;
      }
      #sidebar.sheet-expanded {
        height: 78dvh;
      }
      #sidebar.sheet-minimized #status-bar,
      #sidebar.sheet-minimized #sidebar-content,
      #sidebar.sheet-minimized #sidebar-footer {
        display: none !important;
      }

      #sidebar-header {
        padding: 10px 14px !important;
        border-radius: 20px 20px 0 0;
        cursor: pointer;
      }
      #sidebar-sheet-toggle {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        padding: 4px 10px;
        border-radius: 9999px;
        background: rgba(56, 189, 248, 0.16);
        border: 1px solid rgba(56, 189, 248, 0.35);
        color: #38bdf8;
        font-size: 11px;
        font-weight: 700;
        cursor: pointer;
      }

      /* Reposition Leaflet zoom controls above bottom sheet */
      .leaflet-bottom.leaflet-right {
        right: 10px;
        bottom: calc(44dvh + 54px);
      }
      body.sheet-is-minimized .leaflet-bottom.leaflet-right {
        bottom: 76px;
      }
      body.sheet-is-expanded .leaflet-bottom.leaflet-right {
        bottom: calc(78dvh + 12px);
      }

      /* Touch-friendly tap targets */
      .category-accordion-btn { min-height: 44px; font-size: 13px; }
      .sub-item-btn { min-height: 42px; font-size: 12px; }
      .filter-pill { min-height: 36px; padding: 6px 12px !important; }
      .leaflet-control-zoom a { width: 38px !important; height: 38px !important; line-height: 38px !important; }
    }

    /* Smartphones (< 640px) */
    @media (max-width: 639px) {
      .brand-subtitle { display: none; }
      #brand-pill { padding: 6px 10px !important; gap: 8px !important; }
      #brand-title { font-size: 12px !important; }
      #btn-sat, #btn-dark, #btn-radar, #btn-credit, #btn-layers-mobile {
        padding: 6px 9px !important;
        font-size: 11px !important;
      }
      #sidebar-title { font-size: 15px !important; }
      #sidebar-sub { font-size: 11px !important; }
      #sidebar-content { padding: 12px !important; }
      #filter-bar {
        flex-wrap: nowrap !important;
        overflow-x: auto !important;
        padding-bottom: 2px;
      }
    }

    /* Very small phones (< 400px) */
    @media (max-width: 399px) {
      #brand-title { max-width: 135px; overflow: hidden; text-overflow: ellipsis; }
      .metrics-3col { gap: 5px !important; }
      .metrics-3col > div { padding: 7px 4px !important; }
    }

    /* Landscape smartphones (short height, < 1024px width) */
    @media (max-width: 1023px) and (max-height: 520px) and (orientation: landscape) {
      #sidebar {
        top: 0;
        left: auto;
        right: 0;
        bottom: 0;
        width: 44vw;
        height: 100dvh !important;
        border-radius: 0;
      }
      #topbar { right: calc(44vw + 10px); }
      #nav-panel { right: calc(44vw + 10px); top: 98px; }
      .leaflet-bottom.leaflet-right { right: calc(44vw + 10px); bottom: 14px; }
    }
  </style>"""

assert '  </style>' in html, "Could not find </style>"
html = html.replace('  </style>', responsive_css, 1)

# 3. Tag topbar elements with responsive IDs/classes
html = html.replace('<div class="tb-pill px-4 py-2.5 gap-3">', '<div id="brand-pill" class="tb-pill px-4 py-2.5 gap-3">')
html = html.replace(
    '<div style="font-size:13px;font-weight:700;color:#fff;letter-spacing:0.01em;">Thailand Environment Intelligence</div>',
    '<div id="brand-title" style="font-size:13px;font-weight:700;color:#fff;letter-spacing:0.01em;">Thailand Environment Intelligence</div>'
)
html = html.replace(
    '<div style="font-size:11px;color:#94a3b8;margin-top:1px;">ระบบแผนที่สิ่งแวดล้อมและทรัพยากรไทย • 77 จังหวัด</div>',
    '<div class="brand-subtitle" style="font-size:11px;color:#94a3b8;margin-top:1px;">ระบบแผนที่สิ่งแวดล้อมและทรัพยากรไทย • 77 จังหวัด</div>'
)
html = html.replace(
    '<div class="tb-pill px-3 gap-2" style="flex:1;min-width:0;">',
    '<div id="search-pill" class="tb-pill px-3 gap-2" style="flex:1;min-width:160px;">'
)

# Add mobile Layers toggle pill right after brand-pill
layers_mobile_btn = """
    <!-- Mobile/Tablet Layers Drawer Toggle -->
    <div id="btn-layers-mobile" class="tb-pill p-1">
      <button onclick="toggleMobileLayersDrawer()"
        style="display:flex;align-items:center;gap:5px;padding:7px 12px;border-radius:9px;font-size:12px;font-weight:600;color:#38bdf8;border:none;cursor:pointer;background:rgba(56,189,248,0.14);">
        <span>🗂️</span> ชั้นข้อมูล
      </button>
    </div>
"""
html = html.replace('    <!-- Base layer toggle -->', layers_mobile_btn + '\n    <!-- Base layer toggle -->', 1)

# 4. Tag sidebar header, footer, and add mobile sheet toggle button
html = html.replace(
    '<!-- Header -->\n    <div style="background:linear-gradient(135deg,#0f172a,#0c1a2e);color:#fff;padding:18px 20px 14px;border-bottom:1px solid rgba(255,255,255,0.06);">',
    '<!-- Header -->\n    <div id="sidebar-header" onclick="if(window.innerWidth<1024 && event.target.id!==\'sidebar-sheet-toggle\') cycleMobileSheet()" style="background:linear-gradient(135deg,#0f172a,#0c1a2e);color:#fff;padding:18px 20px 14px;border-bottom:1px solid rgba(255,255,255,0.06);">'
)
html = html.replace(
    '<span id="agency-label">Open-Meteo · NASA GIBS · EONET</span>\n        </span>',
    '<span id="agency-label">Open-Meteo · NASA GIBS · EONET</span>\n        </span>\n        <button id="sidebar-sheet-toggle" onclick="event.stopPropagation();cycleMobileSheet()">▼ ย่อ/ขยาย</button>'
)
html = html.replace(
    '<!-- Footer -->\n    <div style="padding:12px 20px;border-top:1px solid #f1f5f9;background:#fafafa;display:flex;align-items:center;justify-content:space-between;gap:8px;">',
    '<!-- Footer -->\n    <div id="sidebar-footer" style="padding:12px 20px;border-top:1px solid #f1f5f9;background:#fafafa;display:flex;align-items:center;justify-content:space-between;gap:8px;">'
)

# 5. Tag metrics 3-col grids for ultra-narrow phones
html = html.replace(
    'style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center;margin-bottom:10px;"',
    'class="metrics-3col" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center;margin-bottom:10px;"'
)
html = html.replace(
    'style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center;"',
    'class="metrics-3col" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center;"'
)

# 6. Add mobile drawer & bottom-sheet JS functions + map.invalidateSize() on resize/orientationchange
responsive_js = """
// ═══════════════════════════════════════════════════════
//  RESPONSIVE MOBILE/TABLET DRAWER & BOTTOM SHEET
// ═══════════════════════════════════════════════════════
function toggleMobileLayersDrawer() {
  const nav = document.getElementById('nav-panel');
  if (!nav) return;
  nav.classList.toggle('mobile-open');
}

function closeMobileLayersDrawer() {
  const nav = document.getElementById('nav-panel');
  if (nav) nav.classList.remove('mobile-open');
}

function setMobileSheetState(state) {
  const sb = document.getElementById('sidebar');
  const btn = document.getElementById('sidebar-sheet-toggle');
  if (!sb) return;
  sb.classList.remove('sheet-minimized', 'sheet-expanded');
  document.body.classList.remove('sheet-is-minimized', 'sheet-is-expanded');

  if (state === 'minimized') {
    sb.classList.add('sheet-minimized');
    document.body.classList.add('sheet-is-minimized');
    if (btn) btn.textContent = '▲ เปิดข้อมูล';
  } else if (state === 'expanded') {
    sb.classList.add('sheet-expanded');
    document.body.classList.add('sheet-is-expanded');
    if (btn) btn.textContent = '▼ ย่อลง';
  } else {
    if (btn) btn.textContent = '▲ ขยาย';
  }
  setTimeout(() => { if (typeof map !== 'undefined') map.invalidateSize(); }, 300);
}

function cycleMobileSheet() {
  const sb = document.getElementById('sidebar');
  if (!sb) return;
  if (sb.classList.contains('sheet-minimized')) {
    setMobileSheetState('normal');
  } else if (sb.classList.contains('sheet-expanded')) {
    setMobileSheetState('minimized');
  } else {
    setMobileSheetState('expanded');
  }
}

window.addEventListener('resize', () => {
  if (window.innerWidth >= 1024) {
    closeMobileLayersDrawer();
    const sb = document.getElementById('sidebar');
    if (sb) {
      sb.classList.remove('sheet-minimized', 'sheet-expanded');
      document.body.classList.remove('sheet-is-minimized', 'sheet-is-expanded');
    }
  }
  if (typeof map !== 'undefined') map.invalidateSize();
});
window.addEventListener('orientationchange', () => {
  setTimeout(() => { if (typeof map !== 'undefined') map.invalidateSize(); }, 350);
});
"""

html = html.replace('// ═══════════════════════════════════════════════════════\n//  BOOT', responsive_js + '\n// ═══════════════════════════════════════════════════════\n//  BOOT', 1)

# Auto-close mobile layers drawer when selecting a subcategory, and auto-open sheet when selecting a province on mobile
html = html.replace(
    '  updateOverlayLayers(subId);\n  renderDropdownMenu();',
    '  updateOverlayLayers(subId);\n  renderDropdownMenu();\n  if (window.innerWidth < 1024) closeMobileLayersDrawer();'
)
html = html.replace(
    'function selectProvince(p, layer, skipZoom = false) {\n  selectedProvince = p;',
    'function selectProvince(p, layer, skipZoom = false) {\n  selectedProvince = p;\n  if (window.innerWidth < 1024 && !skipZoom) setMobileSheetState("normal");'
)

for target in ['index.html', 'templates/index.html']:
    with open(target, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Updated {target}: {len(html)} bytes')
