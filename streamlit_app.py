import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

st.title("ArcGIS Map Viewer")

st.sidebar.header("Configuración")
arcgis_url = st.sidebar.text_input(
    "URL de ArcGIS MapServer",
    value="https://sampleserver6.arcgisonline.com/arcgis/rest/services/USA/MapServer"
)

# HTML/JS template for ArcGIS Map Viewer
map_html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no" />
    <title>ArcGIS Map Viewer</title>
    <style>
        html, body, #viewDiv {{
            height: 100%;
            width: 100%;
            margin: 0;
            padding: 0;
        }}
    </style>
    <link rel="stylesheet" href="https://js.arcgis.com/4.29/esri/themes/light/main.css" />
    <script src="https://js.arcgis.com/4.29/"></script>
    <script>
        require([
            "esri/Map",
            "esri/views/MapView",
            "esri/layers/MapImageLayer",
            "esri/widgets/Search",
            "esri/widgets/Home",
            "esri/widgets/BasemapGallery"
        ], function(Map, MapView, MapImageLayer, Search, Home, BasemapGallery) {{
            const map = new Map({{
                basemap: "topo-vector"
            }});

            const view = new MapView({{
                container: "viewDiv",
                map: map,
                zoom: 4,
                center: [-98, 39]
            }});

            const searchWidget = new Search({{
                view: view
            }});
            view.ui.add(searchWidget, "top-right");

            const homeBtn = new Home({{
                view: view
            }});
            view.ui.add(homeBtn, "top-left");

            const basemapGallery = new BasemapGallery({{
                view: view,
                source: {{
                    portal: {{
                        url: "https://www.arcgis.com",
                        useVectorBasemaps: true
                    }}
                }}
            }});
            // Add the widget to the top-right corner of the view
            // view.ui.add(basemapGallery, "top-right");

            if ("{arcgis_url}") {{
                const layer = new MapImageLayer({{
                    url: "{arcgis_url}"
                }});
                map.add(layer);

                layer.when(() => {{
                    view.goTo(layer.fullExtent);
                }});
            }}
        }});
    </script>
</head>
<body>
    <div id="viewDiv"></div>
</body>
</html>
"""

components.html(map_html, height=600)

st.write("---")
st.write("Esta aplicación utiliza el ArcGIS Maps SDK for JavaScript para visualizar servicios de ArcGIS Server.")
