document.addEventListener("DOMContentLoaded", () => {
  const mapEl = document.getElementById("webgis-map");
  if (!mapEl || typeof L === "undefined" || !window.STUDY_SITES) return;

  const map = L.map("webgis-map").setView(window.MAP_CENTER || [-2.5, 115.0], window.MAP_ZOOM || 5);

  // 1. Basemap Utama: Esri World Imagery (Satelit Resolusi Tinggi)
  const esriSatellite = L.tileLayer(
    "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    {
      maxZoom: 19,
      attribution: "Tiles &copy; Esri &mdash; Source: Esri, Maxar, Earthstar Geographics, IGN"
    }
  );

  // 2. Basemap Hybrid: Esri Satelit + Label Batas & Nama Wilayah
  const esriLabels = L.tileLayer(
    "https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}",
    { maxZoom: 19 }
  );
  const esriHybrid = L.layerGroup([
    L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", { maxZoom: 19 }),
    esriLabels
  ]);

  // 3. Basemap Topografi & Kontur Hutan (Esri World Topo)
  const esriTopo = L.tileLayer(
    "https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}",
    { maxZoom: 19, attribution: "Tiles &copy; Esri" }
  );

  // 4. OpenStreetMap Standar
  const osmStandard = L.tileLayer(
    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    { maxZoom: 19, attribution: "&copy; OpenStreetMap contributors" }
  );

  // Set Esri World Imagery sebagai basemap default aktif
  esriSatellite.addTo(map);

  // Kontrol pilihan basemap interaktif di pojok kanan atas
  L.control.layers(
    {
      "Esri Satelit (World Imagery)": esriSatellite,
      "Esri Satelit + Label Wilayah": esriHybrid,
      "Esri Topografi & Kontur": esriTopo,
      "OpenStreetMap": osmStandard
    },
    null,
    { position: "topright", collapsed: false }
  ).addTo(map);

  // Tambahkan skala jarak metrik di pojok kiri bawah
  L.control.scale({ imperial: false, position: "bottomleft" }).addTo(map);

  const markersBySlug = {};

  window.STUDY_SITES.forEach((site) => {
    const markerColor = site.is_fallback ? "#f59e0b" : "#10b981";
    const marker = L.circleMarker([site.lat, site.lon], {
      radius: 10,
      fillColor: markerColor,
      color: "#ecfdf5",
      weight: 2.5,
      opacity: 1,
      fillOpacity: 0.9
    }).addTo(map);

    const popupHtml = `
      <div class="p-1.5 min-w-[230px]">
        <span class="text-[11px] uppercase tracking-wider text-emerald-400 font-bold">${site.location_name}</span>
        <h4 class="font-bold text-sm mt-0.5 text-white">${site.title}</h4>
        <p class="text-xs text-slate-300 mt-1">${site.summary}</p>
        <div class="mt-2.5 flex gap-2 text-xs">
          <a href="projects/${site.slug}.html" class="px-2.5 py-1 bg-emerald-600 hover:bg-emerald-500 text-white font-semibold rounded">Detail &amp; Laporan</a>
          <a href="${site.colab_url}" target="_blank" class="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded">Colab</a>
        </div>
      </div>
    `;
    marker.bindPopup(popupHtml);
    markersBySlug[site.slug] = { marker, site };
  });

  window.flyToSite = (slug) => {
    const target = markersBySlug[slug];
    if (!target) return;
    map.flyTo([target.site.lat, target.site.lon], 12, { duration: 1.5 });
    target.marker.openPopup();
    document.getElementById("webgis-section")?.scrollIntoView({ behavior: "smooth" });
  };
});
