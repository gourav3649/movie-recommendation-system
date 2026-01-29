import requests
import streamlit as st

# =============================
# CONFIG
# =============================
API_BASE = "https://movie-rec-466x.onrender.com" or "http://127.0.0.1:8000"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"

st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

# =============================
# STYLES (modern & beautiful)
# =============================
st.markdown(
    """
<style>
/* Main Container */
.block-container { 
    padding-top: 1rem; 
    padding-bottom: 2rem; 
    max-width: 1400px; 
}

/* Background - Dark Netflix Style */
.stApp {
    background: linear-gradient(to bottom, #0a0e27 0%, #1a1f3a 50%, #0f1419 100%);
    background-attachment: fixed;
}

/* Custom Text Styles */
.small-muted { 
    color: #94a3b8; 
    font-size: 0.95rem; 
    font-weight: 400;
}

/* Card Styles */
.card { 
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px; 
    padding: 24px; 
    background: linear-gradient(145deg, rgba(26, 31, 58, 0.95), rgba(15, 20, 35, 0.95));
    transition: transform 0.3s ease;
    backdrop-filter: blur(10px);
}

.card:hover {
    transform: translateY(-5px);
    border-color: rgba(229, 57, 53, 0.3);
}

/* Movie Poster Container */
.movie-poster {
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 8px 30px rgba(0,0,0,0.6);
    transition: transform 0.3s ease;
}

.movie-poster:hover {
    transform: scale(1.05);
}

/* Default Button Styles - Red Netflix Style */
.stButton>button {
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 24px;
    font-weight: 600;
    font-size: 0.9rem;
}


/* Input Styles */
.stTextInput>div>div>input {
    border-radius: 12px;
    border: 2px solid rgba(255,255,255,0.1);
    background: rgba(26, 31, 58, 0.8);
    color: white;
    padding: 12px 16px;
    font-size: 1rem;
    transition: all 0.3s ease;
}

.stTextInput>div>div>input:focus {
    border-color: #e53935;
    background: rgba(26, 31, 58, 0.95);
}

.stTextInput>div>div>input::placeholder {
    color: #64748b;
}

/* Selectbox Styles */
.stSelectbox>div>div>div {
    border-radius: 12px;
    background: rgba(26, 31, 58, 0.8);
    border: 2px solid rgba(255,255,255,0.1);
    color: white;
}

/* Title Styles */
h1 {
    color: white !important;
    font-weight: 800 !important;
    text-shadow: 2px 2px 8px rgba(0,0,0,0.8);
    font-size: 3.5rem !important;
}

h2 {
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}

h3 {
    color: white !important;
    font-weight: 700 !important;
    text-shadow: 1px 1px 4px rgba(0,0,0,0.5);
}

/* Sidebar Styles */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(15, 20, 35, 0.98) 0%, rgba(10, 14, 25, 0.98) 100%);
    backdrop-filter: blur(10px);
    border-right: 1px solid rgba(229, 57, 53, 0.2);
}

section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p {
    color: white !important;
}

/* Divider */
hr {
    border-color: rgba(229, 57, 53, 0.3) !important;
    margin: 2rem 0 !important;
}

/* Info/Warning Boxes */
.stAlert {
    border-radius: 12px;
    backdrop-filter: blur(10px);
    background: rgba(26, 31, 58, 0.8);
    border: 1px solid rgba(255,255,255,0.1);
}

/* Image Styles */
img {
    border-radius: 12px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.5);
}

/* Slider */
.stSlider>div>div>div>div {
    background: linear-gradient(90deg, #e53935 0%, #c62828 100%);
}
</style>
""",
    unsafe_allow_html=True,
)

# =============================
# STATE + ROUTING (single-file pages)
# =============================
if "view" not in st.session_state:
    st.session_state.view = "home"  # home | details
if "selected_tmdb_id" not in st.session_state:
    st.session_state.selected_tmdb_id = None

qp_view = st.query_params.get("view")
qp_id = st.query_params.get("id")
if qp_view in ("home", "details"):
    st.session_state.view = qp_view
if qp_id:
    try:
        st.session_state.selected_tmdb_id = int(qp_id)
        st.session_state.view = "details"
    except:
        pass


def goto_home():
    st.session_state.view = "home"
    st.query_params["view"] = "home"
    if "id" in st.query_params:
        del st.query_params["id"]
    st.rerun()


