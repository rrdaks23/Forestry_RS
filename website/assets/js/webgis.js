document.addEventListener("DOMContentLoaded", () => {
  const mapEl = document.getElementById("webgis-map");
  if (!mapEl || typeof L === "undefined" || !window.STUDY_SITES) return;

  const map = L.map("webgis-map").setView(window.MAP_CENTER || [-2.5, 115.0], window.MAP_ZOOM || 5);

  const esriSat = L.tileLayer(
    "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    { attribution: "Tiles &copy; Esri &mdash; Source: Esri, Maxar, Earthstar Geographics" }
  );

  const osmStandard = L.tileLayer(
    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    { attribution: "&copy; OpenStreetMap contributors" }
  );

  const cartoDark = L.tileLayer(
    "https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png",
    { attribution: "&copy; OpenStreetMap &copy; CARTO" }
  );

  esriSat.addTo(map);
  L.control.layers(
    {
      "Esri World Imagery (Satelit)": esriSat,
      "OpenStreetMap": osmStandard,
      "Dark Basemap": cartoDark
    },
    null,
    { position: "topright" }
  ).addTo(map);

  const markersBySlug = {};

  window.STUDY_SITES.forEach((site) => {
    const marker = L.circleMarker([site.lat, site.lon], {
      radius: 9,
      fillColor: "#10b981",
      color: "#ecfdf5",
      weight: 2,
      opacity: 1,
      fillOpacity: 0.85
    }).addTo(map);

    const popupHtml = `
      <div class="p-1 min-w-[220px]">
        <span class="text-xs uppercase tracking-wider text-emerald-400 font-semibold">${site.location_name}</span>
        <h4 class="font-bold text-sm mt-0.5 text-white">${site.title}</h4>
        <p class="text-xs text-slate-300 mt-1">${site.summary}</p>
        <div class="mt-2 flex gap-2 text-xs">
          <a href="projects/${site.slug}.html" class="px-2 py-1 bg-emerald-600 hover:bg-emerald-500 text-white rounded">Detail WebGIS</a>
          <a href="${site.colab_url}" target="_blank" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-white rounded">Colab</a>
        </div>
      </div>
    `;
    marker.bindPopup(popupHtml);
    markersBySlug[site.slug] = { marker, site };
  });

  window.flyToSite = (slug) => {
    const target = markersBySlug[slug];
    if (!target) return;
    map.flyTo([target.site.lat, target.site.lon], 11, { duration: 1.4 });
    target.marker.openPopup();
    document.getElementById("webgis-section")?.scrollIntoView({ behavior: "smooth" });
  };
});
