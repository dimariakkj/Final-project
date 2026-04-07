import streamlit as st
 
st.set_page_config(
    page_title="MirrorMinds Foundation",
    page_icon="🪞",
    layout="wide",
    initial_sidebar_state="collapsed"
)
 
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');
 
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
 
.stApp {
    background-color: #F5F8FF;
}
 
[data-testid="stHeader"] {
    background: transparent;
}
 
[data-testid="stSidebar"] {
    display: none;
}
 
#MainMenu, footer, header { visibility: hidden; }
 
.nav-container {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 1.2rem 0 1.2rem;
    border-bottom: 1px solid #C5D8F0;
    margin-bottom: 0;
}
.nav-logo {
    font-family: 'DM Serif Display', serif;
    font-size: 1.25rem;
    color: #0A1F3C;
    letter-spacing: -0.02em;
}
.nav-links {
    display: flex;
    gap: 2rem;
}
.nav-link {
    font-size: 0.85rem;
    color: #6B8BAF;
    text-decoration: none;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    font-weight: 400;
}
 
.hero-section {
    padding: 5rem 0 4rem;
    border-bottom: 1px solid #C5D8F0;
}
.hero-tag {
    display: inline-block;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #185FA5;
    background: #E6F1FB;
    padding: 5px 14px;
    border-radius: 2px;
    margin-bottom: 1.5rem;
    font-weight: 500;
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: clamp(2.8rem, 6vw, 5rem);
    color: #0A1F3C;
    line-height: 1.05;
    letter-spacing: -0.03em;
    margin-bottom: 1.5rem;
    max-width: 700px;
}
.hero-title em {
    font-style: italic;
    color: #185FA5;
}
.hero-desc {
    font-size: 1.05rem;
    color: #4A6A8A;
    line-height: 1.8;
    max-width: 520px;
    font-weight: 300;
    margin-bottom: 2.5rem;
}
.hero-stats {
    display: flex;
    gap: 3rem;
    padding-top: 2rem;
    border-top: 1px solid #C5D8F0;
}
.stat-item { text-align: left; }
.stat-num {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: #0A1F3C;
    line-height: 1;
    margin-bottom: 4px;
}
.stat-label {
    font-size: 0.75rem;
    color: #6B8BAF;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
 
.section {
    padding: 4rem 0;
    border-bottom: 1px solid #C5D8F0;
}
.section-label {
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #185FA5;
    font-weight: 500;
    margin-bottom: 0.75rem;
}
.section-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: #0A1F3C;
    letter-spacing: -0.02em;
    margin-bottom: 0.75rem;
    line-height: 1.2;
}
.section-sub {
    font-size: 0.95rem;
    color: #6B8BAF;
    line-height: 1.7;
    max-width: 480px;
    font-weight: 300;
    margin-bottom: 2.5rem;
}

/* TWO-COLUMN LAYOUT */
.two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3rem;
    align-items: start;
}
.two-col-text {
    font-size: 0.92rem;
    color: #4A6A8A;
    line-height: 1.85;
    font-weight: 300;
}
.two-col-text p { margin-bottom: 1rem; }

/* HIGHLIGHT BOX */
.highlight-box {
    background: #0A1F3C;
    border-radius: 4px;
    padding: 2rem;
    color: #E6F1FB;
}
.highlight-box .hl-label {
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #378ADD;
    font-weight: 500;
    margin-bottom: 0.6rem;
}
.highlight-box .hl-title {
    font-family: 'DM Serif Display', serif;
    font-size: 1.5rem;
    color: #E6F1FB;
    margin-bottom: 0.75rem;
    line-height: 1.25;
}
.highlight-box .hl-text {
    font-size: 0.85rem;
    color: #85B7EB;
    line-height: 1.8;
    font-weight: 300;
}

/* VISION MISSION */
.vm-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5rem;
    margin-bottom: 2.5rem;
}
.vm-card {
    padding: 2rem;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    background: #fff;
}
.vm-card-label {
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #185FA5;
    font-weight: 500;
    margin-bottom: 0.6rem;
}
.vm-card-text {
    font-size: 0.95rem;
    color: #0A1F3C;
    line-height: 1.75;
    font-weight: 400;
}