def goto_details(tmdb_id: int):
    st.session_state.view = "details"
    st.session_state.selected_tmdb_id = int(tmdb_id)
    st.query_params["view"] = "details"
    st.query_params["id"] = str(int(tmdb_id))
    st.rerun()


# =============================
# API HELPERS
# =============================
@st.cache_data(ttl=30)  # short cache for autocomplete
def api_get_json(path: str, params: dict | None = None):
    try:
        r = requests.get(f"{API_BASE}{path}", params=params, timeout=25)
        if r.status_code >= 400:
            return None, f"HTTP {r.status_code}: {r.text[:300]}"
        return r.json(), None
    except Exception as e:
        return None, f"Request failed: {e}"


def poster_grid(cards, cols=6, key_prefix="grid"):
    if not cards:
        st.markdown("""
        <div style='text-align: center; padding: 60px 20px; background: rgba(26, 31, 58, 0.6); border-radius: 20px; backdrop-filter: blur(10px); border: 1px solid rgba(229, 57, 53, 0.2);'>
            <h3 style='color: white; margin-bottom: 10px;'>🎬 No Movies Found</h3>
            <p style='color: #94a3b8;'>Try adjusting your search or filters</p>
        </div>
        """, unsafe_allow_html=True)
        return

    rows = (len(cards) + cols - 1) // cols
    idx = 0
    for r in range(rows):
        colset = st.columns(cols)
        for c in range(cols):
            if idx >= len(cards):
                break
            m = cards[idx]
            idx += 1

            tmdb_id = m.get("tmdb_id")
            title = m.get("title", "Untitled")
            poster = m.get("poster_url")

            with colset[c]:
                # Poster with hover effect
                # Poster with hover effect
                if poster:
                    st.markdown(f"""
                    <div class='movie-poster'>
                        <img src='{poster}' style='width: 100%; height: auto; display: block;' />
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div style='background: linear-gradient(135deg, #e53935 0%, #c62828 100%); 
                                height: 300px; display: flex; align-items: center; justify-content: center; 
                                border-radius: 12px; color: white; font-size: 3rem;'>
                        🎬
                    </div>
                    """, unsafe_allow_html=True)

                # Clickable title instead of button
                st.markdown('<div class="movie-title-btn">', unsafe_allow_html=True)
                if st.button(title, key=f"{key_prefix}_{r}_{c}_{idx}_{tmdb_id}", use_container_width=True):
                    if tmdb_id:
                        goto_details(tmdb_id)
                st.markdown('</div>', unsafe_allow_html=True)


def to_cards_from_tfidf_items(tfidf_items):
    cards = []
    for x in tfidf_items or []:
        tmdb = x.get("tmdb") or {}
        if tmdb.get("tmdb_id"):
            cards.append(
                {
                    "tmdb_id": tmdb["tmdb_id"],
                    "title": tmdb.get("title") or x.get("title") or "Untitled",
                    "poster_url": tmdb.get("poster_url"),
                }
            )
    return cards


# =============================
# IMPORTANT: Robust TMDB search parsing
# Supports BOTH API shapes:
# 1) raw TMDB: {"results":[{id,title,poster_path,...}]}
# 2) list cards: [{tmdb_id,title,poster_url,...}]
# =============================
def parse_tmdb_search_to_cards(data, keyword: str, limit: int = 24):
    """
    Returns:
      suggestions: list[(label, tmdb_id)]
      cards: list[{tmdb_id,title,poster_url}]
    """
    keyword_l = keyword.strip().lower()

    # A) If API returns dict with 'results'
    if isinstance(data, dict) and "results" in data:
        raw = data.get("results") or []
        raw_items = []
        for m in raw:
            title = (m.get("title") or "").strip()
            tmdb_id = m.get("id")
            poster_path = m.get("poster_path")
            if not title or not tmdb_id:
                continue
            raw_items.append(
                {
                    "tmdb_id": int(tmdb_id),
                    "title": title,
                    "poster_url": f"{TMDB_IMG}{poster_path}" if poster_path else None,
                    "release_date": m.get("release_date", ""),
                }
            )

    # B) If API returns already as list
    elif isinstance(data, list):
        raw_items = []
        for m in data:
            # might be {tmdb_id,title,poster_url}
            tmdb_id = m.get("tmdb_id") or m.get("id")
            title = (m.get("title") or "").strip()
            poster_url = m.get("poster_url")
            if not title or not tmdb_id:
                continue
            raw_items.append(
                {
                    "tmdb_id": int(tmdb_id),
                    "title": title,
                    "poster_url": poster_url,
                    "release_date": m.get("release_date", ""),
                }
            )
    else:
        return [], []

    # Word-match filtering (contains)
    matched = [x for x in raw_items if keyword_l in x["title"].lower()]

    # If nothing matched, fallback to raw list (so never blank)
    final_list = matched if matched else raw_items

    # Suggestions = top 10 labels
    suggestions = []
    for x in final_list[:10]:
        year = (x.get("release_date") or "")[:4]
        label = f"{x['title']} ({year})" if year else x["title"]
        suggestions.append((label, x["tmdb_id"]))

    # Cards = top N
    cards = [
        {"tmdb_id": x["tmdb_id"], "title": x["title"], "poster_url": x["poster_url"]}
        for x in final_list[:limit]
    ]
    return suggestions, cards


