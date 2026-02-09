# 🌍 IP Geolocation with Interactive Map

A modern web application for IP geolocation with an interactive OpenStreetMap interface. Built with FastAPI and NiceGUI.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)
![NiceGUI](https://img.shields.io/badge/NiceGUI-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🗺️ **Interactive Map**: Real-time IP location display on OpenStreetMap with Leaflet
- 📍 **Precise Markers**: Blue markers showing exact IP geolocation coordinates
- 🔄 **Auto-refresh**: Automatic map updates and marker management
- 🚀 **Fast API**: REST API endpoint for IP geolocation queries
- 🎨 **Modern UI**: Clean and responsive NiceGUI interface
- ✅ **IP Validation**: Built-in IP address format validation

## 🏗️ Architecture

The project consists of two main components:

### Backend (FastAPI)
- **File**: `webserv.py`
- **Port**: 8000
- **API Endpoint**: `GET /ip/{ip_address}`
- **Data Source**: ip-api.com

### Frontend (NiceGUI)
- **File**: `client.py`
- **Port**: 8081
- **Components**: Leaflet map, input field, location display
- **Map Library**: OpenStreetMap tiles with Leaflet.js

## 📋 Prerequisites

- Python 3.8 or higher
- Poetry (Python package manager)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/divindevalois/nicegui_api_divin.git
   cd nicegui_api_divin
   ```

2. **Install dependencies with Poetry**
   ```bash
   poetry install
   ```

## 💻 Usage

### Start the Backend API Server

Open a terminal and run:

```bash
poetry run uvicorn webserv:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

**API Documentation**: http://localhost:8000/docs (Swagger UI)

### Start the Frontend Client

In a new terminal, run:

```bash
poetry run python client.py
```

The web interface will be available at `http://localhost:8081`

### Using the Application

1. Open your browser at `http://localhost:8081`
2. Enter an IP address (e.g., `8.8.8.8`)
3. Click the **LOCATE** button
4. View the location on the interactive map with a blue marker

## 🔍 API Examples

### Get IP Location

```bash
curl http://localhost:8000/ip/8.8.8.8
```

**Response:**
```json
{
  "ip": "8.8.8.8",
  "country": "United States",
  "city": "Ashburn",
  "latitude": 39.03,
  "longitude": -77.5
}
```

### Root Endpoint

```bash
curl http://localhost:8000/
```

**Response:**
```json
{
  "Hello": "World"
}
```

## 📁 Project Structure

```
nicegui_api_divin/
├── client.py           # NiceGUI frontend application
├── webserv.py          # FastAPI backend server
├── pyproject.toml      # Poetry dependencies
├── poetry.lock         # Locked dependencies
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## 🛠️ Dependencies

- **FastAPI**: Modern web framework for building APIs
- **Uvicorn**: ASGI server for FastAPI
- **NiceGUI**: Python UI framework
- **Requests**: HTTP library for API calls
- **ipaddress**: IP address validation

## 🌐 How It Works

1. **User Input**: User enters an IP address in the NiceGUI interface
2. **Validation**: The IP format is validated using Python's `ipaddress` module
3. **API Call**: Client sends a GET request to the FastAPI backend
4. **Geolocation**: Backend queries ip-api.com for location data
5. **Response**: Location data (city, country, coordinates) is returned
6. **Map Update**: 
   - Old markers are removed using individual `marker.delete()` calls
   - New marker is placed at the coordinates
   - Map centers and zooms to the location
   - OpenStreetMap tiles display the geographic context

## 🐛 Troubleshooting

### Map shows grey background instead of tiles

**Solution**: The tile layer should be automatically added. If you see a grey map, check the browser console for errors related to tile loading.

### API connection errors

**Solution**: Ensure the FastAPI server is running on port 8000 before starting the NiceGUI client.

### IP not found

**Solution**: Some IPs may not have geolocation data available. Try with common IPs like:
- `8.8.8.8` (Google DNS)
- `1.1.1.1` (Cloudflare DNS)

## 🔧 Configuration

### Changing Ports

**Backend Port** (in `webserv.py`):
```bash
poetry run uvicorn webserv:app --reload --host 0.0.0.0 --port YOUR_PORT
```

**Frontend Port** (in `client.py`, line 59):
```python
ui.run(port=YOUR_PORT)
```

**API URL** (in `client.py`, line 10):
```python
API_URL = "http://127.0.0.1:YOUR_BACKEND_PORT"
```

## 📸 Screenshots

### Application Interface
The interface features a clean design with:
- IP address input field
- Locate button
- Location information display
- Interactive map with OpenStreetMap tiles
- Zoom controls and markers

### Map Display
The map shows:
- Streets, cities, and geographic features
- Blue marker at the exact IP location
- Zoom level 12 for detailed view
- Interactive controls for navigation

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 👤 Author

**Divin Devalois**
- GitLab: [@divindevalois.djoyumkuate](https://gitlab.esiea.fr/divindevalois.djoyumkuate)
- GitHub: [@divindevalois](https://github.com/divindevalois)

## 🙏 Acknowledgments

- [ip-api.com](http://ip-api.com) for the geolocation API
- [OpenStreetMap](https://www.openstreetmap.org) for map tiles
- [NiceGUI](https://nicegui.io) for the Python UI framework
- [FastAPI](https://fastapi.tiangolo.com) for the API framework

---

⭐ **Star this repository if you find it helpful!**
