import streamlit as st
import requests

# Page Config
st.set_page_config(
    page_title="MindEase Dashboard",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------- HEADER ----------
st.markdown(
    """
    <div style="text-align:center; padding:10px">
        <h1>🌱 MindEase</h1>
        <h4>Your Calm Exam Companion</h4>
        <p style="color:gray;">Small steps • Clear mind • Growing confidence</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------- SIDEBAR ----------
st.sidebar.markdown("## 🎓 Student Panel")
student_id = st.sidebar.number_input(
    "Enter Student ID",
    value=101,
    step=1,
    help="Use mock student IDs like 101–105"
)

st.sidebar.info(
    "MindEase focuses on **progress & calmness**, not ranks or pressure."
)

# ---------- API CALL ----------
try:
    response = requests.get(
        f"http://127.0.0.1:8000/dashboard/{student_id}",
        timeout=5
    )

    if response.status_code == 200:
        data = response.json()

        # ---------- ENCOURAGEMENT ----------
        st.markdown("### 💬 Today's Support Message")
        st.success(f"✨ {data['encouragement']}")

        with st.expander("🤖 Why am I seeing this message?"):
            st.caption(data['explanation'])

        st.divider()

        # ---------- METRICS ----------
        st.markdown("### 📊 Your Preparation Snapshot")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            label="💯 Confidence Score",
            value=f"{data['confidence_score']}%"
        )

        col2.metric(
            label="🔥 Study Streak",
            value=f"{data['streak']} Days"
        )

        col3.metric(
            label="🧠 Anxiety Level",
            value=data['anxiety_level']
        )

        st.divider()

        # ---------- MICRO GOALS ----------
        st.markdown("### 🎯 Today's Micro-Goals")
        st.caption("Each goal is small, realistic, and stress-free")

        for g in data['daily_goals']:
            st.checkbox(
                f"**{g['task']}**  ⏱️ _{g['duration']}_"
            )

        st.markdown(
            """
            <div style="text-align:center; margin-top:20px; color:gray;">
                🌿 Remember: Consistency matters more than perfection.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("⚠️ Student ID not found in the mock dataset.")

except Exception:
    st.error("🚫 Backend offline. Please run `python main.py` first.")