/* EI PILLARS */
.pillars-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    margin-top: 1.5rem;
}
.pillar-card {
    background: #E6F1FB;
    border-radius: 4px;
    padding: 1.25rem 1.5rem;
    display: flex;
    align-items: flex-start;
    gap: 1rem;
}
.pillar-num {
    font-family: 'DM Serif Display', serif;
    font-size: 1.8rem;
    color: #B5D4F4;
    line-height: 1;
    flex-shrink: 0;
}
.pillar-title {
    font-size: 0.85rem;
    font-weight: 500;
    color: #0A1F3C;
    margin-bottom: 0.25rem;
}
.pillar-desc {
    font-size: 0.78rem;
    color: #4A6A8A;
    line-height: 1.6;
    font-weight: 300;
}

/* PLAY ROLE CARDS */
.play-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
    margin-top: 1.5rem;
}
.play-card {
    padding: 1.75rem;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    background: #fff;
}
.play-card-icon {
    font-size: 1.4rem;
    margin-bottom: 0.75rem;
    display: block;
}
.play-card-title {
    font-size: 0.9rem;
    font-weight: 500;
    color: #0A1F3C;
    margin-bottom: 0.4rem;
}
.play-card-text {
    font-size: 0.8rem;
    color: #6B8BAF;
    line-height: 1.65;
    font-weight: 300;
}

/* STEPS */
.steps-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 1px;
    background: #C5D8F0;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    overflow: hidden;
}
.step-card {
    background: #F5F8FF;
    padding: 1.75rem 1.25rem;
    transition: background 0.2s;
}
.step-card:hover { background: #EBF2FB; }
.step-number {
    font-family: 'DM Serif Display', serif;
    font-size: 2rem;
    color: #C5D8F0;
    line-height: 1;
    margin-bottom: 1rem;
}
.step-title {
    font-size: 0.85rem;
    font-weight: 500;
    color: #0A1F3C;
    margin-bottom: 0.5rem;
    letter-spacing: 0.02em;
}
.step-desc {
    font-size: 0.8rem;
    color: #6B8BAF;
    line-height: 1.6;
    font-weight: 300;
}
 
.results-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
    margin-bottom: 3rem;
}
.result-card {
    padding: 1.75rem;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    background: #fff;
    transition: border-color 0.2s, transform 0.2s;
}
.result-card:hover {
    border-color: #185FA5;
    transform: translateY(-2px);
}
.result-icon {
    font-size: 1.5rem;
    margin-bottom: 1rem;
    display: block;
}
.result-name {
    font-size: 0.9rem;
    font-weight: 500;
    color: #0A1F3C;
    margin-bottom: 0.4rem;
}
.result-desc {
    font-size: 0.8rem;
    color: #6B8BAF;
    line-height: 1.6;
    font-weight: 300;
}
 
.testimonials-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
}
.testimonial-card {
    padding: 1.75rem;
    background: #0A1F3C;
    border-radius: 4px;
}
.testimonial-text {
    font-family: 'DM Serif Display', serif;
    font-size: 0.95rem;
    color: #E6F1FB;
    line-height: 1.7;
    margin-bottom: 1.25rem;
    font-style: italic;
}
.testimonial-author {
    font-size: 0.75rem;
    color: #378ADD;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    font-weight: 500;
}
 
.media-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1px;
    background: #C5D8F0;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    overflow: hidden;
}
.media-card {
    background: #F5F8FF;
    overflow: hidden;
}
.media-thumb {
    height: 180px;
    background: #EBF2FB;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 8px;
}
.media-icon { font-size: 2rem; opacity: 0.4; }
.media-placeholder {
    font-size: 0.7rem;
    color: #6B8BAF;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}
.media-info { padding: 1rem 1.25rem; }
.media-title {
    font-size: 0.85rem;
    font-weight: 500;
    color: #0A1F3C;
    margin-bottom: 3px;
}
.media-date {
    font-size: 0.75rem;
    color: #6B8BAF;
}
 
.contact-info-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
}
.contact-info-item {
    padding: 1.25rem;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    background: #fff;
}
.contact-info-label {
    font-size: 0.7rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #185FA5;
    font-weight: 500;
    margin-bottom: 0.4rem;
}
.contact-info-value {
    font-size: 0.85rem;
    color: #0A1F3C;
    font-weight: 400;
}
 