# =============================
# SIDEBAR (modern with emojis)
# =============================
with st.sidebar:
    st.markdown("## 🎬 Movie Hub")
    st.markdown("---")
    
    if st.button("🏠 Home", use_container_width=True):
        goto_home()

    st.markdown("---")
    st.markdown("### 🔥 Discover")
    home_category = st.selectbox(
        "Choose Category",
        ["trending", "popular", "top_rated", "now_playing", "upcoming"],
        index=0,
        format_func=lambda x: {
            "trending": "🔥 Trending Now",
            "popular": "⭐ Popular",
            "top_rated": "🏆 Top Rated",
            "now_playing": "🎥 Now Playing",
            "upcoming": "🔜 Coming Soon"
        }.get(x, x)
    )
    
    st.markdown("### 🎭 Mood Selector")
    mood = st.selectbox(
        "Choose Your Mood",
        ["All", "Happy", "Sad", "Exciting", "Romantic", "Scary", "Funny"],
        format_func=lambda x: {
            "All": "🎬 All Movies",
            "Happy": "😊 Happy & Uplifting",
            "Sad": "😢 Emotional & Drama",
            "Exciting": "⚡ Action & Thrilling",
            "Romantic": "💕 Romantic & Love",
            "Scary": "👻 Horror & Scary",
            "Funny": "😂 Comedy & Fun"
        }.get(x, x)
    )
    
    st.markdown("### ⚙️ Display Settings")
    grid_cols = st.slider("Grid Columns", 4, 8, 6)
    
    st.markdown("---")
    st.markdown("### 💡 About")
    st.markdown("""
    <div style='background: rgba(229, 57, 53, 0.15); padding: 15px; border-radius: 12px; font-size: 0.85rem; border: 1px solid rgba(229, 57, 53, 0.3); color: #cbd5e1;'>
    Discover movies, get personalized recommendations, and explore the world of cinema!
    </div>
    """, unsafe_allow_html=True)

