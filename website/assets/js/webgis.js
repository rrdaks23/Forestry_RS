document.addEventListener("DOMContentLoaded", () => {
  // ------------------------------------------------------------------
  // 1. Reading Progress Bar (aktif pada halaman detail proyek)
  // ------------------------------------------------------------------
  const progressBar = document.getElementById("reading-progress");
  if (progressBar) {
    window.addEventListener("scroll", () => {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const pct = docHeight > 0 ? Math.min(100, Math.max(0, (window.scrollY / docHeight) * 100)) : 0;
      progressBar.style.width = `${pct}%`;
    }, { passive: true });
  }

  // ------------------------------------------------------------------
  // 2. Peta Satelit Interaktif Leaflet + Theme Markers + Sync Filter
  // ------------------------------------------------------------------
  const mapEl = document.getElementById("webgis-map");
  let map = null;
  const markersBySlug = {};
  const allBounds = [];

  if (mapEl && typeof L !== "undefined" && Array.isArray(window.STUDY_SITES)) {
    map = L.map("webgis-map").setView(window.MAP_CENTER || [-2.5, 115.0], window.MAP_ZOOM || 5);

    const esriSatellite = L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 19, attribution: "Tiles &copy; Esri &mdash; Source: Esri, Maxar, Earthstar Geographics, IGN" }
    );
    const esriLabels = L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 19 }
    );
    const esriHybrid = L.layerGroup([
      L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", { maxZoom: 19 }),
      esriLabels
    ]);
    const esriTopo = L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 19, attribution: "Tiles &copy; Esri" }
    );
    const cartoDark = L.tileLayer(
      "https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png",
      { maxZoom: 19, attribution: "&copy; OpenStreetMap &copy; CARTO" }
    );
    const osmStandard = L.tileLayer(
      "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
      { maxZoom: 19, attribution: "&copy; OpenStreetMap contributors" }
    );

    esriSatellite.addTo(map);
    L.control.layers(
      {
        "Esri Satelit (World Imagery)": esriSatellite,
        "Esri Satelit + Label Wilayah": esriHybrid,
        "Esri Topografi & Kontur": esriTopo,
        "CartoDB Dark Matter": cartoDark,
        "OpenStreetMap": osmStandard
      },
      null,
      { position: "topright", collapsed: false }
    ).addTo(map);

    L.control.scale({ imperial: false, position: "bottomleft" }).addTo(map);

    // Tombol Reset / Lihat Semua Lokasi (fitBounds)
    const fitControl = L.control({ position: "topleft" });
    fitControl.onAdd = () => {
      const btn = L.DomUtil.create("button", "leaflet-fit-btn");
      btn.type = "button";
      btn.textContent = "⟲ Lihat Semua Lokasi";
      btn.title = "Zoom agar seluruh titik kajian terlihat";
      L.DomEvent.disableClickPropagation(btn);
      btn.addEventListener("click", () => {
        if (allBounds.length > 0) {
          map.flyToBounds(allBounds, { padding: [50, 50], maxZoom: 8, duration: 1.0 });
        } else {
          map.flyTo(window.MAP_CENTER || [-2.5, 115.0], window.MAP_ZOOM || 5, { duration: 1.0 });
        }
      });
      return btn;
    };
    fitControl.addTo(map);

    window.STUDY_SITES.forEach((site) => {
      const theme = site.theme || {};
      const markerColor = theme.primary || (site.is_fallback ? "#f59e0b" : "#10b981");
      const accentColor = theme.accent || markerColor;
      const thumbHtml = site.thumb
        ? `<img src="${site.thumb}" alt="${site.title}" style="width:100%;height:110px;object-fit:cover;border-radius:6px;margin-bottom:8px;border:1px solid ${markerColor}55;">`
        : "";

      const marker = L.circleMarker([site.lat, site.lon], {
        radius: 10,
        fillColor: markerColor,
        color: "#f8fafc",
        weight: 2.5,
        opacity: 1,
        fillOpacity: 0.92
      }).addTo(map);

      const popupHtml = `
        <div class="p-1.5 min-w-[245px]">
          ${thumbHtml}
          <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
            <span style="font-size:10px;padding:2px 7px;border-radius:999px;background:${markerColor}28;color:${accentColor};border:1px solid ${markerColor}66;font-weight:700;">
              ${theme.icon || "📍"} ${theme.label || site.category || "Proyek"}
            </span>
          </div>
          <span class="text-[11px] uppercase tracking-wider font-bold" style="color:${accentColor};">${site.location_name}</span>
          <h4 class="font-bold text-sm mt-0.5 text-white">${site.title}</h4>
          <p class="text-xs text-slate-300 mt-1" style="display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;">${site.summary}</p>
          <div class="mt-2.5 flex gap-2 text-xs">
            <a href="projects/${site.slug}.html" class="px-2.5 py-1 font-semibold rounded" style="background:${markerColor};color:#03110b;">Detail &amp; Laporan</a>
            <a href="${site.colab_url}" target="_blank" class="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded">Colab</a>
          </div>
        </div>
      `;
      marker.bindPopup(popupHtml);
      markersBySlug[site.slug] = { marker, site, markerColor };
      allBounds.push([site.lat, site.lon]);
    });

    window.flyToSite = (slug) => {
      const target = markersBySlug[slug];
      if (!target) return;
      if (!map.hasLayer(target.marker)) target.marker.addTo(map);
      map.flyTo([target.site.lat, target.site.lon], 12, { duration: 1.4 });
      target.marker.openPopup();
      document.getElementById("webgis-section")?.scrollIntoView({ behavior: "smooth" });
    };
  }

  // ------------------------------------------------------------------
  // 3. Filter Real-time (Pencarian + Kategori + Sensor) ↔ Sinkron Peta
  // ------------------------------------------------------------------
  const searchInput = document.getElementById("module-search");
  const catButtons = document.querySelectorAll(".cat-filter-btn");
  const sensorButtons = document.querySelectorAll(".sensor-filter-btn");
  const resetBtn = document.getElementById("reset-filters-btn");
  const cards = document.querySelectorAll(".module-card");
  const jumpButtons = document.querySelectorAll(".site-jump-btn");
  const countEl = document.getElementById("visible-count");
  let activeCat = "ALL";
  let activeSensor = "ALL";

  function applyFilters() {
    const query = (searchInput?.value || "").toLowerCase().trim();
    let visible = 0;

    cards.forEach((card) => {
      const slug = card.getAttribute("data-slug") || "";
      const cat = card.getAttribute("data-category") || "";
      const sensors = (card.getAttribute("data-sensors") || "").toLowerCase();
      const text = card.innerText.toLowerCase();

      const matchCat = activeCat === "ALL" || cat === activeCat;
      const matchSensor = activeSensor === "ALL" || sensors.split("|").includes(activeSensor.toLowerCase());
      const matchText = !query || text.includes(query);
      const show = matchCat && matchSensor && matchText;

      card.style.display = show ? "flex" : "none";
      if (show) visible += 1;

      if (map && markersBySlug[slug]) {
        const m = markersBySlug[slug].marker;
        if (show && !map.hasLayer(m)) m.addTo(map);
        if (!show && map.hasLayer(m)) map.removeLayer(m);
      }
    });

    jumpButtons.forEach((btn) => {
      const slug = btn.getAttribute("data-slug") || "";
      const card = document.querySelector(`.module-card[data-slug="${slug}"]`);
      btn.style.display = card && card.style.display === "none" ? "none" : "";
    });

    if (countEl) countEl.textContent = String(visible);
  }

  searchInput?.addEventListener("input", applyFilters);

  catButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      catButtons.forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      activeCat = btn.getAttribute("data-filter") || "ALL";
      applyFilters();
    });
  });

  sensorButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      sensorButtons.forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      activeSensor = btn.getAttribute("data-sensor") || "ALL";
      applyFilters();
    });
  });

  resetBtn?.addEventListener("click", () => {
    if (searchInput) searchInput.value = "";
    activeCat = "ALL";
    activeSensor = "ALL";
    catButtons.forEach((b) => b.classList.toggle("is-active", b.getAttribute("data-filter") === "ALL"));
    sensorButtons.forEach((b) => b.classList.toggle("is-active", b.getAttribute("data-sensor") === "ALL"));
    applyFilters();
  });

  // Hover kartu ↔ highlight marker di peta
  cards.forEach((card) => {
    const slug = card.getAttribute("data-slug") || "";
    card.addEventListener("mouseenter", () => {
      const target = markersBySlug[slug];
      if (!target) return;
      target.marker.setStyle({ radius: 14, weight: 3.5 });
      target.marker.bringToFront();
    });
    card.addEventListener("mouseleave", () => {
      const target = markersBySlug[slug];
      if (!target) return;
      target.marker.setStyle({ radius: 10, weight: 2.5 });
    });
  });

  // ------------------------------------------------------------------
  // 4. Galeri Tab per Proyek
  // ------------------------------------------------------------------
  const galleryTabs = document.querySelectorAll(".gallery-tab");
  const galleryPanels = document.querySelectorAll(".gallery-panel");
  galleryTabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const targetSlug = tab.getAttribute("data-tab") || "";
      galleryTabs.forEach((t) => t.classList.toggle("is-active", t === tab));
      galleryPanels.forEach((panel) => {
        panel.classList.toggle("hidden", panel.getAttribute("data-panel") !== targetSlug);
      });
    });
  });

  // ------------------------------------------------------------------
  // 5. Lightbox Modal (Navigasi Prev/Next + Keyboard + Counter)
  // ------------------------------------------------------------------
  const modal = document.getElementById("img-lightbox");
  const modalImg = document.getElementById("lightbox-img");
  const modalCap = document.getElementById("lightbox-cap");
  const modalCounter = document.getElementById("lightbox-counter");
  const prevBtn = document.getElementById("lightbox-prev");
  const nextBtn = document.getElementById("lightbox-next");
  const closeBtn = document.getElementById("lightbox-close");

  let activeImgs = [];
  let activeIdx = 0;

  function showSlide(idx) {
    if (!activeImgs.length || !modalImg) return;
    activeIdx = (idx + activeImgs.length) % activeImgs.length;
    const el = activeImgs[activeIdx];
    modalImg.src = el.src;
    if (modalCap) modalCap.textContent = el.alt || "";
    if (modalCounter) modalCounter.textContent = `${activeIdx + 1} / ${activeImgs.length}`;
  }

  function closeLightbox() {
    modal?.classList.add("hidden");
  }

  document.addEventListener("click", (e) => {
    const img = e.target.closest?.(".asset-thumb");
    if (!img || !modal || !modalImg) return;
    const scope = img.closest(".gallery-panel") || document;
    activeImgs = Array.from(scope.querySelectorAll(".asset-thumb"));
    const idx = activeImgs.indexOf(img);
    showSlide(idx >= 0 ? idx : 0);
    modal.classList.remove("hidden");
  });

  prevBtn?.addEventListener("click", (e) => {
    e.stopPropagation();
    showSlide(activeIdx - 1);
  });
  nextBtn?.addEventListener("click", (e) => {
    e.stopPropagation();
    showSlide(activeIdx + 1);
  });
  closeBtn?.addEventListener("click", closeLightbox);
  modal?.addEventListener("click", (e) => {
    if (e.target === modal) closeLightbox();
  });
  document.addEventListener("keydown", (e) => {
    if (!modal || modal.classList.contains("hidden")) return;
    if (e.key === "Escape") closeLightbox();
    if (e.key === "ArrowLeft") showSlide(activeIdx - 1);
    if (e.key === "ArrowRight") showSlide(activeIdx + 1);
  });
});
