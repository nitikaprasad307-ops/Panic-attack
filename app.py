# -------------------------
# PAGE SETUP
# -------------------------

st.set_page_config(
    page_title="CalmMind - Panic Relief",
    page_icon="🧘",
    layout="wide"
)

# -------------------------
# CUSTOM STYLE
# -------------------------

st.markdown("""
<style>

body {
background-color: #0f172a;
}

.big-title {
font-size:42px;
font-weight:700;
color:#38bdf8;
text-align:center;
}

.subtitle {
font-size:20px;
text-align:center;
color:#cbd5f5;
}

.card {
background-color:#1e293b;
padding:25px;
border-radius:15px;
margin-bottom:20px;
}

.stButton>button {
width:100%;
border-radius:10px;
height:45px;
font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# HEADER
# -------------------------

st.markdown('<p class="big-title">🌿 CalmMind</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Instant Support for Panic Attacks</p>', unsafe_allow_html=True)

st.write("")

# -------------------------
# PANIC CHECK
# -------------------------

st.markdown("### 🧠 Quick Self-Check")

col1, col2 = st.columns(2)

with col1:
    q1 = st.checkbox("Rapid heartbeat")
    q2 = st.checkbox("Shortness of breath")
    q3 = st.checkbox("Feeling dizzy")

with col2:
    q4 = st.checkbox("Sweating or shaking")
    q5 = st.checkbox("Feeling of losing control")
    q6 = st.checkbox("Sudden intense fear")

score = sum([q1,q2,q3,q4,q5,q6])

if score >= 3:
    st.warning("⚠️ You may be experiencing a panic attack. Let's calm your body together.")
else:
    st.info("If you're feeling overwhelmed, try the calming exercises below.")

st.write("---")

# -------------------------
# BREATHING SECTION
# -------------------------

st.markdown("## 🌬 Guided Box Breathing")

st.write("Follow the instructions below to regulate your breathing.")

cycles = st.slider("Breathing cycles",1,8,3)

if st.button("Start Breathing Exercise"):

    placeholder = st.empty()

    for i in range(cycles):

        placeholder.markdown("## 🫁 Inhale... (4 seconds)")
        time.sleep(4)

        placeholder.markdown("## ⏸ Hold... (4 seconds)")
        time.sleep(4)

        placeholder.markdown("## 😮‍💨 Exhale... (4 seconds)")
        time.sleep(4)

        placeholder.markdown("## ⏸ Hold... (4 seconds)")
        time.sleep(4)

    placeholder.success("✨ Great job. Your body is calming down.")

st.write("---")

# -------------------------
# GROUNDING TECHNIQUE
# -------------------------

st.markdown("## 🌍 5-4-3-2-1 Grounding Exercise")

st.write("""
Look around you and identify:

5 things you can SEE  
4 things you can TOUCH  
3 things you can HEAR  
2 things you can SMELL  
1 thing you can TASTE
""")

if st.button("I'm Done"):
    st.success("You're becoming more present and grounded.")

st.write("---")

# -------------------------
# POSITIVE MESSAGES
# -------------------------

st.markdown("## 💬 Reassurance")

messages = [
"This feeling will pass.",
"You are safe right now.",
"Your body is reacting to stress but you are okay.",
"Focus on slow breathing.",
"You are in control."
]

if st.button("Show Support Message"):
    import random
    st.success(random.choice(messages))

st.write("---")

# -------------------------
# PDF REPORT
# -------------------------

def create_pdf():

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)

    p.setFont("Helvetica-Bold",16)
    p.drawString(100,750,"CalmMind Session Report")

    p.setFont("Helvetica",12)
    p.drawString(100,720,"Exercise Completed: Box Breathing")

    p.drawString(100,690,"Steps practiced:")
    p.drawString(120,670,"Inhale - 4 seconds")
    p.drawString(120,650,"Hold - 4 seconds")
    p.drawString(120,630,"Exhale - 4 seconds")
    p.drawString(120,610,"Hold - 4 seconds")

    p.drawString(100,570,"Reminder:")
    p.drawString(120,550,"Panic attacks are temporary and will pass.")

    p.showPage()
    p.save()

    buffer.seek(0)

    return buffer

st.markdown("## 📄 Download Session Summary")

if st.button("Generate Report"):
    pdf = create_pdf()

    st.download_button(
        "Download PDF",
        data=pdf,
        file_name="calm_session_report.pdf",
        mime="application/pdf"
    )
