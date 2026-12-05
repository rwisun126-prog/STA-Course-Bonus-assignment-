import folium

fig = folium.Figure(width=800, height=600)
m = folium.Map(location=[38.5434, -121.7413], zoom_start=15)
fig.add_child(m)

restaurants = [
    ("Hunan Bar", [38.543421, -121.74253]),
    ("Hunan Style", [38.5499773, -121.7401545]),
    ("Tim's Kitchen", [38.5435625, -121.7384375]),
]

for name, coords in restaurants:
    folium.Marker(coords, popup=name, tooltip=name).add_to(m)

fig.save("map.html")
