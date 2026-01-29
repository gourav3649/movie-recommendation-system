# 🎬 CineMatch - Your Personal Movie Discovery Platform

A modern, AI-powered movie recommendation system with a beautiful dark-themed UI inspired by Netflix. Discover movies, get personalized recommendations, and explore cinema based on your mood!

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.36.0-red.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🎯 Smart Recommendations
- **Content-Based Filtering**: TF-IDF based movie recommendations
- **Genre-Based Recommendations**: Similar movies from the same genre
- **Mood-Based Discovery**: Find movies that match your current emotion
  - 😊 Happy & Uplifting
  - 😢 Emotional & Drama
  - ⚡ Action & Thrilling
  - 💕 Romantic & Love
  - 👻 Horror & Scary
  - 😂 Comedy & Fun

### 🔍 Powerful Search
- Real-time movie search with autocomplete
- Quick select dropdown for instant access
- Word-match filtering for accurate results

### 📱 Modern UI/UX
- **Dark Netflix-Style Theme**: Professional cinematic design
- **Responsive Grid Layout**: Adjustable columns (4-8)
- **Beautiful Cards**: Poster images with hover effects
- **Smooth Animations**: Professional transitions and effects
- **Glass Morphism**: Frosted glass effects throughout

### 🏠 Home Feed Categories
- 🔥 **Trending Now**: Latest trending movies
- ⭐ **Popular**: Most popular movies
- 🏆 **Top Rated**: Highest rated movies
- 🎥 **Now Playing**: Currently in theaters
- 🔜 **Coming Soon**: Upcoming releases

### 🎬 Detailed Movie Information
- High-quality poster and backdrop images
- Release date and genre information
- Full movie overview/synopsis
- Similar movie recommendations
- Genre-based suggestions

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- TMDB API Key (get it from [TMDB](https://www.themoviedb.org/settings/api))

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd movie-rec-main
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
Create a `.env` file in the root directory:
```env
TMDB_API_KEY=your_tmdb_api_key_here
```

4. **Run the backend API**
```bash
python main.py
```
The API will start at `http://127.0.0.1:8000`

5. **Run the Streamlit app**
```bash
streamlit run app.py
```
The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
movie-rec-main/
├── app.py                  # Streamlit frontend application
├── main.py                 # FastAPI backend server
├── create_pipeline.py      # ML pipeline creation script
├── movies_metadata.csv     # Movie dataset
├── movies.ipynb           # Jupyter notebook for analysis
├── requirements.txt        # Python dependencies
├── runtime.txt            # Python version specification
├── .env                   # Environment variables (create this)
└── movie_pipeline.pkl     # Trained recommendation model
```

## 🛠️ Technology Stack

### Frontend
- **Streamlit**: Interactive web application framework
- **HTML/CSS**: Custom styling for modern UI
- **Markdown**: Dynamic content rendering

### Backend
- **FastAPI**: High-performance API framework
- **Uvicorn**: ASGI server
- **httpx**: Async HTTP client for TMDB API

### Machine Learning
- **scikit-learn**: TF-IDF vectorization and cosine similarity
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations
- **scipy**: Scientific computing

### External APIs
- **TMDB API**: Movie data, posters, and metadata

## 🎨 UI Features

### Color Scheme
- **Primary Background**: Dark gradient (`#0a0e27` → `#1a1f3a` → `#0f1419`)
- **Accent Color**: Netflix Red (`#e53935`, `#c62828`)
- **Text Colors**: White (`#ffffff`) and muted gray (`#94a3b8`)
- **Card Background**: Semi-transparent dark with blur effect

### Components
- **Movie Cards**: Hover-zoom effect on posters
- **Clickable Titles**: Bold, underlined white text
- **Search Bar**: Rounded pill-shaped with red accent border
- **Sidebar**: Dark theme with organized sections
- **Responsive Grid**: 4-8 columns adjustable

## 🔧 Configuration

### API Base URL
Edit in `app.py`:
```python
API_BASE = "https://movie-rec-466x.onrender.com" or "http://127.0.0.1:8000"
```

### Grid Columns
Adjustable via sidebar slider (4-8 columns)

### Cache Settings
```python
@st.cache_data(ttl=30)  # 30 seconds cache
```

## 📊 How It Works

### 1. Data Processing
- Movies metadata is loaded from CSV
- TF-IDF vectorization is applied to movie features (genres, keywords, overview)
- Similarity matrix is computed using cosine similarity

### 2. Recommendation Engine
**Content-Based Filtering (TF-IDF)**:
- Analyzes movie content (plot, genres, keywords)
- Finds similar movies using cosine similarity
- Returns top N similar movies

**Genre-Based Filtering**:
- Matches movies with same genres
- Filters by vote average and popularity
- Sorted by relevance

### 3. API Endpoints
- `/tmdb/search`: Search movies by keyword
- `/movie/id/{tmdb_id}`: Get movie details
- `/movie/search`: Get recommendations bundle
- `/recommend/genre`: Genre-based recommendations
- `/home`: Home feed by category

## 🎯 Usage Examples

### Search for Movies
1. Type in the search box (min 2 characters)
2. Select from dropdown suggestions
3. Or browse through matching results

### Browse by Category
1. Select category from sidebar (Trending, Popular, etc.)
2. Scroll through the grid
3. Click movie title to see details

### Filter by Mood
1. Choose your current mood from the sidebar
2. Browse movies matching that emotion
3. Click any movie for full details

### View Recommendations
1. Click any movie title to open details
2. Scroll down to see:
   - Similar movies (content-based)
   - More from same genre

## 🚀 Deployment

### Local Deployment
Already covered in Quick Start section

### Cloud Deployment (Render/Heroku)
1. Push code to GitHub
2. Connect repository to deployment platform
3. Set environment variables (TMDB_API_KEY)
4. Deploy backend and frontend separately

### Environment Variables
```env
TMDB_API_KEY=your_key_here
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [TMDB](https://www.themoviedb.org/) for providing the movie database API
- [Streamlit](https://streamlit.io/) for the amazing web framework
- [FastAPI](https://fastapi.tiangolo.com/) for the high-performance backend framework
- Netflix for UI/UX inspiration

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Made with ❤️ for movie lovers everywhere** 🎬🍿
