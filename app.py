import streamlit as st

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Civil Engineering Hub", layout="wide")

# =========================
# SESSION INIT
# =========================
if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "role" not in st.session_state:
    st.session_state.role = None

# =========================
# WELCOME PAGE
# =========================
def welcome_page():
    st.markdown("""
    <style>
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #1f4e79;
    }
    .subtitle {
        text-align: center;
        font-size: 20px;
        color: gray;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="title">مرحبا بك في المنصة الخاصة بكلية الهندسة المدنية</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">يرجى اختيار نوع الدخول</div>', unsafe_allow_html=True)

    st.write("")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("طالب"):
            st.session_state.role = "student"
            st.session_state.page = "student_login"

    with col2:
        if st.button("دكتور"):
            st.session_state.role = "doctor"
            st.session_state.page = "dashboard"

    with col3:
        if st.button("موظف / مهندس"):
            st.session_state.role = "staff"
            st.session_state.page = "dashboard"

    with col4:
        if st.button("أدمن"):
            st.session_state.role = "admin"
            st.session_state.page = "dashboard"


# =========================
# STUDENT LOGIN (SIMPLIFIED)
# =========================
def student_login():
    st.title("تسجيل دخول الطالب")
    st.write("يرجى تسجيل الدخول إلى سنتك الدراسية الحالية")

    year = st.selectbox("السنة الدراسية", [
        "السنة الأولى",
        "السنة الثانية",
        "السنة الثالثة",
        "السنة الرابعة",
        "السنة الخامسة"
    ])

    name = st.text_input("الاسم")

    if st.button("دخول"):
        st.session_state.year = year
        st.session_state.name = name
        st.session_state.page = "student_dashboard"


# =========================
# STUDENT DASHBOARD
# =========================
def student_dashboard():
    st.title(f"مرحبا {st.session_state.name}")

    st.subheader(f"📌 السنة الدراسية: {st.session_state.year}")

    st.markdown("---")

    # =====================
    # ANNOUNCEMENTS
    # =====================
    st.subheader("📢 الإعلانات")

    st.info("إعلان خاص بالسنة (سيتم ربطه بقاعدة البيانات لاحقاً)")
    st.warning("برنامج الامتحانات قريباً")

    st.markdown("---")

    # =====================
    # FILE TYPES SECTIONS
    # =====================

    st.subheader("📅 برامج الدوام والامتحان")
    st.file_uploader("رفع / عرض ملفات (PDF - Excel - Images)", accept_multiple_files=True)

    st.subheader("📦 الموجودات والمفقودات")
    st.file_uploader("رفع ملفات المفقودات", accept_multiple_files=True)

    st.subheader("📚 المحاضرات الدراسية")
    st.file_uploader("رفع محاضرات (PDF - PPT - DOC)", accept_multiple_files=True)

    st.markdown("---")

    # =====================
    # FUTURE SECTIONS
    # =====================
    st.subheader("🧠 الحاسبات العلمية")
    if st.button("فتح الحاسبات"):
        st.warning("هذه الصفحة قيد التطوير حالياً")

    st.subheader("🤖 المساعد الذكي")
    if st.button("فتح المساعد"):
        st.warning("هذه الصفحة قيد التطوير حالياً")

    st.subheader("📊 المنشورات العلمية")
    if st.button("فتح المنشورات"):
        st.warning("هذه الصفحة قيد التطوير حالياً")


# =========================
# SIMPLE DASHBOARD (OTHERS)
# =========================
def dashboard():
    st.title("لوحة التحكم")
    st.warning("هذه الواجهة قيد التطوير حالياً")


# =========================
# ROUTER
# =========================
def main():
    if st.session_state.page == "welcome":
        welcome_page()

    elif st.session_state.page == "student_login":
        student_login()

    elif st.session_state.page == "student_dashboard":
        student_dashboard()

    else:
        dashboard()


main()