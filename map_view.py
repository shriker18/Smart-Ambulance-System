import folium

def generate_map(path, hospital_loc):
    m = folium.Map(location=path[-1], zoom_start=12)

    for loc in path:
        folium.Marker(
            loc,
            icon=folium.Icon(color="red")
        ).add_to(m)

    folium.Marker(
        hospital_loc,
        popup="Hospital",
        icon=folium.Icon(color="green")
    ).add_to(m)

    folium.PolyLine(path).add_to(m)

    m.save("map.html")