.stTextInput input, .stTextArea textarea, .stSelectbox select {
    border: 1px solid #C5D8F0 !important;
    border-radius: 4px !important;
    background: #fff !important;
    font-family: 'DM Sans', sans-serif !important;
    color: #0A1F3C !important;
    font-size: 0.9rem !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #185FA5 !important;
    box-shadow: none !important;
}
.stButton > button {
    background: #0A1F3C !important;
    color: #F5F8FF !important;
    border: none !important;
    border-radius: 4px !important;
    padding: 0.65rem 2rem !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
    font-weight: 500 !important;
    transition: background 0.2s !important;
}
.stButton > button:hover {
    background: #185FA5 !important;
}
 
.footer {
    padding: 2.5rem 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.footer-logo {
    font-family: 'DM Serif Display', serif;
    font-size: 1rem;
    color: #0A1F3C;
}
.footer-copy {
    font-size: 0.75rem;
    color: #6B8BAF;
}
 
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    border-bottom: 1px solid #C5D8F0;
    background: transparent;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    color: #6B8BAF !important;
    padding: 0.75rem 1.5rem !important;
    border-bottom: 2px solid transparent !important;
    background: transparent !important;
}
.stTabs [aria-selected="true"] {
    color: #0A1F3C !important;
    border-bottom: 2px solid #185FA5 !important;
}
.stTabs [data-baseweb="tab-highlight"] {
    background: transparent !important;
}

/* TEAM */
.team-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
}
.team-card {
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    background: #fff;
    overflow: hidden;
    transition: border-color 0.2s, transform 0.2s;
}
.team-card:hover {
    border-color: #185FA5;
    transform: translateY(-2px);
}
.team-avatar {
    height: 120px;
    background: #0A1F3C;
    display: flex;
    align-items: center;
    justify-content: center;
}
.team-avatar-initials {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: #378ADD;
    letter-spacing: -0.02em;
}
.team-info {
    padding: 1.25rem;
}
.team-name {
    font-size: 0.95rem;
    font-weight: 500;
    color: #0A1F3C;
    margin-bottom: 0.25rem;
}
.team-role {
    font-size: 0.75rem;
    color: #185FA5;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-weight: 500;
    margin-bottom: 0.6rem;
}
.team-bio {
    font-size: 0.78rem;
    color: #6B8BAF;
    line-height: 1.6;
    font-weight: 300;
}

/* AGE ADAPTED */
.age-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
}
.age-card {
    border-radius: 4px;
    overflow: hidden;
    border: 1px solid #C5D8F0;
}
.age-card-header {
    padding: 1.5rem;
    background: #0A1F3C;
}
.age-card-header.light {
    background: #E6F1FB;
}
.age-badge {
    display: inline-block;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    font-weight: 500;
    padding: 4px 10px;
    border-radius: 2px;
    margin-bottom: 0.75rem;
    background: #378ADD;
    color: #E6F1FB;
}
.age-badge.light {
    background: #185FA5;
    color: #fff;
}
.age-card-title {
    font-family: 'DM Serif Display', serif;
    font-size: 1.6rem;
    color: #E6F1FB;
    line-height: 1.2;
}
.age-card-title.dark {
    color: #0A1F3C;
}
.age-card-body {
    background: #fff;
    padding: 1.5rem;
}
.age-item {
    display: flex;
    gap: 0.75rem;
    margin-bottom: 1rem;
    align-items: flex-start;
}
.age-item-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #185FA5;
    margin-top: 6px;
    flex-shrink: 0;
}
.age-item-text {
    font-size: 0.82rem;
    color: #4A6A8A;
    line-height: 1.65;
    font-weight: 300;
}
.age-item-text strong {
    color: #0A1F3C;
    font-weight: 500;
}

