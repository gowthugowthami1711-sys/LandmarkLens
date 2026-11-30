import streamlit as st
from PIL import Image
import database
import maps
import accessibility
from detector import LandmarkDetector, CLIP_AVAILABLE

st.set_page_config(page_title="LANDMARKLENS", page_icon="🌍", layout="wide")

database.init_db()
accessibility.apply_accessibility()

with open("styles/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if "detector" not in st.session_state:
    st.session_state.detector = None
if "result" not in st.session_state:
    st.session_state.result = None
if "nav_radio" not in st.session_state:
    st.session_state.nav_radio = "Home"

PAGES = ["Home", "Identify Landmark", "Explore", "Smart Maps", "About", "Accessibility"]


def go_to(page_name):
    st.session_state.nav_radio = page_name


def enable_contrast():
    st.session_state.ll_high_contrast = True


with st.sidebar:
    st.markdown("## LANDMARKLENS")
    st.caption("Discover the World, One Landmark at a Time.")
    page = st.radio("Navigation", PAGES, label_visibility="collapsed", key="nav_radio")
    st.divider()
    st.caption("Landmark Identification • Travel Discovery • Smart Maps")


def footer():
    st.markdown(
        """<div class="ll-footer"><strong>LANDMARKLENS</strong> — Discover the World, One Landmark at a Time.<br>
        Identification results depend on photograph quality and the available reference collection.</div>""",
        unsafe_allow_html=True,
    )


def landmark_visual(item):
    st.markdown(
        f"""<div style="border-radius:18px;padding:2.2rem 1rem;text-align:center;color:#fff;
        background:linear-gradient(135deg,#123D32,#176B50);min-height:150px;
        display:flex;flex-direction:column;justify-content:center">
        <div style="font-family:'Playfair Display',serif;font-size:1.3rem">{item['name']}</div>
        <div style="color:#C6A66B;font-size:.85rem;margin-top:.4rem">{item['country']}</div></div>""",
        unsafe_allow_html=True,
    )


def map_buttons(item, cols):
    g = maps.google_place_link(item["latitude"], item["longitude"], item["name"])
    d = maps.google_directions_link(item["latitude"], item["longitude"])
    s = maps.google_satellite_link(item["latitude"], item["longitude"])
    if g:
        cols[0].link_button("Open in Google Maps", g, use_container_width=True)
    if d:
        cols[1].link_button("Get Directions", d, use_container_width=True)
    if s:
        cols[2].link_button("Satellite Map", s, use_container_width=True)


def landmark_card(item, compact=False):
    with st.container(border=True):
        c1, c2 = st.columns([1.1, 1.6])
        with c1:
            landmark_visual(item)
        with c2:
            st.markdown(f"### {item['name']}")
            st.markdown(
                f"<span class='ll-chip'>{item['category']}</span><span class='ll-chip'>{item['country']}</span>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f"<p class='ll-muted'>{item['city']}, {item['state']}, {item['country']}</p>",
                unsafe_allow_html=True,
            )
            if not compact:
                st.write(item["facts"])
        map_buttons(item, st.columns(3))


def show_result(res):
    item = res.landmark
    with st.container(border=True):
        st.markdown("## Identification Results")
        c1, c2 = st.columns([1, 1.35])
        with c1:
            landmark_visual(item)
            st.markdown(
                f"<span class='ll-chip'>{item['category']}</span><span class='ll-chip'>{item['country']}</span>",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(f"### {item['name']}")
            st.markdown(f"**Location:** {item['city']}, {item['state']}, {item['country']}")
            st.markdown(f"**Recognition similarity:** {res.confidence:.1%}")
            st.progress(float(max(0.0, min(res.confidence / 0.6, 1.0))))
            st.markdown("#### Historical background")
            st.write(item["history"])
            st.markdown("#### Cultural significance")
            st.write(item["culture"])
            st.markdown("#### Interesting facts")
            st.write(item["facts"])
            st.markdown(f"**Latitude:** {item['latitude']:.6f}")
            st.markdown(f"**Longitude:** {item['longitude']:.6f}")
            st.markdown(f"**Accessibility:** {item['wheelchair_access']}")
            b1, b2 = st.columns(2)
            g = maps.google_place_link(item["latitude"], item["longitude"], item["name"])
            d = maps.google_directions_link(item["latitude"], item["longitude"])
            if g:
                b1.link_button("Open in Google Maps", g, use_container_width=True)
            if d:
                b2.link_button("Get Directions", d, use_container_width=True)
            b3, b4 = st.columns(2)
            s = maps.google_satellite_link(item["latitude"], item["longitude"])
            o = maps.osm_link(item["latitude"], item["longitude"])
            if s:
                b3.link_button("View Satellite Map", s, use_container_width=True)
            if o:
                b4.link_button("OpenStreetMap", o, use_container_width=True)
            if st.button("Read result aloud", key="tts_result"):
                accessibility.speak(
                    f"{item['name']} is located in {item['city']}, {item['state']}, "
                    f"{item['country']}. {item['history']}"
                )
    st.markdown("### Location")
    src = maps.osm_embed_src(item["latitude"], item["longitude"])
    if src:
        st.markdown(
            f'<div class="ll-map"><iframe title="Landmark location map" src="{src}"></iframe></div>',
            unsafe_allow_html=True,
        )
    else:
        st.warning("Verified coordinates are unavailable for this landmark.")


if page == "Home":
    st.markdown(
        """<div class="ll-hero"><span class="ll-badge">Global landmark discovery</span>
        <h1>Discover the World,<br>One Landmark at a Time.</h1>
        <p>Upload a photograph and discover the story, identity and location of remarkable places around the world.</p></div>""",
        unsafe_allow_html=True,
    )
    st.write("")
    a, b = st.columns(2)
    a.button("Identify a Landmark", use_container_width=True, on_click=go_to, args=("Identify Landmark",))
    b.button("Explore the World", use_container_width=True, on_click=go_to, args=("Explore",))

    st.subheader("How it works")
    cols = st.columns(3)
    steps = [
        ("Upload a photograph", "Add a JPG, JPEG, or PNG image, or use your device camera."),
        ("Landmark identification", "The recognition system compares visual features with the landmark reference collection."),
        ("Discover and navigate", "View verified location details, history, facts, and an exact map."),
    ]
    for col, (t, x) in zip(cols, steps):
        with col:
            st.markdown(f'<div class="ll-card"><h3>{t}</h3><p class="ll-muted">{x}</p></div>', unsafe_allow_html=True)

    st.subheader("Featured destinations")
    items = database.all_landmarks()[:6]
    cols = st.columns(3)
    for i, item in enumerate(items):
        with cols[i % 3]:
            landmark_card(item, compact=True)

    st.subheader("Smart maps preview")
    first = database.all_landmarks()[0]
    st.markdown(
        f'<div class="ll-map"><iframe title="Smart maps preview" src="{maps.osm_embed_src(first["latitude"], first["longitude"])}"></iframe></div>',
        unsafe_allow_html=True,
    )
    st.subheader("Accessibility")
    st.markdown(
        '<div class="ll-card"><h3>Designed for everyone</h3><p class="ll-muted">Adjust text size, enable high-contrast viewing, use text-to-speech, and navigate with a keyboard.</p></div>',
        unsafe_allow_html=True,
    )
    footer()

elif page == "Identify Landmark":
    st.title("Identify Landmark")
    st.write("Upload a photograph of a famous landmark. You do not need to select a country, city, or landmark name.")
    if not CLIP_AVAILABLE:
        st.error("Recognition dependencies are not installed. Run `python -m pip install -r requirements.txt`, then restart.")

    uploaded = st.file_uploader("Upload a landmark photograph", type=["jpg", "jpeg", "png"])
    camera = st.camera_input("Or capture a photograph")
    image_file = uploaded or camera

    if image_file:
        try:
            st.image(Image.open(image_file), use_container_width=True)
            image_file.seek(0)
        except Exception:
            st.error("The selected file is not a readable image.")
        c1, c2 = st.columns(2)
        if c1.button("Identify Landmark", type="primary", use_container_width=True, disabled=not CLIP_AVAILABLE):
            name = getattr(image_file, "name", "camera.png").lower()
            if not name.endswith((".jpg", ".jpeg", ".png")):
                st.error("Unsupported format. Please use JPG, JPEG, or PNG.")
            else:
                with st.spinner("Processing photograph and comparing landmark references…"):
                    try:
                        if st.session_state.detector is None:
                            st.session_state.detector = LandmarkDetector()
                        st.session_state.result = st.session_state.detector.identify(
                            image_file, database.all_landmarks()
                        )
                    except ValueError as e:
                        st.session_state.result = None
                        st.error(str(e))
                    except Exception as e:
                        st.session_state.result = None
                        st.error(f"The recognition service could not be completed: {e}")
        if c2.button("Remove photograph", use_container_width=True):
            st.session_state.result = None
            st.rerun()
    else:
        st.session_state.result = None

    res = st.session_state.result
    if res:
        if res.matched:
            show_result(res)
        else:
            st.warning(res.message)
            if res.runner_up:
                st.info(
                    f"Closest reference considered: **{res.runner_up}** "
                    f"(similarity {res.runner_up_confidence:.1%}). This was below the reliable-match threshold."
                )
    footer()

elif page == "Explore":
    st.title("Explore")
    items = database.all_landmarks()
    query = st.text_input("Search by landmark, city, or country", placeholder="For example: Taj Mahal, Paris, temple")
    cats = ["All"] + sorted({i["category"] for i in items})
    cat = st.selectbox("Browse by category", cats)
    results = database.search_landmarks(query, cat)
    st.caption(f"{len(results)} landmark{'s' if len(results) != 1 else ''} available")
    cols = st.columns(3)
    for i, item in enumerate(results):
        with cols[i % 3]:
            landmark_card(item, compact=True)
    footer()

elif page == "Smart Maps":
    st.title("Smart Maps")
    items = database.all_landmarks()
    name = st.selectbox("Search for a landmark", [i["name"] for i in items])
    item = database.get_landmark(name)
    landmark_card(item)
    src = maps.osm_embed_src(item["latitude"], item["longitude"])
    if src:
        st.markdown(f'<div class="ll-map"><iframe title="Landmark map" src="{src}"></iframe></div>', unsafe_allow_html=True)
    st.markdown("### Nearby discovery")
    st.write("Use the directions and satellite links above to explore the surrounding area.")
    footer()

elif page == "About":
    st.title("About LANDMARKLENS")
    st.markdown(
        """LANDMARKLENS helps travellers discover the identity, story, and exact location of remarkable places from a photograph.

The platform uses image recognition based on visual-text similarity. It compares an uploaded photograph with a curated, expandable reference collection of landmarks stored in SQLite.

### Recognition approach
- The photograph is processed and encoded into visual features.
- Features are compared with curated landmark reference descriptions.
- The strongest match is shown only when its similarity exceeds a reliability threshold.
- Low-confidence or unmatched photographs are reported honestly.

### Data responsibility
Uploaded photographs are processed only to generate identification results. The application does not require an account and does not publish user images."""
    )
    footer()

elif page == "Accessibility":
    st.title("Accessibility")
    st.markdown(
        """LANDMARKLENS includes accessibility features to make landmark discovery easier for everyone.

- Text-to-speech for identification results
- Adjustable text size
- High-contrast mode
- Keyboard navigation
- Screen-reader-friendly labels
- Clear, descriptive controls
- Accessibility information where verified"""
    )
    st.button("Enable high-contrast mode", on_click=enable_contrast)
    footer()