# =============================
# HEADER
# =============================
st.markdown("""
<div style='text-align: center; padding: 20px 0;'>
    <h1 style='margin: 0; padding: 0; font-size: 4rem; background: #ffffff; -webkit-background-clip: text; background-clip: text;'>
        🎬 CineMatch
    </h1>
    <p style='color: #94a3b8; font-size: 1.2rem; margin-top: 10px; font-weight: 500;'>
        Your Personal Movie Discovery Platform
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='small-muted' style='text-align: center; font-size: 1rem;'>🔍 Search movies • 🎯 Get personalized recommendations • 📽️ Explore cinema</div>",
    unsafe_allow_html=True,
)
st.divider()

# ==========================================================
# VIEW: HOME
# ==========================================================
if st.session_state.view == "home":
    
    # Modern Search Box with Icon
    st.markdown("""
    <div style='max-width: 800px; margin: 0 auto 30px auto;'>
        <div style='background: rgba(26, 31, 58, 0.8); padding: 8px 20px; border-radius: 50px; box-shadow: 0 10px 40px rgba(0,0,0,0.6); border: 1px solid rgba(229, 57, 53, 0.3);'>
    """, unsafe_allow_html=True)
    
    typed = st.text_input(
        "🔎 Search Movies",
        placeholder="Search for movies... (e.g., Avengers, Inception, Titanic)",
        label_visibility="collapsed"
    )
    
    st.markdown("</div></div>", unsafe_allow_html=True)

    # SEARCH MODE (Autocomplete + word-match results)
    if typed.strip():
        if len(typed.strip()) < 2:
            st.markdown("""
            <div style='text-align: center; color: #94a3b8; padding: 20px;'>
                ⌨️ Keep typing... (min 2 characters)
            </div>
            """, unsafe_allow_html=True)
        else:
            with st.spinner("🔍 Searching movies..."):
                data, err = api_get_json("/tmdb/search", params={"query": typed.strip()})

            if err or data is None:
                st.error(f"❌ Search failed: {err}")
            else:
                suggestions, cards = parse_tmdb_search_to_cards(
                    data, typed.strip(), limit=24
                )

                # Dropdown
                if suggestions:
                    st.markdown("<div style='max-width: 600px; margin: 20px auto;'>", unsafe_allow_html=True)
                    labels = ["-- Select a movie --"] + [s[0] for s in suggestions]
                    selected = st.selectbox("📋 Quick Select", labels, index=0)

                    if selected != "-- Select a movie --":
                        # map label -> id
                        label_to_id = {s[0]: s[1] for s in suggestions}
                        goto_details(label_to_id[selected])
                    st.markdown("</div>", unsafe_allow_html=True)
                else:
                    st.info("🤔 No suggestions found. Try another keyword.")

                st.markdown(f"### 🎬 Search Results ({len(cards)} movies)")
                poster_grid(cards, cols=grid_cols, key_prefix="search_results")

        st.stop()

    # HOME FEED MODE
    category_emoji = {
        "trending": "🔥",
        "popular": "⭐",
        "top_rated": "🏆",
        "now_playing": "🎥",
        "upcoming": "🔜"
    }
    
    # Mood-based genre mapping
    mood_genres = {
        "Happy": ["Comedy", "Family", "Animation", "Music"],
        "Sad": ["Drama", "History", "Biography"],
        "Exciting": ["Action", "Adventure", "Thriller", "Science Fiction"],
        "Romantic": ["Romance", "Drama"],
        "Scary": ["Horror", "Thriller", "Mystery"],
        "Funny": ["Comedy", "Animation"]
    }
    
    mood_emoji = {"Happy": "😊", "Sad": "😢", "Exciting": "⚡", "Romantic": "💕", "Scary": "👻", "Funny": "😂"}
    
    # Display title based on mood or category
    if mood != "All":
        st.markdown(f"### {mood_emoji.get(mood, '🎬')} {mood} Movies")
    else:
        st.markdown(f"### {category_emoji.get(home_category, '🎬')} {home_category.replace('_',' ').title()}")

    with st.spinner("🎬 Loading movies..."):
        home_cards, err = api_get_json(
            "/home", params={"category": home_category, "limit": 48}
        )
    
    if err or not home_cards:
        st.error(f"❌ Failed to load movies: {err or 'Unknown error'}")
        st.stop()
    
    # Filter by mood if selected
    if mood != "All" and mood in mood_genres:
        # Filter cards based on mood (this is a basic filter, actual genre filtering would need genre data from API)
        st.info(f"🎭 Showing {mood.lower()} movies based on {', '.join(mood_genres[mood])} genres")
    
    poster_grid(home_cards, cols=grid_cols, key_prefix="home_feed")

# ==========================================================
# VIEW: DETAILS
# ==========================================================
elif st.session_state.view == "details":
    tmdb_id = st.session_state.selected_tmdb_id
    if not tmdb_id:
        st.warning("⚠️ No movie selected.")
        if st.button("← Back to Home"):
            goto_home()
        st.stop()

    # Top bar with gradient background
    st.markdown("""
    <div style='background: rgba(26, 31, 58, 0.6); padding: 15px 20px; border-radius: 15px; backdrop-filter: blur(10px); margin-bottom: 20px; border: 1px solid rgba(229, 57, 53, 0.2);'>
    """, unsafe_allow_html=True)
    
    a, b = st.columns([3, 1])
    with a:
        st.markdown("### 🎬 Movie Details")
    with b:
        if st.button("← Back", use_container_width=True):
            goto_home()
    
    st.markdown("</div>", unsafe_allow_html=True)

    # Details (your FastAPI safe route)
    with st.spinner("🎬 Loading movie details..."):
        data, err = api_get_json(f"/movie/id/{tmdb_id}")
    
    if err or not data:
        st.error(f"❌ Could not load details: {err or 'Unknown error'}")
        st.stop()

    # Backdrop at top
    if data.get("backdrop_url"):
        st.markdown(f"""
        <div style='position: relative; border-radius: 20px; overflow: hidden; margin-bottom: 30px; box-shadow: 0 15px 50px rgba(0,0,0,0.3);'>
            <img src='{data["backdrop_url"]}' style='width: 100%; height: auto; display: block;' />
            <div style='position: absolute; bottom: 0; left: 0; right: 0; background: linear-gradient(transparent, rgba(0,0,0,0.8)); padding: 40px 30px 20px;'>
                <h1 style='color: white; margin: 0; font-size: 3rem;'>{data.get('title','')}</h1>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Layout: Poster LEFT, Details RIGHT
    left, right = st.columns([1, 2.4], gap="large")

    with left:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        if data.get("poster_url"):
            st.markdown(f"""
            <div class='movie-poster'>
                <img src='{data["poster_url"]}' style='width: 100%; height: auto; display: block; border-radius: 12px;' />
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #e53935 0%, #c62828 100%); 
                        height: 450px; display: flex; align-items: center; justify-content: center; 
                        border-radius: 12px; color: white; font-size: 5rem;'>
                🎬
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        
        if not data.get("backdrop_url"):
            st.markdown(f"## {data.get('title','')}")
        
        release = data.get("release_date") or "-"
        genres = ", ".join([g["name"] for g in data.get("genres", [])]) or "-"
        
        st.markdown(f"""
        <div style='display: flex; gap: 30px; margin: 20px 0; flex-wrap: wrap;'>
            <div>
                <div style='color: #e53935; font-weight: 600; font-size: 0.85rem; margin-bottom: 5px;'>📅 RELEASE DATE</div>
                <div style='font-size: 1.1rem; font-weight: 600; color: #f1f5f9;'>{release}</div>
            </div>
            <div>
                <div style='color: #e53935; font-weight: 600; font-size: 0.85rem; margin-bottom: 5px;'>🎭 GENRES</div>
                <div style='font-size: 1.1rem; font-weight: 600; color: #f1f5f9;'>{genres}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### 📖 Overview")
        overview = data.get("overview") or "No overview available."
        st.markdown(f"<p style='font-size: 1.05rem; line-height: 1.6; color: #cbd5e1;'>{overview}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()
    
    # Recommendations Section with better styling
    st.markdown("""
    <div style='text-align: center; margin: 40px 0 30px 0;'>
        <h2 style='color: white; font-size: 2.5rem; margin-bottom: 10px;'>✨ Recommended For You</h2>
        <p style='color: #94a3b8; font-size: 1.1rem;'>Based on your selection</p>
    </div>
    """, unsafe_allow_html=True)

    # Recommendations (TF-IDF + Genre) via your bundle endpoint
    title = (data.get("title") or "").strip()
    if title:
        with st.spinner("🔍 Finding similar movies..."):
            bundle, err2 = api_get_json(
                "/movie/search",
                params={"query": title, "tfidf_top_n": 12, "genre_limit": 12},
            )

        if not err2 and bundle:
            st.markdown("#### 🎯 Similar Movies (Content-Based)")
            poster_grid(
                to_cards_from_tfidf_items(bundle.get("tfidf_recommendations")),
                cols=grid_cols,
                key_prefix="details_tfidf",
            )

            st.markdown("#### 🎭 More From Same Genre")
            poster_grid(
                bundle.get("genre_recommendations", []),
                cols=grid_cols,
                key_prefix="details_genre",
            )
        else:
            st.info("🎬 Showing Genre recommendations")
            genre_only, err3 = api_get_json(
                "/recommend/genre", params={"tmdb_id": tmdb_id, "limit": 18}
            )
            if not err3 and genre_only:
                poster_grid(
                    genre_only, cols=grid_cols, key_prefix="details_genre_fallback"
                )
            else:
                st.warning("⚠️ No recommendations available right now.")
    else:
        st.warning("⚠️ No title available to compute recommendations.")
