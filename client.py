




from nicegui import ui
import requests
import ipaddress

API_URL = "http://127.0.0.1:8000"

# Store markers to manage them
markers = []

def get_location():
    ip = ip_input.value
    if not ip:
        return

    try:
        ipaddress.ip_address(ip)
    except ValueError:
        ui.notify('Invalid IP address format', type='warning')
        result_label.text = "Invalid IP address"
        return

    try:
        response = requests.get(f"{API_URL}/ip/{ip}")
        if response.status_code == 200:
            data = response.json()
            city = data.get('city', 'Unknown')
            country = data.get('country', 'Unknown')
            lat = data.get('latitude')
            lon = data.get('longitude')
            result_label.text = f"IP: {data.get('ip')}, City: {city}, Country: {country}, Lat: {lat}, Lon: {lon}"
            
            if lat is not None and lon is not None:
                # Remove old markers individually (don't clear tile layer)
                for marker in markers:
                    marker.delete()
                markers.clear()
                
                # Add new marker and store it
                new_marker = map.marker(latlng=(lat, lon))
                markers.append(new_marker)
                
                # Center and zoom on the location
                map.set_center((lat, lon))
                map.set_zoom(12)
                
        else:
            ui.notify(f'Error: {response.status_code}', type='negative')
            result_label.text = "Error fetching data"
    except Exception as e:
        ui.notify(f'Connection error: {e}', type='negative')
        result_label.text = "Connection error"

ui.label('IP Geolocation').classes('text-2xl font-bold')

with ui.row().classes('w-full items-center'):
    ip_input = ui.input('Target IP', placeholder='').classes('w-64')
    ui.button('Locate', on_click=get_location)

result_label = ui.label('Enter an IP to see location').classes('text-lg')

map = ui.leaflet(center=(0, 0), zoom=2).classes('h-96 w-full')
# Add OpenStreetMap tile layer to display the actual map
map.tile_layer(
    url_template='https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
    options={
        'attribution': '© OpenStreetMap contributors',
        'maxZoom': 19
    }
)

ui.run(port=8081) 
