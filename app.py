import streamlit as st

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Manoghna Vahinipathi | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

html {
    scroll-behavior: smooth;
}

.stApp {
    background:
        radial-gradient(circle at 15% 15%, rgba(120, 80, 255, 0.15), transparent 30%),
        radial-gradient(circle at 85% 25%, rgba(0, 210, 255, 0.12), transparent 30%),
        radial-gradient(circle at 50% 90%, rgba(255, 0, 150, 0.08), transparent 30%),
        #07070b;
    color: #f5f5f7;
    font-family: 'Inter', sans-serif;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}

/* Main container */
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* Remove default padding */
[data-testid="stVerticalBlock"] {
    gap: 0.5rem;
}

/* Hero */
.hero {
    min-height: 82vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    position: relative;
    animation: fadeUp 1.2s ease;
}

.hero-tag {
    display: inline-block;
    width: fit-content;
    padding: 8px 16px;
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 50px;
    background: rgba(255,255,255,0.04);
    color: #b9b0ff;
    font-size: 14px;
    margin-bottom: 20px;
    box-shadow: 0 0 25px rgba(120,80,255,0.12);
}

.hero-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(55px, 9vw, 105px);
    line-height: 0.95;
    font-weight: 800;
    letter-spacing: -5px;
    margin: 0;
    background: linear-gradient(
        90deg,
        #ffffff,
        #b7a8ff,
        #78e8ff,
        #ffffff
    );
    background-size: 300% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: gradientMove 6s linear infinite;
}

.hero-role {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(22px, 3vw, 34px);
    color: #a7a7b5;
    margin-top: 22px;
}

.hero-description {
    max-width: 700px;
    color: #8e8e9c;
    font-size: 17px;
    line-height: 1.8;
    margin-top: 15px;
}

/* Glow orb */
.orb {
    position: absolute;
    width: 350px;
    height: 350px;
    right: 0;
    top: 15%;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        rgba(116, 87, 255, 0.22),
        rgba(0, 210, 255, 0.08),
        transparent 70%
    );
    filter: blur(5px);
    animation: floatOrb 6s ease-in-out infinite;
    pointer-events: none;
}

/* Section titles */
.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 36px;
    font-weight: 700;
    margin-top: 80px;
    margin-bottom: 25px;
}

.section-number {
    color: #8d7cff;
    font-size: 14px;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 22px;
    padding: 28px;
    margin-bottom: 20px;
    transition: all 0.35s ease;
    backdrop-filter: blur(12px);
}

.card:hover {
    transform: translateY(-8px);
    border-color: rgba(140,120,255,0.45);
    box-shadow:
        0 20px 50px rgba(0,0,0,0.35),
        0 0 30px rgba(120,80,255,0.10);
}

.card h3 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    margin-bottom: 10px;
}

.card p {
    color: #9696a5;
    line-height: 1.7;
}

/* Skill pills */
.skill {
    display: inline-block;
    padding: 10px 16px;
    margin: 5px;
    border-radius: 50px;
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.10);
    color: #d9d9e2;
    transition: 0.3s ease;
}

.skill:hover {
    transform: translateY(-3px);
    background: rgba(125,100,255,0.14);
    border-color: rgba(125,100,255,0.5);
}

/* Project number */
.project-number {
    color: #8c7cff;
    font-size: 13px;
    letter-spacing: 2px;
    font-weight: 700;
}

/* Buttons */
.stButton > button {
    border-radius: 50px !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    background: rgba(255,255,255,0.05) !important;
    color: white !important;
    padding: 10px 22px !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: translateY(-3px);
    border-color: #8c7cff !important;
    box-shadow: 0 8px 25px rgba(120,80,255,0.2);
}

/* Contact */
.contact-box {
    text-align: center;
    padding: 55px 25px;
    margin-top: 60px;
    border-radius: 28px;
    border: 1px solid rgba(255,255,255,0.1);
    background:
        radial-gradient(
            circle at center,
            rgba(120,80,255,0.13),
            transparent 60%
        ),
        rgba(255,255,255,0.025);
}

.contact-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 42px;
    font-weight: 700;
}

.contact-email {
    color: #a99dff;
    font-size: 17px;
    margin-top: 15px;
}

/* Divider */
.glow-line {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(140,120,255,0.5),
        transparent
    );
    margin: 35px 0;
}

/* Footer */
.footer {
    text-align: center;
    color: #666675;
    margin-top: 70px;
    font-size: 13px;
}

/* Animations */
@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes gradientMove {
    0% {
        background-position: 0% center;
    }
    50% {
        background-position: 100% center;
    }
    100% {
        background-position: 0% center;
    }
}

@keyframes floatOrb {
    0%, 100% {
        transform: translateY(0) translateX(0);
    }
    50% {
        transform: translateY(-30px) translateX(-20px);
    }
}

