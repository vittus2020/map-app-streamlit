from geopy.geocoders import Nominatim
import streamlit as st
from streamlit_folium import st_folium
import folium

st.title("Mappa base")

m = folium.Map(location=[48.8566, 2.3522], zoom_start=10)
st_folium(m, width=700)

folium.Marker(
    [48.8566, 2.3522],
    popup="Benvenuti in Parigi!",
    tooltip="Cliccami",
    icon=folium.Icon(color='red',icon='heart',prefix='fa')
).add_to(m)

st_folium(m, width=700)

st.title("Seleziona una città")
city_name = st.text_input("Enter a city name:", placeholder="Nome città")

location = [48.8566, 2.3522]
zoom = 10

if city_name:
    geolocator = Nominatim(user_agent="streamlit_map_app")
    location_data = geolocator.geocode(city_name)
    if location_data:
        location = [location_data.latitude, location_data.longitude]
        zoom = 10
        st.success(f"Found {location_data.address}")
    else:
        st.error("No location found, showing default location (Paris)")

m = folium.Map(location=location, zoom_start=zoom)
folium.Marker(
    location,
    popup=f"Benvenuti in {city_name}!",
    tooltip="Cliccami",
    icon=folium.Icon(color='red',icon='heart',prefix='fa')
).add_to(m)
st_folium(m, width=700, height=500)