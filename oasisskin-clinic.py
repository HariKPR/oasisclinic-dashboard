import streamlit as st

# Set page configuration with the exact title from the source
st.set_page_config(
    page_title="Oasis Skin and Cosmetology Clinic • Dermatology & Cosmetology in Sulur, Coimbatore",
    page_icon="O",
    layout="wide"
)

# Custom CSS for high-fidelity replication of colors, fonts, and spacing
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: #1f2937;
    }

    /* Primary Branding Colors */
    :root {
        --primary-blue: #1d4ed8;
        --accent-green: #10b981;
        --clinic-gradient: linear-gradient(135deg, #3b82f6, #10b981);
    }

    /* Sticky Navigation */
    .header-nav {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        height: 64px;
        background: rgba(255, 255, 255, 0.6);
        backdrop-filter: blur(12px);
        border-bottom: 1px solid rgba(0,0,0,0.05);
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 5%;
        z-index: 1000;
    }

    /* Hero Text Gradient */
    .gradient-text {
        background: linear-gradient(to right, #1d4ed8, #3b82f6, #10b981);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }

    /* Clinic Info Card (Footer/Contact Section) */
    .info-card {
        background: white;
        padding: 2rem;
        border-radius: 24px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 20px rgba(0,0,0,0.05);
        margin-top: 2rem;
    }

    .stButton > button {
        background: #1f5fb8 !important;
        color: white !important;
        border-radius: 9999px !important;
        padding: 0.6rem 2rem !important;
        border: none !important;
        box-shadow: 0 10px 30px rgba(31,95,184,0.18) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- NAVIGATION BAR ---
st.markdown(f"""
    <div class="header-nav">
        <div style="display: flex; align-items: center; gap: 12px;">
            <div style="background: var(--clinic-gradient); color: white; width: 36px; height: 36px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-weight: bold;">O</div>
            <div>
                <div style="font-weight: 600; font-size: 15px;">Oasis Skin & Cosmetology</div>
                <div style="font-size: 11px; color: #6b7280;">Dermatology • Aesthetics</div>
            </div>
        </div>
        <div style="font-size: 14px; font-weight: 500;">📞 +91 97886 15213</div>
    </div>
    <div style="margin-top: 100px;"></div>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
col1, col2 = st.columns([6, 5], gap="large")

with col1:
    st.markdown('<div style="background:#eff6ff; color:#1d4ed8; padding:5px 15px; border-radius:20px; display:inline-block; font-size:12px; font-weight:500; margin-bottom:20px; border: 1px solid #dbeafe;">✨ Dermatologist-led care • Sulur, Coimbatore</div>', unsafe_allow_html=True)
    st.markdown("""
        <h1 style="font-size: 3.5rem; line-height: 1.1; margin-bottom: 20px;">
            Reveal your natural beauty with <br>
            <span class="gradient-text">advanced skin & hair care</span>
        </h1>
    """, unsafe_allow_html=True)
    st.write("Professional dermatology and cosmetology treatments tailored for healthy skin, hair restoration and aesthetic confidence — guided by clinical expertise and modern technology.")
    
    st.button("Book Appointment")

with col2:
    st.image("https://images.unsplash.com/photo-1573461160327-b450ce3d8e7f?auto=format&fit=crop&w=1400&q=80", use_container_width=True)

st.divider()

# --- CONTACT & ADDRESS SECTION ---
st.header("Contact Information")
info_col1, info_col2 = st.columns(2)

with info_col1:
    st.markdown("""
        <div class="info-card">
            <h3>📍 Clinic Location</h3>
            <p style="color: #4b5563; font-size: 1.1rem;">
                <strong>Oasis Skin and Cosmetology Clinic</strong><br>
                Sulur, Coimbatore,<br>
                Tamil Nadu, India
            </p>
            <hr style="margin: 1.5rem 0; opacity: 0.1;">
            <h3>📞 Contact Details</h3>
            <p style="color: #4b5563; font-size: 1.1rem;">
                <strong>Mobile:</strong> +91 97886 15213<br>
                <strong>Email:</strong> contact@oasisskinclinic.in
            </p>
        </div>
    """, unsafe_allow_html=True)

with info_col2:
    st.markdown("""
        <div class="info-card">
            <h3>⏰ Consultation Hours</h3>
            <ul style="color: #4b5563; list-style: none; padding-left: 0;">
                <li><strong>Monday - Saturday:</strong> 10:00 AM - 8:00 PM</li>
                <li><strong>Sunday:</strong> By Appointment Only</li>
            </ul>
            <p style="margin-top: 1rem; font-size: 0.9rem; color: #6b7280;">
                *Hours may vary on public holidays. Please call to confirm.
            </p>
        </div>
    """, unsafe_allow_html=True)