/* Mobile */
@media (max-width: 768px) {

    .hero {
        min-height: 75vh;
    }

    .hero-name {
        letter-spacing: -3px;
    }

    .orb {
        width: 220px;
        height: 220px;
        opacity: 0.6;
    }

    .section-title {
        font-size: 30px;
    }

    .contact-title {
        font-size: 32px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HERO
# =========================================================

st.markdown("""
<div class="hero">

<div class="orb"></div>

<div class="hero-tag">
✦ CSE (AI) Student · AI · Data · Technology
</div>

<h1 class="hero-name">
MANOGHNA
</h1>

<div class="hero-role">
Building ideas into <span style="color:#9c8cff;">intelligent solutions.</span>
</div>

<p class="hero-description">
I'm a Computer Science student focused on Artificial Intelligence,
Data Analytics and Generative AI. I enjoy transforming ideas into
practical projects and exploring how technology can solve real-world problems.
</p>

</div>
""", unsafe_allow_html=True)


# =========================================================
# QUICK LINKS
# =========================================================

col1, col2, col3, col4 = st.columns([1, 1, 1, 2])

with col1:
    st.link_button(
        "💻 GitHub",
        "https://github.com/manuworks31"
    )

with col2:
    st.link_button(
        "🔗 LinkedIn",
        "https://www.linkedin.com/in/manoghna-vahinipathi-11a17132"
    )

with col3:
    st.link_button(
        "✉️ Email",
        "mailto:manoghnavahinipathi9@gmail.com"
    )


# =========================================================
# ABOUT
# =========================================================

st.markdown("""
<div class="glow-line"></div>

<div class="section-number">01 — ABOUT</div>

<div class="section-title">
A little about me
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card">

<h3>Curious mind. Builder mindset. Always learning.</h3>

<p>
I'm a Computer Science and Engineering student specializing in Artificial
Intelligence. My interests sit at the intersection of AI, data and
technology.
</p>

<p>
I enjoy learning by building — from analytics dashboards and educational
platforms to AI-powered ideas. I'm particularly interested in Generative AI,
data analytics and creating technology that is useful beyond just a classroom
project.
</p>

</div>
""", unsafe_allow_html=True)


# =========================================================
# SKILLS
# =========================================================

st.markdown("""
<div class="section-number">02 — SKILLS</div>

<div class="section-title">
What I work with
</div>
""", unsafe_allow_html=True)

skills = [
    "Python",
    "C",
    "Java",
    "SQL",
    "Data Analytics",
    "Machine Learning",
    "Generative AI",
    "Artificial Intelligence",
    "Pandas",
    "Streamlit",
    "Git & GitHub",
    "Canva"
]

skills_html = ""

for skill in skills:
    skills_html += f'<span class="skill">{skill}</span>'

st.markdown(
    skills_html,
    unsafe_allow_html=True
)


# =========================================================
# PROJECTS
# =========================================================

st.markdown("""
<div class="section-number">03 — PROJECTS</div>

<div class="section-title">
Things I've built
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="card">

    <div class="project-number">PROJECT 01</div>

    <h3>📊 MentorPulse</h3>

    <p>
    A data-driven mentoring analytics dashboard built with Python,
    Pandas and Streamlit. It analyzes engagement, satisfaction,
    attendance, skill improvement and mentoring format performance.
    </p>

    <p>
    <b>Python · Pandas · Streamlit · Data Analytics</b>
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "View on GitHub →",
        "https://github.com/manuworks31"
    )


with col2:

    st.markdown("""
    <div class="card">

    <div class="project-number">PROJECT 02</div>

    <h3>🎓 Student Performance Analysis</h3>

    <p>
    A Python data-analysis project designed to explore student
    performance and identify meaningful patterns from educational data.
    </p>

    <p>
    <b>Python · Pandas · Data Analysis</b>
    </p>

    </div>
    """, unsafe_allow_html=True)


col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="card">

    <div class="project-number">PROJECT 03</div>

    <h3>🎓 Edu-Booth</h3>

    <p>
    An educational platform concept focused on helping students
    discover scholarship opportunities and improve access to
    educational resources.
    </p>

    <p>
    <b>Web · Education · Social Impact</b>
    </p>

    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="card">

    <div class="project-number">PROJECT 04</div>

    <h3>🤖 AI Projects & Experiments</h3>

    <p>
    Exploring practical applications of Artificial Intelligence,
    Generative AI, computer vision, data analytics and intelligent
    automation through projects and hackathons.
    </p>

    <p>
    <b>AI · GenAI · Computer Vision · Innovation</b>
    </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# EXPERIENCE / ACHIEVEMENTS
# =========================================================

st.markdown("""
<div class="section-number">04 — EXPERIENCE</div>

<div class="section-title">
Beyond the classroom
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="card">

    <h3>🚀 Hackathons</h3>

    <p>
    Participated in technology-focused hackathons and worked on
    practical solutions involving AI, education, data and automation.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="card">

    <h3>📱 Leadership & Social Media</h3>

    <p>
    Experience in student leadership, event coordination and social
    media activities, combining technology with communication and
    creative problem solving.
    </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# CERTIFICATIONS
# =========================================================

st.markdown("""
<div class="section-number">05 — CERTIFICATIONS</div>

<div class="section-title">
Learning never stops.
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="card">
    <h3>🐍 Python</h3>
    <p>Programming & problem solving</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h3>💻 C</h3>
    <p>Programming fundamentals</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h3>🗄️ SQL</h3>
    <p>Database fundamentals</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
    <h3>✨ GenAI</h3>
    <p>Generative AI fundamentals</p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# CONTACT
# =========================================================

st.markdown("""
<div class="contact-box">

<div class="section-number">
06 — LET'S CONNECT
</div>

<div class="contact-title">
Have an idea?
Let's build it.
</div>

<div class="contact-email">
manoghnavahinipathi9@gmail.com
</div>

</div>
""", unsafe_allow_html=True)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.link_button(
        "💻 GitHub",
        "https://github.com/manuworks31",
        use_container_width=True
    )

with col2:
    st.link_button(
        "🔗 LinkedIn",
        "https://www.linkedin.com/in/manoghna-vahinipathi-11a17132",
        use_container_width=True
    )

with col3:
    st.link_button(
        "✉️ Send Email",
        "mailto:manoghnavahinipathi9@gmail.com",
        use_container_width=True
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">

✦ Designed & built by <b>Manoghna Vahinipathi</b><br><br>

Python · Streamlit · AI · Data

</div>
""", unsafe_allow_html=True)