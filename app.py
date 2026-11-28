import streamlit as st
import streamlit.components.v1 as components

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Travel Planner Pro",
    page_icon="🌍",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(
        -45deg,
        #ff9a9e,
        #fad0c4,
        #a1c4fd,
        #c2e9fb
    );
    background-size: 400% 400%;
    animation: gradient 12s ease infinite;
}

@keyframes gradient {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* Hide Streamlit header */
header {
    visibility: hidden;
}

/* Main title */
.hero-title {
    font-size: 65px;
    font-weight: 900;
    text-align: center;
    color: #ffffff;
    text-shadow: 3px 4px 10px #555;
    animation: fadeIn 2s ease;
}

.hero-subtitle {
    text-align: center;
    color: white;
    font-size: 22px;
    animation: fadeIn 3s ease;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Feature cards */
.feature-card {
    background: rgba(255,255,255,0.85);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0 8px 20px rgba(0,0,0,0.15);
    transition: 0.4s;
    min-height: 160px;
}

.feature-card:hover {
    transform: translateY(-12px) scale(1.04);
    box-shadow: 0 15px 30px rgba(0,0,0,0.25);
}

.feature-card h3 {
    color: #ff5e78;
}

.feature-card p {
    color: #333;
}

/* Destination cards */
.destination-card {
    background: white;
    border-radius: 20px;
    padding: 15px;
    text-align: center;
    box-shadow: 0 5px 15px rgba(0,0,0,0.15);
    transition: 0.4s;
}

.destination-card:hover {
    transform: scale(1.05);
}

.destination-card h3 {
    color: #ff5e78;
}

</style>
""", unsafe_allow_html=True)


# NAVIGATION HEADER
st.markdown("""
<div style="text-align:center; font-size:22px; color:white;">
    🌍 TRAVEL PLANNER PRO
</div>
""", unsafe_allow_html=True)

st.write("")

# HERO SECTION
st.markdown("""
<div class="hero-title">
    Explore The World 🌎
</div>

<div class="hero-subtitle">
    Discover beautiful destinations, create memories
    and plan your dream journey with us! ✈️
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# FLOATING TRAVEL EMOJIS
st.markdown("""
<div style="text-align:center; font-size:35px;">
    ✈️ &nbsp; 🌴 &nbsp; 🏝️ &nbsp; 🚢 &nbsp; 🌈 &nbsp; 🧳
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# START BUTTON
col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    if st.button("🚀 START EXPLORING", use_container_width=True):
        st.session_state["page"] = "explore"
        st.success("Welcome aboard! Your journey begins here! 🌍")


st.write("")
st.divider()

# FEATURES
st.markdown(
    "<h2 style='text-align:center;color:white;'>"
    "✨ Your Journey Starts Here</h2>",
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

features = [
    ("🌍", "Explore Places", "Discover amazing travel destinations."),
    ("💰", "Smart Budget", "Plan your journey within your budget."),
    ("📅", "Smart Itinerary", "Generate day-wise travel schedules."),
]

for column, feature in zip([col1, col2, col3], features):
    with column:
        st.markdown(f"""
        <div class="feature-card">
            <h1>{feature[0]}</h1>
            <h3>{feature[1]}</h3>
            <p>{feature[2]}</p>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.write("")

# POPULAR DESTINATIONS
st.markdown(
    "<h2 style='text-align:center;color:white;'>"
    "🏖️ Popular Destinations</h2>",
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

destinations = [
    ("🏔️", "Ooty", "Beautiful hills"),
    ("🏖️", "Chennai", "Beaches and culture"),
    ("🌳", "Coimbatore", "Nature and adventure"),
    ("🏙️", "Bangalore", "City experiences"),
]

for column, destination in zip(
    [col1, col2, col3, col4],
    destinations
):
    with column:
        st.markdown(f"""
        <div class="destination-card">
            <h1>{destination[0]}</h1>
            <h3>{destination[1]}</h3>
            <p>{destination[2]}</p>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.write("")

# FOOTER
st.markdown("""
<div style="
    text-align:center;
    color:white;
    padding:20px;
    font-size:16px;">
    🌈 Travel Planner Pro | Explore More, Worry Less!
    <br>
    Made with ❤️ using Python and Streamlit
</div>
""", unsafe_allow_html=True)