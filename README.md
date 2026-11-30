# LANDMARKLENS

**Discover the World, One Landmark at a Time.**

LANDMARKLENS identifies famous landmarks from uploaded photographs and returns the landmark name, city/region, state or province, country, verified coordinates, historical information, cultural significance, facts, and an interactive map.

## Run the application

This project has two entry points:

- `index.html` — the professional public landing/interface page. Open it directly in a browser.
- `app.py` — the complete working Streamlit application with recognition, database, results, maps, Explore, Smart Maps, and accessibility features.

### Windows PowerShell setup

```powershell
cd path\to\LandmarkLens
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL displayed by Streamlit, normally:

```text
http://localhost:8501
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Important honesty note

No recognition system can identify every landmark in the world from one photograph. LANDMARKLENS uses CLIP-based image-text retrieval against a curated, expandable SQLite landmark reference database. Low-confidence photographs are reported as “No confident landmark match” rather than inventing a result.

The first recognition run downloads CLIP model weights, so internet access is required initially.

## Optional Google Maps key

No API key is required. The application uses verified coordinates for exact Google Maps links and OpenStreetMap for embedded maps. To add an optional key:

```powershell
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
notepad .streamlit\secrets.toml
```

Add:

```toml
GOOGLE_MAPS_API_KEY = "your_key"
```

Never commit `secrets.toml` to GitHub.

## Expanding the database

Add verified landmark records to `landmark_data.py`, then restart the application. Do not add invented coordinates.
