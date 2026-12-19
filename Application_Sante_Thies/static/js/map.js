/*const data = {
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "nom": "Bibliotheque"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9637008,
          14.7911566
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "UFR SES"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9622023,
          14.79168
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "IUT"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9623749,
          14.7904511
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "UFR SI"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.961708,
          14.7908077
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Laboratoire"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9606018,
          14.7920745
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Administration UFR SI"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9610882,
          14.7913462
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Rectorat"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9601781,
          14.7911566
        ]
      }
    }
  ]
}*/

/*window.addEventListener("map:init", function (e) {
    const detail = e.detail;
    const map = detail.map;
    const lc = map.layerscontrol;
    // Initialisation de la carte
    const data_GeoJSON = L.geoJSON(data, {
        onEachFeature: function (feature, layer) {
            const nom = feature.properties.nom;
            layer.bindPopup('<b>' + nom + '</b>');
        }
    }).addTo(map);

    lc.addOverlay(data_GeoJSON, "UIDT");
        
},false);*/

const legend = L.control({ position: 'bottomright' });

legend.onAdd = function (map) {

    const div = L.DomUtil.create('div', 'info legend');

    const couleurs = {
        "Hôpital": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico social": "#9E9E9E"
    };

    div.innerHTML = "<h4>Établissements sanitaires</h4>";

    for (const categorie in couleurs) {

        div.innerHTML += `
            <div style={background:"white"}>
                <span style="
                    display:inline-block;
                    width:12px;
                    height:12px;
                    border-radius:50%;
                    background:${couleurs[categorie]};
                    margin-right:8px;
                "></span>
                ${categorie}
            </div>
        `;
    }

    return div;
};


////////////////////////////////////////////////////
// Helper functions
const getColorByType = (type) => {
    const colors = {
        'Hôpital privé': '#e92525',
        'Hôpital public': '#e92525',
        'Centre de santé': '#247bcc',
        'Poste de santé': '#1cdd46',
        'Centre médico social': '#9E9E9E'
    };
    return colors[type] || '#2b4d63';
};

const styleFunction = (feature) => {
    return {
        fillColor: getColorByType(feature.properties.categorie_nom),
        weight: 2,
        opacity: 1,
        color: 'black',
        dashArray: '3',
        fillOpacity: 0.9
    };
};

//const etablissements = JSON.parse(document.getElementById('etablissements').textContent);

window.addEventListener('map:init', function(e) {
    const map = e.detail.map;
    const lc = map.layerscontrol;
    // Initialisation de la carte
    fetch("/Application_Sante_Thies/geojson")
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP");
      return response.json();
    })
    .then(data => {
      const etaBlissement = L.geoJSON(data,{
        pointToLayer(feature, latlng) {
            return L.circleMarker(latlng, styleFunction(feature));
            },
        onEachFeature: function (feature, layer) {
            const nom = feature.properties.nom;
            layer.bindPopup(`<b>${nom}</b>`);
        }
    });
    etaBlissement.addTo(map)
    lc.addOverlay(etaBlissement, 'Établissements');
    map.fitBounds(etaBlissement.getBounds()); 
    legend.addTo(map);

    })           
})