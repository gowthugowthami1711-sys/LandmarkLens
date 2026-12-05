# 🌍 LandmarkLens
### Discover the World, One Landmark at a Time.

<p align="center">
  **AI-Powered Landmark Identification & Travel Discovery Platform**
</p>

<p align="center">
  Upload a photograph. Identify a landmark. Explore its history, culture, and location.
</p>

---

## 📌 About the Project

**LandmarkLens** is an AI-powered landmark identification and travel discovery platform designed to recognize famous landmarks from photographs.

Using the **CLIP (Contrastive Language–Image Pre-training)** model, LandmarkLens compares uploaded images with a curated collection of landmark descriptions to identify potential matches.

Once a landmark is identified, the application presents its geographical information, historical background, cultural significance, interesting facts, and interactive map locations.

The platform combines artificial intelligence, image processing, structured landmark data, and interactive mapping to make discovering world landmarks easier and more engaging.

## ✨ Key Features

### 🤖 AI-Based Landmark Recognition
- Identify landmarks from uploaded photographs.
- Supports JPG, JPEG, and PNG images.
- Capture photographs directly using the device camera.
- CLIP-based image and text similarity matching.
- Confidence-based recognition to reduce unreliable results.
- Displays a message when no confident match is found.

### 🌎 Landmark Information
- Landmark name and category.
- City, state, and country.
- Historical background.
- Cultural significance.
- Interesting facts.
- Latitude and longitude coordinates.

### 🗺️ Smart Maps & Navigation
- Interactive OpenStreetMap integration.
- Google Maps location links.
- Google Maps directions.
- Satellite map navigation.
- Exact landmark coordinates.

### 🔍 Explore Destinations
- Search landmarks by name.
- Search by city or country.
- Browse landmarks by category.
- Discover featured destinations.

### ♿ Accessibility Features
- Adjustable text size.
- High-contrast viewing mode.
- Text-to-speech for identification results.
- Keyboard-friendly navigation.
- Screen-reader-friendly labels.

## 🧠 How It Works

LandmarkLens follows an image-to-text similarity-based recognition workflow.

1. **Image Input:** The user uploads a landmark photograph or captures one using the camera.
2. **Image Processing:** Pillow processes and prepares the image for recognition.
3. **AI Model:** The CLIP model extracts image and text representations.
4. **Similarity Matching:** The image representation is compared with curated landmark descriptions.
5. **Confidence Evaluation:** The highest similarity result is evaluated against recognition thresholds.
6. **Information Retrieval:** Landmark information is retrieved from the SQLite database.
7. **Result Presentation:** The application displays landmark details, historical information, facts, and interactive maps.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend / UI | Streamlit, HTML, CSS |
| Programming Language | Python |
| Artificial Intelligence | OpenAI CLIP Model |
| Deep Learning | PyTorch, Torchvision |
| Image Processing | Pillow, OpenCV |
| AI Model Integration | Hugging Face Transformers |
| Database | SQLite |
| Mapping | OpenStreetMap, Google Maps |
| Development Tools | VS Code, Git, GitHub |

## 🏗️ Project Architecture


                 LANDMARKLENS
                       |
                 User Interface
                   (Streamlit)
                       |
              Upload / Capture Image
                       |
                Image Processing
                    (Pillow)
                       |
                CLIP AI Model
                       |
              Similarity Matching
                       |
              Confidence Evaluation
                       |
                SQLite Database
                       |
              Landmark Information
                       |
             Interactive Map Results
                       |
             User-Friendly Dashboard
```

## 📂 Project Structure


LandmarkLens/
│
├── app.py
├── detector.py
├── landmark_data.py
├── database.py
├── maps.py
├── accessibility.py
│
├── index.html
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── landmarks.db
│
├── assets/
│   ├── images/
│   └── logo/
│
├── styles/
│   └── style.css
│
└── .streamlit/
    ├── config.toml
    └── secrets.toml.example
```

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or later
- pip package manager
- Git
- Visual Studio Code (recommended)
- Internet connection for the initial AI model download

### Step 1: Clone the Repository

```bash
git clone https://github.com/gowthugowthami1711-sys/LandmarkLens.git
```

### Step 2: Navigate to the Project

```bash
cd LandmarkLens
```

### Step 3: Create a Virtual Environment

**Windows:**

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python -m streamlit run app.py
```

### Step 6: Open in Browser

Visit:

```text
http://localhost:8501
```

The LandmarkLens application should now be running locally.

## 📦 Dependencies

The project uses the following Python packages:

- `streamlit` – Interactive web application.
- `pillow` – Image loading and processing.
- `opencv-python-headless` – Computer vision support.
- `torch` – Deep learning framework.
- `torchvision` – Image and vision utilities.
- `transformers` – CLIP model integration.

All dependencies are listed in `requirements.txt`.

## 🔐 API & Configuration

LandmarkLens does not require a paid API key for its core recognition workflow.

- CLIP model weights are downloaded from Hugging Face during the initial model loading.
- Recognition runs locally using the installed model and available CPU/GPU resources.
- OpenStreetMap provides embedded map views.
- Google Maps links work without an API key.
- An optional Google Maps API key can be configured through Streamlit secrets.

Never upload private API keys or `secrets.toml` to GitHub.

## 📊 Current Landmark Dataset

The project includes a curated reference collection of **21 landmark records**.

Each record can contain:

- Landmark name
- Location details
- Geographical coordinates
- Category
- Historical background
- Cultural information
- Interesting facts
- Recognition reference description
- Accessibility information

The dataset can be expanded by adding verified landmark records to `landmark_data.py`.

## ⚠️ Recognition Limitations

LandmarkLens uses similarity-based image retrieval, not a universal landmark recognition database.

Recognition accuracy can depend on:

- Photograph quality and resolution.
- Lighting and viewing angle.
- Landmark visibility.
- Similarity between different structures.
- Coverage of the curated landmark reference collection.

A low-confidence result is reported as an unsuccessful match rather than presented as a confirmed identification.

## 🔮 Future Enhancements

Potential improvements include:

- Expand the landmark database globally.
- Support more landmark categories and regional destinations.
- Add multilingual landmark descriptions.
- Introduce landmark recommendation features.
- Improve recognition with a larger verified image dataset.
- Add travel itinerary generation.
- Integrate richer geographical discovery features.
- Develop a mobile-friendly experience.

## 🎯 Project Objectives

- Apply artificial intelligence to real-world image recognition.
- Demonstrate image-text similarity using CLIP.
- Combine AI with database-driven information retrieval.
- Provide interactive geographical exploration.
- Improve accessibility in digital travel discovery.
- Build a practical AI-powered web application.

## 👩‍💻 Developer

**Developed by:** Gowthami

**Project Name:** LandmarkLens

**Domain:** Artificial Intelligence & Data Science

**GitHub Repository:**  
https://github.com/gowthugowthami1711-sys/LandmarkLens

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

---

<p align="center">
  **LANDMARKLENS**
  <br>
  *Discover the World, One Landmark at a Time.*
</p>
