$(document).ready( function(){

    function getLyr(){
        return fetch('/static/geojson/alcaldias.geojson')
        .then(response => response.json())
        .then(data => {
            return L.geoJSON(data, {
                style: style,
                onEachFeature: function (feature, layer) {
                    layer.bindPopup(feature.properties.NOMGEO);
                }
            })
        });
    }
    
    var capa = null ;
    
    const osm = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    });

    const osmHOT = L.tileLayer('https://{s}.tile.openstreetmap.fr/hot/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors, Tiles style by <a href="https://www.hotosm.org/" target="_blank">Humanitarian OpenStreetMap Team</a> hosted by <a href="https://openstreetmap.fr/" target="_blank">OpenStreetMap France</a>'
    });

    const openTopoMap = L.tileLayer('https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: 'Map data: &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors, <a href="http://viewfinderpanoramas.org">SRTM</a> | Map style: &copy; <a href="https://opentopomap.org">OpenTopoMap</a> (<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC-BY-SA</a>)'
    });

    const satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
        attribution: 'Tiles &copy; Esri &mdash; Source: Esri, i-cubed, USDA, USGS, AEX, GeoEye, Getmapping, Aerogrid, IGN, IGP, UPR-EGP, and the GIS User Community',
        maxZoom: 18})

    const baseMaps = { osm, osmHOT, openTopoMap, satellite };

    const map = L.map('map', {
        center: [19.312608, -99.133208],
        zoom: 10
    });


   var baseLayer = satellite;
   baseLayer.addTo(map);


    var style = {
        color: "#ff7800", 
        weight: 5,        
        opacity: 0.65,
        fillColor: "white",
        fillOpacity: 0.2
    };


    capa = getLyr().then(lyr =>{capa = lyr;
        if($("#lyrAlcaldias").prop("checked")){
            capa.addTo(map);
        }
    })
    

    $("#lyrAlcaldias").on("change", function(){
        
        if(this.checked){
            if(!capa){
                getLyr().then( layer =>{
                    capa = layer;
                    capa.addTo(map);
                });
                
            }else{
                capa.addTo(map)
            }
        }else{
            console.log('no checado');
            if(capa){
                map.removeLayer(capa)

            }
        }
    })

    $("#mapasBase").on('click','button', function(){
        var valueMap = $(this).attr("id")
        if(baseLayer){
            map.removeLayer(baseLayer);
            baseLayer = baseMaps[valueMap];
            baseLayer.addTo(map)
        }
        
    })    
})
