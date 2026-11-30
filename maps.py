from urllib.parse import quote_plus, urlencode
def google_place_link(lat,lon,name):
    if lat is None or lon is None: return None
    return "https://www.google.com/maps/search/?api=1&"+urlencode({"query":f"{lat},{lon}"})
def google_directions_link(lat,lon):
    if lat is None or lon is None: return None
    return "https://www.google.com/maps/dir/?api=1&destination="+quote_plus(f"{lat},{lon}")
def google_satellite_link(lat,lon):
    if lat is None or lon is None: return None
    return "https://www.google.com/maps/@?api=1&map_action=map&center="+quote_plus(f"{lat},{lon}")+"&zoom=17&basemap=satellite"
def osm_embed_src(lat,lon,zoom=16):
    if lat is None or lon is None: return None
    return f"https://www.openstreetmap.org/export/embed.html?bbox={lon-0.004}%2C{lat-0.0025}%2C{lon+0.004}%2C{lat+0.0025}&layer=mapnik&marker={lat}%2C{lon}"
def osm_link(lat,lon):
    if lat is None or lon is None: return None
    return f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}#map=17/{lat}/{lon}"
