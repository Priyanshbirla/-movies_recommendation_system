import requests
import streamlit as st

API_BASE = "https://movie-rec-466x.onrender.com"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"

st.set_page_config(
    page_title="CineRec",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CRITICAL: target Streamlit's real internal class names ──
st.markdown("""
<style>
/* hide streamlit UI chrome */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
[data-testid="stSidebar"] { display: none !important; }

/* REMOVE all default padding/margin from Streamlit's wrappers */
.main > div { padding: 0 !important; }
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
    margin: 0 !important;
}
[data-testid="stAppViewContainer"] { padding: 0 !important; }
[data-testid="stVerticalBlock"] { gap: 0 !important; }

/* dark background everywhere */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
.main {
    background: #121212 !important;
}

/* ── NAVBAR ── */
.cine-nav {
    background: #0d0d0d;
    border-bottom: 3px solid #e50914;
    padding: 0 1.5rem;
    display: flex;
    align-items: center;
    gap: 1.5rem;
    height: 54px;
    width: 100%;
}
.cine-logo {
    font-size: 22px;
    font-weight: 900;
    color: #e50914;
    letter-spacing: -1px;
    flex-shrink: 0;
}
.cine-nav-links {
    display: flex;
    gap: 0;
    height: 100%;
}
.cine-nav-link {
    color: #ccc;
    font-size: 13px;
    font-weight: 500;
    padding: 0 16px;
    height: 100%;
    display: flex;
    align-items: center;
    cursor: pointer;
    border-bottom: 3px solid transparent;
    margin-bottom: -3px;
    white-space: nowrap;
}
.cine-nav-link:hover { color: #fff; border-bottom-color: #e50914; }

/* ── HERO SEARCH BANNER ── */
.cine-hero {
    background: linear-gradient(135deg, #0d0d0d 0%, #1a0000 100%);
    padding: 2.5rem 1.5rem 2rem;
    text-align: center;
    border-bottom: 1px solid #222;
    width: 100%;
}
.cine-hero h1 {
    color: #fff;
    font-size: 2.4rem;
    font-weight: 900;
    margin: 0 0 6px;
    letter-spacing: -1px;
}
.cine-hero h1 em { color: #e50914; font-style: normal; }
.cine-hero p { color: #777; font-size: 14px; margin: 0; }

/* ── dark search input ── */
[data-testid="stTextInput"] > div > div > input {
    background: #1e1e1e !important;
    color: #fff !important;
    border: 1.5px solid #333 !important;
    border-radius: 8px !important;
    font-size: 15px !important;
    padding: 12px 16px !important;
    caret-color: #e50914 !important;
}
[data-testid="stTextInput"] > div > div > input:focus {
    border-color: #e50914 !important;
    box-shadow: 0 0 0 3px rgba(229,9,20,0.15) !important;
}
[data-testid="stTextInput"] > div > div > input::placeholder { color: #555 !important; }
[data-testid="stTextInput"] label { display: none !important; }

/* ── dark selectbox ── */
[data-testid="stSelectbox"] > label { color: #aaa !important; font-size: 13px !important; }
[data-testid="stSelectbox"] > div > div {
    background: #1e1e1e !important;
    color: #fff !important;
    border-color: #333 !important;
}

/* ── CATEGORY TAB BAR ── */
.cine-catbar {
    background: #1a1a1a;
    border-bottom: 1px solid #222;
    display: flex;
    gap: 0;
    width: 100%;
    overflow-x: auto;
    padding: 0 1.5rem;
}
.cine-catbar::-webkit-scrollbar { display: none; }
.cine-cattab {
    color: #888;
    font-size: 13px;
    font-weight: 600;
    padding: 13px 18px;
    cursor: pointer;
    white-space: nowrap;
    border-bottom: 3px solid transparent;
    transition: color 0.15s;
}
.cine-cattab:hover { color: #fff; }
.cine-cattab.on { color: #e50914; border-bottom-color: #e50914; }

/* ── HIDE the real Streamlit category buttons (they only serve as click handlers) ── */
.cat-btn-row { overflow: hidden; height: 0; opacity: 0; pointer-events: none; position: absolute; }

/* ── STATS STRIP ── */
.cine-stats {
    background: #0d0d0d;
    border-bottom: 1px solid #1e1e1e;
    padding: 10px 1.5rem;
    display: flex;
    gap: 2rem;
    align-items: center;
    width: 100%;
}
.cine-stat { display: flex; align-items: center; gap: 10px; }
.cine-stat .n { font-size: 20px; font-weight: 800; color: #e50914; }
.cine-stat .l { font-size: 12px; color: #666; }

/* ── SECTION HEADER ── */
.cine-sechdr {
    padding: 1.25rem 1.5rem 0.75rem;
    background: #121212;
    display: flex;
    align-items: center;
    gap: 10px;
    width: 100%;
}
.cine-sechdr-title {
    font-size: 20px;
    font-weight: 800;
    color: #fff;
}
.cine-sechdr-title em { color: #e50914; font-style: normal; }

/* ── MOVIE GRID WRAPPER ── */
.cine-grid-bg { background: #121212; padding: 0 1.5rem 2.5rem; width: 100%; }

/* ── MOVIE CARD ── */
.cine-card {
    background: #1a1a1a;
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid #222;
    transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
    cursor: pointer;
    position: relative;
}
.cine-card:hover {
    transform: translateY(-5px) scale(1.01);
    border-color: #e50914;
    box-shadow: 0 8px 30px rgba(229,9,20,0.25);
}
.cine-card img {
    width: 100%;
    aspect-ratio: 2/3;
    object-fit: cover;
    display: block;
}
.cine-card .no-img {
    width: 100%;
    aspect-ratio: 2/3;
    background: #222;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 38px;
}
.cine-card .rat {
    position: absolute;
    top: 7px;
    left: 7px;
    background: rgba(0,0,0,0.85);
    color: #f5c518;
    font-size: 11px;
    font-weight: 800;
    padding: 3px 7px;
    border-radius: 5px;
}
.cine-card .info { padding: 9px 10px 11px; }
.cine-card .tt {
    font-size: 12px;
    font-weight: 600;
    color: #eee;
    line-height: 1.35;
    overflow: hidden;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
}
.cine-card .yr { font-size: 11px; color: #666; margin-top: 4px; }

/* ── card open button ── */
[data-testid="stVerticalBlock"] div.stButton button {
    background: transparent !important;
    border: 1px solid #2a2a2a !important;
    color: #888 !important;
    border-radius: 6px !important;
    font-size: 11px !important;
    padding: 4px 0 !important;
    margin-top: 3px !important;
    width: 100% !important;
    transition: all 0.15s !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
}
[data-testid="stVerticalBlock"] div.stButton button:hover {
    background: #e50914 !important;
    border-color: #e50914 !important;
    color: #fff !important;
}

/* ── DETAIL PAGE ── */
.cine-detail { background: #121212; padding: 1.5rem 1.5rem 3rem; width: 100%; min-height: 100vh; }
.cine-back { color: #e50914 !important; font-size: 14px !important; font-weight: 600 !important; }

.cine-dtitle { font-size: 30px; font-weight: 900; color: #fff; margin: 0 0 4px; line-height: 1.2; }
.cine-dtagline { font-size: 14px; color: #777; font-style: italic; margin: 0 0 14px; }

.cine-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 5px;
    font-size: 12px;
    font-weight: 700;
    margin: 2px 4px 2px 0;
}
.bg-genre  { background: #222; color: #ccc; border: 1px solid #333; }
.bg-year   { background: #0d2d0d; color: #4caf50; }
.bg-rat    { background: #2d1f00; color: #f5c518; }
.bg-rt     { background: #0d1f2d; color: #4fc3f7; }

.cine-dstats { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 1.25rem; }
.cine-ds {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 8px;
    padding: 12px 20px;
    text-align: center;
    min-width: 85px;
}
.cine-ds .n { font-size: 22px; font-weight: 900; color: #e50914; }
.cine-ds .l { font-size: 11px; color: #666; margin-top: 2px; }

/* ── REC SECTION ── */
.cine-rec {
    background: #1a1a1a;
    border: 1px solid #222;
    border-radius: 10px;
    padding: 1.25rem 1.25rem;
    margin-bottom: 1.25rem;
}
.cine-rec-title {
    font-size: 16px;
    font-weight: 800;
    color: #fff;
    margin-bottom: 1rem;
}
.cine-rec-scroll { display: flex; gap: 10px; overflow-x: auto; padding-bottom: 8px; }
.cine-rec-scroll::-webkit-scrollbar { height: 4px; }
.cine-rec-scroll::-webkit-scrollbar-thumb { background: #333; border-radius: 99px; }
.cine-rcard {
    flex-shrink: 0;
    width: 95px;
    border-radius: 7px;
    overflow: hidden;
    background: #222;
    border: 1px solid #2a2a2a;
    transition: border-color 0.15s;
}
.cine-rcard:hover { border-color: #e50914; }
.cine-rcard img { width: 100%; aspect-ratio: 2/3; object-fit: cover; display: block; }
.cine-rcard .rn { font-size: 10px; padding: 5px 6px; color: #bbb; line-height: 1.3;
    overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }
.cine-rcard .rnp { width: 100%; aspect-ratio: 2/3; background: #2a2a2a; display: flex; align-items: center; justify-content: center; font-size: 20px; }

/* ── rec open buttons ── */
.rec-btns div.stButton button {
    background: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
    color: #666 !important;
    border-radius: 5px !important;
    font-size: 10px !important;
    padding: 3px 0 !important;
    margin-top: 2px !important;
    width: 100% !important;
}
.rec-btns div.stButton button:hover {
    background: #e50914 !important;
    border-color: #e50914 !important;
    color: #fff !important;
}

/* ── divider dark ── */
hr { border-color: #222 !important; }

/* ── spinner ── */
.stSpinner > div { color: #e50914 !important; }

/* ── error/info boxes ── */
[data-testid="stAlert"] { border-radius: 8px !important; }
</style>
""", unsafe_allow_html=True)

# ── SESSION STATE ────────────────────────────────────────
for k, v in [("view","home"),("tmdb_id",None),("category","trending")]:
    if k not in st.session_state:
        st.session_state[k] = v

def go_home():
    st.session_state.view    = "home"
    st.session_state.tmdb_id = None

def go_detail(tid):
    st.session_state.view    = "details"
    st.session_state.tmdb_id = int(tid)

# ── API ──────────────────────────────────────────────────
@st.cache_data(ttl=60)
def api(path, **params):
    try:
        r = requests.get(f"{API_BASE}{path}", params=params or None, timeout=25)
        return (r.json(), None) if r.status_code < 400 else (None, f"HTTP {r.status_code}")
    except Exception as e:
        return None, str(e)

def parse_search(data, kw, limit=24):
    kl, raw = kw.strip().lower(), []
    if isinstance(data, dict) and "results" in data:
        for m in data["results"] or []:
            tid  = m.get("id")
            title= (m.get("title") or "").strip()
            pp   = m.get("poster_path")
            if tid and title:
                raw.append({"tmdb_id":int(tid),"title":title,
                            "poster_url":f"{TMDB_IMG}{pp}" if pp else None,
                            "release_date":m.get("release_date",""),
                            "vote_average":m.get("vote_average",0)})
    elif isinstance(data, list):
        for m in data:
            tid  = m.get("tmdb_id") or m.get("id")
            title= (m.get("title") or "").strip()
            if tid and title:
                raw.append({"tmdb_id":int(tid),"title":title,
                            "poster_url":m.get("poster_url"),
                            "release_date":m.get("release_date",""),
                            "vote_average":m.get("vote_average",0)})
    matched = [x for x in raw if kl in x["title"].lower()]
    final   = matched or raw
    suggs   = []
    for x in final[:10]:
        yr = (x.get("release_date") or "")[:4]
        suggs.append((f"{x['title']} ({yr})" if yr else x["title"], x["tmdb_id"]))
    return suggs, final[:limit]

def tfidf_cards(items):
    out = []
    for x in items or []:
        t = x.get("tmdb") or {}
        if t.get("tmdb_id"):
            out.append({"tmdb_id":t["tmdb_id"],"title":t.get("title") or x.get("title",""),
                        "poster_url":t.get("poster_url"),"vote_average":t.get("vote_average",0)})
    return out

# ── POSTER GRID (pure Streamlit columns + HTML card visual) ──
def poster_grid(cards, cols=6, prefix="g"):
    if not cards:
        st.markdown('<p style="color:#555;padding:1rem 0">No movies found.</p>', unsafe_allow_html=True)
        return
    st.markdown('<div class="cine-grid-bg">', unsafe_allow_html=True)
    for row_start in range(0, len(cards), cols):
        row     = cards[row_start:row_start+cols]
        st_cols = st.columns(cols)
        for j, m in enumerate(row):
            with st_cols[j]:
                tid    = m.get("tmdb_id")
                title  = m.get("title","Untitled")
                poster = m.get("poster_url")
                yr     = (m.get("release_date") or "")[:4]
                rating = m.get("vote_average") or 0
                img    = (f'<img src="{poster}" alt="{title}" loading="lazy">'
                          if poster else '<div class="no-img">🎬</div>')
                rat_b  = f'<div class="rat">★ {rating:.1f}</div>' if rating else ""
                st.markdown(f"""
                <div class="cine-card">
                  {img}{rat_b}
                  <div class="info">
                    <div class="tt">{title}</div>
                    <div class="yr">{yr}</div>
                  </div>
                </div>""", unsafe_allow_html=True)
                if tid and st.button("▶ Open", key=f"{prefix}_{row_start}_{j}_{tid}", use_container_width=True):
                    go_detail(tid)
                    st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
# NAVBAR – always shown
# ════════════════════════════════════════════════════════
st.markdown("""
<div class="cine-nav">
  <div class="cine-logo">🎬 CINEREC</div>
  <div class="cine-nav-links">
    <div class="cine-nav-link">Movies</div>
    <div class="cine-nav-link">TV Shows</div>
    <div class="cine-nav-link">Top Charts</div>
    <div class="cine-nav-link">New Releases</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
# HOME VIEW
# ════════════════════════════════════════════════════════
if st.session_state.view == "home":

    # hero
    st.markdown("""
    <div class="cine-hero">
      <h1>Your Personal <em>Movie Universe</em></h1>
      <p>Discover films · AI-powered recommendations · Build your watchlist</p>
    </div>
    """, unsafe_allow_html=True)

    # search input — full width via columns
    c1, c2, c3 = st.columns([0.5, 3, 0.5])
    with c2:
        typed = st.text_input("s", placeholder="🔍  Search: Avengers, KGF, Interstellar…",
                              label_visibility="collapsed", key="search_input")

    # ── CATEGORY BAR ──
    cats = {
        "trending":    ("🔥", "Trending"),
        "popular":     ("⭐", "Popular"),
        "top_rated":   ("🏆", "Top Rated"),
        "now_playing": ("🎬", "Now Playing"),
        "upcoming":    ("📅", "Upcoming"),
    }
    cur = st.session_state.category

    # HTML visual bar
    bar = '<div class="cine-catbar">'
    for k, (icon, label) in cats.items():
        cls = "cine-cattab on" if k == cur else "cine-cattab"
        bar += f'<div class="{cls}">{icon} {label}</div>'
    bar += '</div>'
    st.markdown(bar, unsafe_allow_html=True)

    # Real Streamlit buttons — hidden via CSS (.cat-btn-row), still clickable
    st.markdown('<div class="cat-btn-row">', unsafe_allow_html=True)
    btn_cols = st.columns(len(cats))
    for i, (k, (icon, label)) in enumerate(cats.items()):
        with btn_cols[i]:
            if st.button(f"{icon} {label}", key=f"cat_{k}", use_container_width=True):
                st.session_state.category = k
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # ── SEARCH MODE ──
    if typed.strip():
        if len(typed.strip()) < 2:
            st.markdown('<p style="color:#666;padding:0.5rem 1.5rem">Type at least 2 characters…</p>', unsafe_allow_html=True)
            st.stop()

        with st.spinner("Searching…"):
            data, err = api("/tmdb/search", query=typed.strip())
        if err or data is None:
            st.error(f"Search error: {err}")
            st.stop()

        suggs, cards = parse_search(data, typed.strip())

        if suggs:
            sc1, sc2, sc3 = st.columns([0.5, 3, 0.5])
            with sc2:
                labels = ["— select a title —"] + [s[0] for s in suggs]
                chosen = st.selectbox("Suggestions", labels, key="sugg_sel")
                if chosen != "— select a title —":
                    go_detail({s[0]: s[1] for s in suggs}[chosen])
                    st.rerun()

        st.markdown(f"""
        <div class="cine-stats">
          <div class="cine-stat"><span class="n">{len(cards)}</span><span class="l">results</span></div>
        </div>
        <div class="cine-sechdr">
          <div class="cine-sechdr-title">Results for "<em>{typed}</em>"</div>
        </div>
        """, unsafe_allow_html=True)

        poster_grid(cards, cols=6, prefix="sr")
        st.stop()

    # ── HOME FEED ──
    with st.spinner("Loading…"):
        home_cards, err = api("/home", category=cur, limit=24)

    if err or not home_cards:
        st.error(f"Feed error: {err or 'Empty response'}")
        st.stop()

    rated = [m for m in home_cards if m.get("vote_average")]
    avg   = sum(m["vote_average"] for m in rated) / len(rated) if rated else 0
    icon, label = cats[cur]

    st.markdown(f"""
    <div class="cine-stats">
      <div class="cine-stat"><span class="n">{len(home_cards)}</span><span class="l">movies</span></div>
      <div class="cine-stat"><span class="n">{avg:.1f}</span><span class="l">avg rating</span></div>
    </div>
    <div class="cine-sechdr">
      <div class="cine-sechdr-title">{icon} <em>{label}</em> Movies</div>
    </div>
    """, unsafe_allow_html=True)

    poster_grid(home_cards, cols=6, prefix="hf")


# ════════════════════════════════════════════════════════
# DETAIL VIEW
# ════════════════════════════════════════════════════════
elif st.session_state.view == "details":
    tmdb_id = st.session_state.tmdb_id
    st.markdown('<div class="cine-detail">', unsafe_allow_html=True)

    if st.button("← Back to Home", key="back_btn"):
        go_home()
        st.rerun()

    if not tmdb_id:
        st.warning("No movie selected.")
        st.stop()

    with st.spinner("Loading movie…"):
        data, err = api(f"/movie/id/{tmdb_id}")
    if err or not data:
        st.error(f"Could not load: {err}")
        st.stop()

    title    = data.get("title","Untitled")
    overview = data.get("overview","No overview available.")
    release  = data.get("release_date","") or ""
    year     = release[:4] or "—"
    poster   = data.get("poster_url","") or ""
    backdrop = data.get("backdrop_url","") or ""
    genres   = data.get("genres") or []
    rating   = data.get("vote_average") or 0
    runtime  = data.get("runtime") or 0
    tagline  = data.get("tagline","") or ""
    votes    = data.get("vote_count") or 0

    # backdrop
    if backdrop:
        st.markdown(
            f'<div style="border-radius:10px;overflow:hidden;margin-bottom:1.5rem;max-height:300px;position:relative">'
            f'<img src="{backdrop}" style="width:100%;object-fit:cover;display:block">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(to right,rgba(0,0,0,0.9),transparent 55%)"></div>'
            f'</div>', unsafe_allow_html=True)

    left, right = st.columns([1, 2.6], gap="large")
    with left:
        if poster:
            st.image(poster, use_column_width=True)
        else:
            st.markdown('<div style="background:#1e1e1e;border-radius:8px;aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;font-size:52px">🎬</div>', unsafe_allow_html=True)

    with right:
        st.markdown(f'<div class="cine-dtitle">{title}</div>', unsafe_allow_html=True)
        if tagline:
            st.markdown(f'<div class="cine-dtagline">"{tagline}"</div>', unsafe_allow_html=True)

        gbadges = "".join(f'<span class="cine-badge bg-genre">{g["name"]}</span>' for g in genres)
        st.markdown(f"""
        <div style="margin-bottom:12px">
          {gbadges}
          <span class="cine-badge bg-year">📅 {year}</span>
          {'<span class="cine-badge bg-rat">★ ' + f'{rating:.1f}/10</span>' if rating else ''}
          {'<span class="cine-badge bg-rt">⏱ ' + str(runtime) + ' min</span>' if runtime else ''}
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f'<p style="color:#bbb;font-size:14px;line-height:1.8;margin:0 0 0">{overview}</p>', unsafe_allow_html=True)

        ds = ""
        if rating:  ds += f'<div class="cine-ds"><div class="n">★ {rating:.1f}</div><div class="l">Rating</div></div>'
        if votes:   ds += f'<div class="cine-ds"><div class="n">{votes:,}</div><div class="l">Votes</div></div>'
        if runtime: ds += f'<div class="cine-ds"><div class="n">{runtime}</div><div class="l">Minutes</div></div>'
        ds += f'<div class="cine-ds"><div class="n">{year}</div><div class="l">Released</div></div>'
        st.markdown(f'<div class="cine-dstats">{ds}</div>', unsafe_allow_html=True)

    st.markdown('<hr style="margin:1.5rem 0">', unsafe_allow_html=True)

    # recommendations
    if title.strip():
        with st.spinner("Finding recommendations…"):
            bundle, _ = api("/movie/search", query=title, tfidf_top_n=12, genre_limit=12)

        tfidf_items = tfidf_cards((bundle or {}).get("tfidf_recommendations", []))
        genre_items = (bundle or {}).get("genre_recommendations", [])
        if not genre_items:
            gr, _ = api("/recommend/genre", tmdb_id=tmdb_id, limit=12)
            genre_items = gr or []

        def rec_block(items, section_key, section_title):
            if not items:
                return
            scroll = '<div class="cine-rec-scroll">'
            for m in items:
                p   = m.get("poster_url")
                img = f'<img src="{p}" alt="{m.get("title","")}" loading="lazy">' if p else '<div class="rnp">🎬</div>'
                scroll += f'<div class="cine-rcard">{img}<div class="rn">{m.get("title","")}</div></div>'
            scroll += '</div>'
            st.markdown(f'<div class="cine-rec"><div class="cine-rec-title">{section_title}</div>{scroll}</div>', unsafe_allow_html=True)
            visible = items[:12]
            st.markdown('<div class="rec-btns">', unsafe_allow_html=True)
            bc = st.columns(len(visible))
            for i, m in enumerate(visible):
                if m.get("tmdb_id"):
                    with bc[i]:
                        if st.button("▶", key=f"{section_key}_{m['tmdb_id']}", help=m.get("title",""), use_container_width=True):
                            go_detail(m["tmdb_id"])
                            st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        rec_block(tfidf_items, "tr", "🤖 AI-Matched Similar Movies")
        rec_block(genre_items, "gr", "🎭 More Like This")

        if not tfidf_items and not genre_items:
            st.markdown('<p style="color:#555">No recommendations available.</p>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)