/* DID YOU KNOW */
.facts-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
}
.fact-card {
    padding: 1.75rem;
    background: #fff;
    border: 1px solid #C5D8F0;
    border-radius: 4px;
    border-top: 3px solid #185FA5;
    transition: transform 0.2s;
}
.fact-card:hover { transform: translateY(-2px); }
.fact-number {
    font-family: 'DM Serif Display', serif;
    font-size: 2.5rem;
    color: #185FA5;
    line-height: 1;
    margin-bottom: 0.5rem;
}
.fact-text {
    font-size: 0.85rem;
    color: #4A6A8A;
    line-height: 1.7;
    font-weight: 300;
}
.fact-source {
    font-size: 0.7rem;
    color: #B5D4F4;
    margin-top: 0.75rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)
 
 
st.markdown("""
<div class="nav-container">
    <div class="nav-logo">🪞 MirrorMinds Foundation</div>
    <div class="nav-links">
        <span class="nav-link">Home</span>
        <span class="nav-link">Program</span>
        <span class="nav-link">Results</span>
        <span class="nav-link">Contact</span>
    </div>
</div>
""", unsafe_allow_html=True)
 
 
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "Home", "How It Works", "Results", "Photos & Videos", "About Us", "Age Versions", "Did You Know?", "Contact"
])
 
 
# ── TAB 1: HOME ──────────────────────────────────────────────────────────────
with tab1:
    st.markdown("""
    <div class="hero-section">
        <div class="hero-tag">Social-Emotional Education</div>
        <h1 class="hero-title">
            The Emotion<br><em>Mirror</em>
        </h1>
        <p class="hero-desc">
            A playful activity that helps children and teenagers recognize,
            express, and understand emotions — building empathy, self-control,
            and lifelong social skills.
        </p>
        <div class="hero-stats">
            <div class="stat-item">
                <div class="stat-num">6</div>
                <div class="stat-label">Emotions explored</div>
            </div>
            <div class="stat-item">
                <div class="stat-num">30<span style="font-size:1.2rem">min</span></div>
                <div class="stat-label">Activity duration</div>
            </div>
            <div class="stat-item">
                <div class="stat-num">3–5</div>
                <div class="stat-label">Students per group</div>
            </div>
            <div class="stat-item">
                <div class="stat-num">0</div>
                <div class="stat-label">Material cost</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Origin of the idea (from slide 02)
    st.markdown("""
    <div class="section">
        <div class="section-label">Origin of the creative idea</div>
        <h2 class="section-title">Why does this project exist?</h2>
        <div class="two-col">
            <div class="two-col-text">
                <p>The idea of creating a project focused on young people's emotions arises from the
                need to better understand what they feel in their daily lives — such as anxiety,
                happiness, insecurity, and social pressure.</p>
                <p>The project aims to help young people recognize their emotions, understand their
                reactions, and deal better with different situations.</p>
                <p>In addition, it encourages self-knowledge, allowing each participant to discover
                more about themselves, their limits, and their potential.</p>
            </div>
            <div class="highlight-box">
                <div class="hl-label">Our belief</div>
                <div class="hl-title">Schools that teach students to feel raise people who know how to connect.</div>
                <div class="hl-text">The activity requires no expensive materials or special infrastructure —
                just paper, a pen, and a willingness to listen.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Vision & Mission (from slide 04)
    st.markdown("""
    <div class="section">
        <div class="section-label">Project vision and mission</div>
        <h2 class="section-title">Where we want to go</h2>
        <div class="vm-grid">
            <div class="vm-card">
                <div class="vm-card-label">🔭 Vision</div>
                <div class="vm-card-text">Helping young people develop emotional balance and self-awareness.</div>
            </div>
            <div class="vm-card">
                <div class="vm-card-label">🎯 Mission</div>
                <div class="vm-card-text">Creating activities and discussions that help young people understand and manage their emotions.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Emotional Intelligence (from slide 03)
    st.markdown("""
    <div class="section">
        <div class="section-label">Scientific foundation</div>
        <h2 class="section-title">Emotional Intelligence</h2>
        <div class="two-col">
            <div class="two-col-text">
                <p>The concept was academically described in 1990 by psychologists Peter Salovey and
                John Mayer of Yale University, and later popularized by Daniel Goleman, author of
                the bestseller <em>Emotional Intelligence</em>.</p>
                <p>It is the set of socio-emotional skills that helps us better manage feelings,
                make more balanced decisions, maintain healthy relationships, and act empathetically.</p>
            </div>
            <div>
                <div class="pillars-grid">
                    <div class="pillar-card">
                        <div class="pillar-num">01</div>
                        <div>
                            <div class="pillar-title">Self-awareness</div>
                            <div class="pillar-desc">Recognizing and understanding your own emotions.</div>
                        </div>
                    </div>
                    <div class="pillar-card">
                        <div class="pillar-num">02</div>
                        <div>
                            <div class="pillar-title">Self-regulation</div>
                            <div class="pillar-desc">Managing feelings in a healthy and balanced way.</div>
                        </div>
                    </div>
                    <div class="pillar-card">
                        <div class="pillar-num">03</div>
                        <div>
                            <div class="pillar-title">Empathy</div>
                            <div class="pillar-desc">Understanding and respecting what others feel.</div>
                        </div>
                    </div>
                    <div class="pillar-card">
                        <div class="pillar-num">04</div>
                        <div>
                            <div class="pillar-title">Social skills</div>
                            <div class="pillar-desc">Building healthy and meaningful relationships.</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── TAB 2: HOW IT WORKS ───────────────────────────────────────────────────────
with tab2:
    st.markdown("""
    <div class="section">
        <div class="section-label">Step by step</div>
        <h2 class="section-title">How it works</h2>
        <p class="section-sub">Five simple steps — no expensive or complex materials needed.</p>
        <div class="steps-grid">
            <div class="step-card">
                <div class="step-number">01</div>
                <div class="step-title">Preparation</div>
                <div class="step-desc">Write emotions on folded slips of paper: joy, anger, sadness, fear, anxiety, pride. Place them in a box.</div>
            </div>
            <div class="step-card">
                <div class="step-number">02</div>
                <div class="step-title">Form the groups</div>
                <div class="step-desc">Divide the class into small groups of 3 to 5 students each.</div>
            </div>
            <div class="step-card">
                <div class="step-number">03</div>
                <div class="step-title">Acting round</div>
                <div class="step-desc">One student draws a slip and acts out the emotion using only facial expressions and body language (no speaking). The others guess.</div>
            </div>
            <div class="step-card">
                <div class="step-number">04</div>
                <div class="step-title">Guided reflection</div>
                <div class="step-desc">The group discusses: when have they felt this? How did they react? Is there a healthier way to handle it?</div>
            </div>
            <div class="step-card">
                <div class="step-number">05</div>
                <div class="step-title">Class circle</div>
                <div class="step-desc">The teacher leads a conversation about empathy, self-control, and how to support peers who are struggling.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Role of Play (from slides 05 and 06)
    st.markdown("""
    <div class="section">
        <div class="section-label">Why play?</div>
        <h2 class="section-title">The role of play in emotional development</h2>
        <p class="section-sub">Play is far more than fun — it is one of the most powerful tools for emotional growth.</p>
        <div class="play-grid">
            <div class="play-card">
                <span class="play-card-icon">🎭</span>
                <div class="play-card-title">Safe space to explore</div>
                <div class="play-card-text">Play provides a safe environment to explore emotions, social roles, and interactions without real-world consequences.</div>
            </div>
            <div class="play-card">
                <span class="play-card-icon">🧠</span>
                <div class="play-card-title">Different perspectives</div>
                <div class="play-card-text">By role-playing different characters, children can experience and understand multiple emotional perspectives — building deep empathy.</div>
            </div>
            <div class="play-card">
                <span class="play-card-icon">🤝</span>
                <div class="play-card-title">Shared recognition</div>
                <div class="play-card-text">Students reflect on real-life situations, realizing that everyone feels similar emotions — creating respect, understanding, and support among classmates.</div>
            </div>
            <div class="play-card">
                <span class="play-card-icon">😤</span>
                <div class="play-card-title">Handling difficult emotions</div>
                <div class="play-card-text">The game teaches that there are better ways to deal with emotions like anger or anxiety, avoiding impulsive actions and conflicts.</div>
            </div>
            <div class="play-card">
                <span class="play-card-icon">💡</span>
                <div class="play-card-title">Self-knowledge</div>
                <div class="play-card-text">Each participant gets to discover more about themselves — their limits, their reactions, and their potential for growth.</div>
            </div>
            <div class="play-card">
                <span class="play-card-icon">🌱</span>
                <div class="play-card-title">Lifelong skills</div>
                <div class="play-card-text">Socio-emotional skills developed through play become tools students carry with them throughout their entire lives.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── TAB 3: RESULTS ────────────────────────────────────────────────────────────
with tab3:
    st.markdown("""
    <div class="section">
        <div class="section-label">Impact</div>
        <h2 class="section-title">Expected outcomes</h2>
        <p class="section-sub">What changes in the classroom after the activity.</p>
        <div class="results-grid">
            <div class="result-card">
                <span class="result-icon">🤝</span>
                <div class="result-name">Greater empathy</div>
                <div class="result-desc">Students begin to recognize and respect what their peers feel on a daily basis.</div>
            </div>
            <div class="result-card">
                <span class="result-icon">💬</span>
                <div class="result-name">Better communication</div>
                <div class="result-desc">Clearer emotional expression and healthier dialogue among students.</div>
            </div>
            <div class="result-card">
                <span class="result-icon">🧘</span>
                <div class="result-name">Self-control</div>
                <div class="result-desc">Greater ability to identify and regulate their own emotions in difficult situations.</div>
            </div>
            <div class="result-card">
                <span class="result-icon">✌️</span>
                <div class="result-name">Fewer conflicts</div>
                <div class="result-desc">Reduction in misunderstandings and disputes within the school environment.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
 
    st.markdown("""
    <div class="section-label" style="margin-top:1rem;">Testimonials</div>
    <h2 class="section-title">What teachers say</h2>
    <br>
    <div class="testimonials-grid">
        <div class="testimonial-card">
            <div class="testimonial-text">"I have never seen my class talk so openly about feelings. The activity opened doors I couldn't open with any other exercise."</div>
            <div class="testimonial-author">6th Grade Teacher — Public School</div>
        </div>
        <div class="testimonial-card">
            <div class="testimonial-text">"Simple, fast, and incredibly powerful. In less than half an hour, students were already supporting each other in a completely different way."</div>
            <div class="testimonial-author">Pedagogical Coordinator — State School</div>
        </div>
        <div class="testimonial-card">
            <div class="testimonial-text">"The best part is that you only need paper and a pen. Any teacher can apply it the very next day."</div>
            <div class="testimonial-author">4th Grade Teacher — Private School</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
 
 
# ── TAB 4: PHOTOS & VIDEOS ────────────────────────────────────────────────────
with tab4:
    st.markdown("""
    <div class="section">
        <div class="section-label">Gallery</div>
        <h2 class="section-title">Photos & Videos</h2>
        <p class="section-sub">Moments from activities carried out at partner schools.</p>
        <div class="media-grid">
            <div class="media-card">
                <div class="media-thumb">
                    <div class="media-icon">📷</div>
                    <div class="media-placeholder">Add your photo here</div>
                </div>
                <div class="media-info">
                    <div class="media-title">Classroom activity</div>
                    <div class="media-date">Public School — Mar 2025</div>
                </div>
            </div>
            <div class="media-card">
                <div class="media-thumb">
                    <div class="media-icon">🎥</div>
                    <div class="media-placeholder">Add your video here</div>
                </div>
                <div class="media-info">
                    <div class="media-title">Group discussion circle</div>
                    <div class="media-date">State School — Apr 2025</div>
                </div>
            </div>
            <div class="media-card">
                <div class="media-thumb">
                    <div class="media-icon">📷</div>
                    <div class="media-placeholder">Add your photo here</div>
                </div>
                <div class="media-info">
                    <div class="media-title">Reflection moment</div>
                    <div class="media-date">Private School — May 2025</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
 
    st.markdown("""
    <p style="font-size:0.8rem; color:#6B8BAF; margin-top:1rem;">
        The spaces above are placeholders. Replace them with your real content before publishing the site.
    </p>
    """, unsafe_allow_html=True)
 
    st.markdown("---")
    st.markdown("**Upload an image:**")
    uploaded = st.file_uploader("Upload a photo from the activity", type=["png", "jpg", "jpeg"])
    if uploaded:
        st.image(uploaded, caption="Uploaded photo", use_container_width=True)
 
 
# ── TAB 5: ABOUT US ───────────────────────────────────────────────────────────
with tab5:
    st.markdown("""
    <div class="section">
        <div class="section-label">The people behind it</div>
        <h2 class="section-title">Meet the team</h2>
        <p class="section-sub">Four students who believed that teaching emotions could change a classroom — and built a project to prove it.</p>
        <div class="team-grid">
            <div class="team-card">
                <div class="team-avatar"><div class="team-avatar-initials">CA</div></div>
                <div class="team-info">
                    <div class="team-name">Caio Alexandre</div>
                    <div class="team-role">Co-founder</div>
                    <div class="team-bio">Passionate about the intersection of education and emotional wellbeing. Led the conceptual development of the activity.</div>
                </div>
            </div>
            <div class="team-card">
                <div class="team-avatar"><div class="team-avatar-initials">LE</div></div>
                <div class="team-info">
                    <div class="team-name">Lucas Emanuel</div>
                    <div class="team-role">Co-founder</div>
                    <div class="team-bio">Focused on research and grounding the project in Emotional Intelligence theory and scientific evidence.</div>
                </div>
            </div>
            <div class="team-card">
                <div class="team-avatar"><div class="team-avatar-initials">LV</div></div>
                <div class="team-info">
                    <div class="team-name">Luiz Victor</div>
                    <div class="team-role">Co-founder</div>
                    <div class="team-bio">Responsible for adapting the activity dynamics for different age groups and school environments.</div>
                </div>
            </div>
            <div class="team-card">
                <div class="team-avatar"><div class="team-avatar-initials">RD</div></div>
                <div class="team-info">
                    <div class="team-name">Ryan Daniel</div>
                    <div class="team-role">Co-founder</div>
                    <div class="team-bio">Drove outreach efforts and helped bring the project to partner schools across Belém, Pará.</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── TAB 6: AGE VERSIONS ───────────────────────────────────────────────────────
with tab6:
    st.markdown("""
    <div class="section">
        <div class="section-label">Adapted for every stage</div>
        <h2 class="section-title">Age-adapted versions</h2>
        <p class="section-sub">The same core activity, fine-tuned to match the emotional and cognitive development of each age group.</p>
        <div class="age-grid">
            <div class="age-card">
                <div class="age-card-header">
                    <div class="age-badge">Ages 6 – 11</div>
                    <div class="age-card-title">Elementary version</div>
                </div>
                <div class="age-card-body">
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Simpler emotions:</strong> focus on joy, sadness, fear, and anger — the four most recognizable for young children.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Drawing after the round:</strong> instead of verbal discussion, each child draws how they felt during the activity.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Teacher-guided storytelling:</strong> the teacher tells a short story featuring the emotion to anchor the reflection.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Shorter rounds:</strong> 15–20 minutes total to match shorter attention spans.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Puppet variation:</strong> children can use paper puppets to act out the emotion instead of using their own bodies.</div></div>
                </div>
            </div>
            <div class="age-card">
                <div class="age-card-header light">
                    <div class="age-badge light">Ages 11 – 17</div>
                    <div class="age-card-title dark">Middle & high school version</div>
                </div>
                <div class="age-card-body">
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Expanded emotions:</strong> includes anxiety, pride, jealousy, loneliness, and frustration — emotions teens face daily.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Scenario cards:</strong> students also receive a social scenario (e.g. "you were excluded from a group chat") to make acting more realistic.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Anonymous reflection cards:</strong> students write a reaction anonymously before sharing aloud — lowers the barrier for teens.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Debate round:</strong> groups discuss "healthy vs unhealthy" ways to respond to each emotion.</div></div>
                    <div class="age-item"><div class="age-item-dot"></div><div class="age-item-text"><strong>Full 30-minute format</strong> with richer group discussion and peer-to-peer support moments.</div></div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── TAB 7: DID YOU KNOW ───────────────────────────────────────────────────────
with tab7:
    st.markdown("""
    <div class="section">
        <div class="section-label">Did you know?</div>
        <h2 class="section-title">Facts about emotional intelligence</h2>
        <p class="section-sub">Science backs what teachers already feel — emotions matter in the classroom.</p>
        <div class="facts-grid">
            <div class="fact-card">
                <div class="fact-number">58%</div>
                <div class="fact-text">of job performance across all types of positions is driven by emotional intelligence, according to TalentSmart research involving over a million people.</div>
                <div class="fact-source">TalentSmart — Emotional Intelligence Research</div>
            </div>
            <div class="fact-card">
                <div class="fact-number">4×</div>
                <div class="fact-text">Students with high emotional intelligence are four times less likely to engage in bullying behavior, compared to those with low EI scores.</div>
                <div class="fact-source">Yale Center for Emotional Intelligence</div>
            </div>
            <div class="fact-card">
                <div class="fact-number">1990</div>
                <div class="fact-text">The year psychologists Peter Salovey and John Mayer first formally defined Emotional Intelligence as a measurable set of skills — three years before Goleman's bestseller.</div>
                <div class="fact-source">Salovey & Mayer, Yale University</div>
            </div>
            <div class="fact-card">
                <div class="fact-number">11%</div>
                <div class="fact-text">Students who participate in social-emotional learning programs show an 11% gain in academic achievement on average, compared to those who don't.</div>
                <div class="fact-source">CASEL — Collaborative for Academic, Social, and Emotional Learning</div>
            </div>
            <div class="fact-card">
                <div class="fact-number">3–5</div>
                <div class="fact-text">The ideal group size for this type of emotional activity — large enough to create diversity of perspective, small enough for every student to feel safe and heard.</div>
                <div class="fact-source">MirrorMinds — Activity Design Principle</div>
            </div>
            <div class="fact-card">
                <div class="fact-number">0$</div>
                <div class="fact-text">The cost of running this activity. No technology, no printed materials, no special room required — just a teacher, students, and slips of paper.</div>
                <div class="fact-source">MirrorMinds Foundation</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── TAB 8: CONTACT ────────────────────────────────────────────────────────────
with tab8:
    st.markdown("""
    <div class="section">
        <div class="section-label">Get in touch</div>
        <h2 class="section-title">Contact us</h2>
        <p class="section-sub">Request the activity for your school or organization.</p>
        <div class="contact-info-grid" style="margin-bottom:2.5rem;">
            <div class="contact-info-item">
                <div class="contact-info-label">Email</div>
                <div class="contact-info-value">contact@mirrorminds.org</div>
            </div>
            <div class="contact-info-item">
                <div class="contact-info-label">WhatsApp</div>
                <div class="contact-info-value">+55 (91) 9 0000-0000</div>
            </div>
            <div class="contact-info-item">
                <div class="contact-info-label">Location</div>
                <div class="contact-info-value">Belém, Pará — Brazil</div>
            </div>
            <div class="contact-info-item">
                <div class="contact-info-label">Office hours</div>
                <div class="contact-info-value">Mon – Fri, 8 AM to 5 PM</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
 
    with st.form("contact_form"):
        col1, col2 = st.columns(2)
        with col1:
            nome = st.text_input("Full name", placeholder="Your name")
        with col2:
            email = st.text_input("Email", placeholder="you@email.com")
 
        instituicao = st.selectbox(
            "Type of institution",
            ["Public school", "Private school", "NGO", "University", "Other"]
        )
        mensagem = st.text_area(
            "Message",
            placeholder="Tell us a bit about your school and what you need...",
            height=120
        )
        enviado = st.form_submit_button("Send message")
 
        if enviado:
            if nome and email and mensagem:
                st.success(f"Message sent successfully, {nome}! We will get back to you shortly.")
            else:
                st.warning("Please fill in all fields before submitting.")
 
 
# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer" style="margin-top:3rem; border-top:1px solid #C5D8F0;">
    <div class="footer-logo">🪞 MirrorMinds Foundation</div>
    <div class="footer-copy">© 2026 MirrorMinds Foundation. All rights reserved.</div>
</div>
""", unsafe_allow_html=True)