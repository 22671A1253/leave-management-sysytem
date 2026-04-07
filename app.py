import streamlit as st
import requests
from datetime import date, timedelta

API = "http://127.0.0.1:8000"

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LeaveFlow",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0d0d0f !important;
    color: #e8e3d8 !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: #111114 !important;
    border-right: 1px solid #1e1e24 !important;
}

/* ── Typography ── */
h1, h2, h3, .big-title {
    font-family: 'Syne', sans-serif !important;
    letter-spacing: -0.02em;
}

/* ── Hero Banner ── */
.hero {
    background: linear-gradient(135deg, #1a1a24 0%, #0d0d0f 50%, #111820 100%);
    border: 1px solid #1e2530;
    border-radius: 20px;
    padding: 40px 48px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(52,211,153,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-tag {
    display: inline-block;
    background: rgba(52,211,153,0.12);
    border: 1px solid rgba(52,211,153,0.3);
    color: #34d399;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 16px;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 42px;
    font-weight: 800;
    color: #f0ebe0;
    margin: 0 0 8px 0;
    line-height: 1.1;
}
.hero-sub {
    font-size: 15px;
    color: #6b7280;
    font-weight: 300;
    margin: 0;
}

/* ── Stat Cards ── */
.stat-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 16px; margin-bottom: 32px; }
.stat-card {
    background: #111114;
    border: 1px solid #1e1e24;
    border-radius: 16px;
    padding: 24px 20px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s;
}
.stat-card:hover { border-color: #2a2a34; }
.stat-card .accent { width: 40px; height: 3px; border-radius: 2px; margin-bottom: 16px; }
.stat-num { font-family: 'Syne', sans-serif; font-size: 36px; font-weight: 800; margin: 0; line-height: 1; }
.stat-label { font-size: 12px; font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase; color: #6b7280; margin-top: 6px; }

/* ── Section Titles ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #f0ebe0;
    margin: 0 0 20px 0;
    display: flex;
    align-items: center;
    gap: 10px;
}
.section-title .dot { width: 8px; height: 8px; border-radius: 50%; background: #34d399; display: inline-block; }

/* ── Streamlit component overrides ── */
.stButton > button {
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    border-radius: 10px !important;
    border: 1px solid #2a2a34 !important;
    background: #1a1a24 !important;
    color: #e8e3d8 !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    border-color: #34d399 !important;
    color: #34d399 !important;
}
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stDateInput > div > div > input,
.stTextArea textarea {
    background: #111114 !important;
    border: 1px solid #1e1e24 !important;
    border-radius: 10px !important;
    color: #e8e3d8 !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextInput > div > div > input:focus,
.stTextArea textarea:focus {
    border-color: #34d399 !important;
    box-shadow: 0 0 0 2px rgba(52,211,153,0.15) !important;
}

/* ── Status badges ── */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}
.badge-pending  { background: rgba(251,191,36,0.15);  color: #fbbf24; border: 1px solid rgba(251,191,36,0.3); }
.badge-approved { background: rgba(52,211,153,0.15);  color: #34d399; border: 1px solid rgba(52,211,153,0.3); }
.badge-rejected { background: rgba(239,68,68,0.15);   color: #ef4444; border: 1px solid rgba(239,68,68,0.3); }

/* ── Leave Cards ── */
.leave-card {
    background: #111114;
    border: 1px solid #1e1e24;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 12px;
    transition: border-color 0.2s, transform 0.15s;
}
.leave-card:hover { border-color: #2a2a34; transform: translateY(-1px); }
.leave-card-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 10px; }
.leave-card-name { font-family: 'Syne', sans-serif; font-size: 16px; font-weight: 700; color: #f0ebe0; }
.leave-card-type { font-size: 13px; color: #34d399; font-weight: 500; }
.leave-card-dates { font-size: 12px; color: #6b7280; margin-top: 4px; }
.leave-card-reason { font-size: 13px; color: #9ca3af; margin-top: 8px; font-style: italic; }

/* ── Sidebar Nav ── */
.nav-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 14px;
    border-radius: 10px;
    font-size: 14px;
    font-weight: 500;
    color: #6b7280;
    cursor: pointer;
    transition: all 0.15s;
    margin-bottom: 4px;
}
.nav-item:hover, .nav-item.active {
    background: rgba(52,211,153,0.08);
    color: #34d399;
}

/* ── Form container ── */
.form-box {
    background: #111114;
    border: 1px solid #1e1e24;
    border-radius: 16px;
    padding: 28px;
    margin-bottom: 20px;
}

/* ── Alerts ── */
div[data-testid="stAlert"] {
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Tables ── */
[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }

/* ── Empty state ── */
.empty-state {
    text-align: center;
    padding: 60px 20px;
    color: #4b5563;
}
.empty-state .icon { font-size: 48px; margin-bottom: 12px; }
.empty-state p { font-size: 15px; }

/* ── Divider ── */
.fancy-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #1e1e24, transparent);
    margin: 28px 0;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0d0d0f; }
::-webkit-scrollbar-thumb { background: #2a2a34; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ───────────────────────────────────────────────────────────────────

def api_get(path):
    try:
        r = requests.get(f"{API}{path}", timeout=5)
        return r.json() if r.ok else None
    except Exception:
        return None

def api_post(path, data):
    try:
        r = requests.post(f"{API}{path}", json=data, timeout=5)
        return r.json(), r.status_code
    except Exception as e:
        return {"detail": str(e)}, 500

def api_patch(path):
    try:
        r = requests.patch(f"{API}{path}", timeout=5)
        return r.json(), r.status_code
    except Exception as e:
        return {"detail": str(e)}, 500

def api_put(path, data):
    try:
        r = requests.put(f"{API}{path}", json=data, timeout=5)
        return r.json(), r.status_code
    except Exception as e:
        return {"detail": str(e)}, 500

def api_delete(path):
    try:
        r = requests.delete(f"{API}{path}", timeout=5)
        return r.status_code
    except Exception:
        return 500

def badge_html(status):
    cls = {"Pending": "badge-pending", "Approved": "badge-approved", "Rejected": "badge-rejected"}.get(status, "")
    return f'<span class="badge {cls}">{status}</span>'

def days_count(start, end):
    try:
        s = date.fromisoformat(str(start))
        e = date.fromisoformat(str(end))
        return (e - s).days + 1
    except:
        return "?"

# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style="padding: 20px 4px 28px;">
        <div style="font-family:'Syne',sans-serif;font-size:22px;font-weight:800;color:#f0ebe0;">
            🌿 LeaveFlow
        </div>
        <div style="font-size:12px;color:#4b5563;margin-top:4px;letter-spacing:0.05em;">
            LEAVE MANAGEMENT SYSTEM
        </div>
    </div>
    """, unsafe_allow_html=True)

    role = st.radio("Switch Role", ["👤 Employee", "🛡️ Admin"], label_visibility="collapsed")
    is_admin = role == "🛡️ Admin"

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

    if is_admin:
        page = st.radio("", ["📊 Dashboard", "📋 All Requests", "✅ Approve / Reject", "👥 Employees"],
                        label_visibility="collapsed")
    else:
        page = st.radio("", ["📊 Dashboard", "📝 Apply Leave", "📋 My Requests", "✏️ Edit / Delete", "👤 Register"],
                        label_visibility="collapsed")

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown("""<div style="font-size:11px;color:#374151;padding:0 4px;">
        Backend: FastAPI &nbsp;·&nbsp; DB: PostgreSQL<br>ORM: SQLAlchemy &nbsp;·&nbsp; UI: Streamlit
    </div>""", unsafe_allow_html=True)

# ── Fetch global data ─────────────────────────────────────────────────────────
stats     = api_get("/stats/") or {"total": 0, "pending": 0, "approved": 0, "rejected": 0}
employees = api_get("/employees/") or []
emp_map   = {e["id"]: e["name"] for e in employees}

# ── Dashboard ─────────────────────────────────────────────────────────────────
if "Dashboard" in page:
    st.markdown("""
    <div class="hero">
        <div class="hero-tag">🌿 Live Overview</div>
        <div class="hero-title">Leave Management<br>System</div>
        <p class="hero-sub">Real-time tracking · Workflow automation · Smart validation</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="accent" style="background:#60a5fa;"></div>
            <div class="stat-num" style="color:#60a5fa;">{stats['total']}</div>
            <div class="stat-label">Total Requests</div>
        </div>
        <div class="stat-card">
            <div class="accent" style="background:#fbbf24;"></div>
            <div class="stat-num" style="color:#fbbf24;">{stats['pending']}</div>
            <div class="stat-label">Pending Review</div>
        </div>
        <div class="stat-card">
            <div class="accent" style="background:#34d399;"></div>
            <div class="stat-num" style="color:#34d399;">{stats['approved']}</div>
            <div class="stat-label">Approved</div>
        </div>
        <div class="stat-card">
            <div class="accent" style="background:#ef4444;"></div>
            <div class="stat-num" style="color:#ef4444;">{stats['rejected']}</div>
            <div class="stat-label">Rejected</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.2, 1])

    with col1:
        st.markdown('<div class="section-title"><span class="dot"></span> Recent Requests</div>', unsafe_allow_html=True)
        all_leaves = api_get("/leaves/") or []
        if all_leaves:
            for lv in all_leaves[:5]:
                emp_name = emp_map.get(lv["employee_id"], f"Emp #{lv['employee_id']}")
                days = days_count(lv["start_date"], lv["end_date"])
                st.markdown(f"""
                <div class="leave-card">
                    <div class="leave-card-header">
                        <div>
                            <div class="leave-card-name">{emp_name}</div>
                            <div class="leave-card-type">{lv['leave_type']} Leave &mdash; {days} day{"s" if days != 1 else ""}</div>
                        </div>
                        {badge_html(lv['status'])}
                    </div>
                    <div class="leave-card-dates">📅 {lv['start_date']} → {lv['end_date']}</div>
                    <div class="leave-card-reason">"{lv['reason']}"</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="empty-state"><div class="icon">🍃</div><p>No leave requests yet</p></div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-title"><span class="dot"></span> Registered Employees</div>', unsafe_allow_html=True)
        if employees:
            for emp in employees:
                st.markdown(f"""
                <div class="leave-card">
                    <div class="leave-card-name">{emp['name']}</div>
                    <div class="leave-card-type">{emp['department']}</div>
                    <div class="leave-card-dates">✉️ {emp['email']}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="empty-state"><div class="icon">👥</div><p>No employees registered</p></div>', unsafe_allow_html=True)

# ── Apply Leave ───────────────────────────────────────────────────────────────
elif page == "📝 Apply Leave":
    st.markdown('<div class="section-title"><span class="dot"></span> Apply for Leave</div>', unsafe_allow_html=True)

    if not employees:
        st.warning("No employees found. Please register an employee first.")
    else:
        with st.form("apply_form"):
            st.markdown('<div class="form-box">', unsafe_allow_html=True)

            emp_options = {f"{e['name']} ({e['department']})": e["id"] for e in employees}
            selected_emp = st.selectbox("Employee", list(emp_options.keys()))

            col1, col2 = st.columns(2)
            with col1:
                leave_type = st.selectbox("Leave Type", ["Sick", "Casual", "Annual", "Maternity", "Paternity", "Unpaid"])
                start_date = st.date_input("Start Date", min_value=date.today())
            with col2:
                end_date = st.date_input("End Date", min_value=date.today(), value=date.today() + timedelta(days=1))

            reason = st.text_area("Reason", placeholder="Brief reason for your leave request…", height=100)
            st.markdown('</div>', unsafe_allow_html=True)

            submitted = st.form_submit_button("🌿 Submit Leave Request", use_container_width=True)
            if submitted:
                payload = {
                    "employee_id": emp_options[selected_emp],
                    "leave_type":  leave_type,
                    "start_date":  str(start_date),
                    "end_date":    str(end_date),
                    "reason":      reason,
                }
                resp, code = api_post("/leaves/", payload)
                if code == 200:
                    st.success(f"✅ Leave request submitted! Request ID: #{resp['id']}")
                    st.balloons()
                else:
                    st.error(f"❌ {resp.get('detail', 'Something went wrong')}")

# ── My Requests ───────────────────────────────────────────────────────────────
elif page == "📋 My Requests":
    st.markdown('<div class="section-title"><span class="dot"></span> My Leave Requests</div>', unsafe_allow_html=True)

    if not employees:
        st.info("No employees registered yet.")
    else:
        emp_options = {f"{e['name']} ({e['department']})": e["id"] for e in employees}
        selected = st.selectbox("Select Employee", list(emp_options.keys()))
        emp_id   = emp_options[selected]
        leaves   = api_get(f"/leaves/employee/{emp_id}") or []

        if leaves:
            for lv in leaves:
                days = days_count(lv["start_date"], lv["end_date"])
                st.markdown(f"""
                <div class="leave-card">
                    <div class="leave-card-header">
                        <div>
                            <div class="leave-card-name">{lv['leave_type']} Leave &nbsp;·&nbsp; #{lv['id']}</div>
                            <div class="leave-card-dates">📅 {lv['start_date']} → {lv['end_date']} &nbsp;({days} day{"s" if days != 1 else ""})</div>
                        </div>
                        {badge_html(lv['status'])}
                    </div>
                    <div class="leave-card-reason">"{lv['reason']}"</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="empty-state"><div class="icon">🍃</div><p>No leave requests found for this employee.</p></div>', unsafe_allow_html=True)

# ── Edit / Delete ─────────────────────────────────────────────────────────────
elif page == "✏️ Edit / Delete":
    st.markdown('<div class="section-title"><span class="dot"></span> Edit or Delete Leave Requests</div>', unsafe_allow_html=True)
    st.caption("⚠️ Only **Pending** requests can be modified or removed.")

    if not employees:
        st.info("No employees registered.")
    else:
        emp_options = {f"{e['name']} ({e['department']})": e["id"] for e in employees}
        selected = st.selectbox("Select Employee", list(emp_options.keys()))
        emp_id   = emp_options[selected]
        leaves   = [l for l in (api_get(f"/leaves/employee/{emp_id}") or []) if l["status"] == "Pending"]

        if not leaves:
            st.markdown('<div class="empty-state"><div class="icon">✅</div><p>No pending requests to edit.</p></div>', unsafe_allow_html=True)
        else:
            leave_opts = {f"#{l['id']} — {l['leave_type']} ({l['start_date']} → {l['end_date']})": l for l in leaves}
            selected_lv = st.selectbox("Select Pending Request", list(leave_opts.keys()))
            lv = leave_opts[selected_lv]

            tab1, tab2 = st.tabs(["✏️ Edit", "🗑️ Delete"])

            with tab1:
                with st.form("edit_form"):
                    col1, col2 = st.columns(2)
                    with col1:
                        new_type  = st.selectbox("Leave Type", ["Sick","Casual","Annual","Maternity","Paternity","Unpaid"],
                                                 index=["Sick","Casual","Annual","Maternity","Paternity","Unpaid"].index(lv["leave_type"]))
                        new_start = st.date_input("Start Date", value=date.fromisoformat(lv["start_date"]), min_value=date.today())
                    with col2:
                        new_end = st.date_input("End Date", value=date.fromisoformat(lv["end_date"]), min_value=date.today())
                    new_reason = st.text_area("Reason", value=lv["reason"], height=90)

                    if st.form_submit_button("💾 Save Changes", use_container_width=True):
                        payload = {
                            "leave_type": new_type,
                            "start_date": str(new_start),
                            "end_date":   str(new_end),
                            "reason":     new_reason,
                        }
                        resp, code = api_put(f"/leaves/{lv['id']}", payload)
                        if code == 200:
                            st.success("✅ Leave request updated successfully!")
                            st.rerun()
                        else:
                            st.error(f"❌ {resp.get('detail', 'Update failed')}")

            with tab2:
                st.markdown(f"""
                <div class="leave-card" style="border-color:#ef4444;background:rgba(239,68,68,0.05);">
                    <div class="leave-card-name">You are about to permanently delete this request.</div>
                    <div class="leave-card-dates">#{lv['id']} · {lv['leave_type']} · {lv['start_date']} → {lv['end_date']}</div>
                    <div class="leave-card-reason">"{lv['reason']}"</div>
                </div>
                """, unsafe_allow_html=True)

                if st.button("🗑️ Confirm Delete", type="primary", use_container_width=True):
                    code = api_delete(f"/leaves/{lv['id']}")
                    if code == 200:
                        st.success("✅ Request deleted.")
                        st.rerun()
                    else:
                        st.error("❌ Deletion failed.")

# ── Register Employee ─────────────────────────────────────────────────────────
elif page == "👤 Register":
    st.markdown('<div class="section-title"><span class="dot"></span> Register New Employee</div>', unsafe_allow_html=True)

    with st.form("reg_form"):
        col1, col2 = st.columns(2)
        with col1:
            name  = st.text_input("Full Name", placeholder="e.g. Arjun Sharma")
            email = st.text_input("Email Address", placeholder="arjun@company.com")
        with col2:
            dept = st.selectbox("Department", ["Engineering", "Design", "Marketing", "HR", "Finance", "Operations", "Sales", "Legal"])

        if st.form_submit_button("➕ Register Employee", use_container_width=True):
            resp, code = api_post("/employees/", {"name": name, "email": email, "department": dept})
            if code == 200:
                st.success(f"✅ Employee **{resp['name']}** registered! (ID: #{resp['id']})")
            else:
                st.error(f"❌ {resp.get('detail', 'Registration failed')}")

# ── All Requests (Admin) ──────────────────────────────────────────────────────
elif page == "📋 All Requests":
    st.markdown('<div class="section-title"><span class="dot"></span> All Leave Requests</div>', unsafe_allow_html=True)

    leaves = api_get("/leaves/") or []
    filter_status = st.selectbox("Filter by Status", ["All", "Pending", "Approved", "Rejected"])

    if filter_status != "All":
        leaves = [l for l in leaves if l["status"] == filter_status]

    if leaves:
        for lv in leaves:
            emp_name = emp_map.get(lv["employee_id"], f"Emp #{lv['employee_id']}")
            days = days_count(lv["start_date"], lv["end_date"])
            st.markdown(f"""
            <div class="leave-card">
                <div class="leave-card-header">
                    <div>
                        <div class="leave-card-name">{emp_name} &nbsp;<span style="font-size:12px;color:#6b7280;font-family:'DM Sans'">#{lv['id']}</span></div>
                        <div class="leave-card-type">{lv['leave_type']} Leave &mdash; {days} day{"s" if days != 1 else ""}</div>
                        <div class="leave-card-dates">📅 {lv['start_date']} → {lv['end_date']}</div>
                    </div>
                    {badge_html(lv['status'])}
                </div>
                <div class="leave-card-reason">"{lv['reason']}"</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="empty-state"><div class="icon">🍃</div><p>No requests found.</p></div>', unsafe_allow_html=True)

# ── Approve / Reject (Admin) ──────────────────────────────────────────────────
elif page == "✅ Approve / Reject":
    st.markdown('<div class="section-title"><span class="dot"></span> Review Pending Requests</div>', unsafe_allow_html=True)

    pending = [l for l in (api_get("/leaves/") or []) if l["status"] == "Pending"]

    if not pending:
        st.markdown("""
        <div class="empty-state">
            <div class="icon">🎉</div>
            <p>No pending requests — all caught up!</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        for lv in pending:
            emp_name = emp_map.get(lv["employee_id"], f"Emp #{lv['employee_id']}")
            days = days_count(lv["start_date"], lv["end_date"])

            with st.container():
                st.markdown(f"""
                <div class="leave-card">
                    <div class="leave-card-header">
                        <div>
                            <div class="leave-card-name">{emp_name}</div>
                            <div class="leave-card-type">{lv['leave_type']} Leave &mdash; {days} day{"s" if days != 1 else ""}</div>
                            <div class="leave-card-dates">📅 {lv['start_date']} → {lv['end_date']}</div>
                        </div>
                        {badge_html(lv['status'])}
                    </div>
                    <div class="leave-card-reason">"{lv['reason']}"</div>
                </div>
                """, unsafe_allow_html=True)

                col1, col2, _ = st.columns([1, 1, 3])
                with col1:
                    if st.button(f"✅ Approve #{lv['id']}", key=f"approve_{lv['id']}"):
                        resp, code = api_patch(f"/leaves/{lv['id']}/approve")
                        if code == 200:
                            st.success(f"Approved #{lv['id']}")
                            st.rerun()
                        else:
                            st.error(resp.get("detail", "Failed"))
                with col2:
                    if st.button(f"❌ Reject #{lv['id']}", key=f"reject_{lv['id']}"):
                        resp, code = api_patch(f"/leaves/{lv['id']}/reject")
                        if code == 200:
                            st.error(f"Rejected #{lv['id']}")
                            st.rerun()
                        else:
                            st.error(resp.get("detail", "Failed"))

                st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

# ── Employees (Admin) ─────────────────────────────────────────────────────────
elif page == "👥 Employees":
    st.markdown('<div class="section-title"><span class="dot"></span> All Employees</div>', unsafe_allow_html=True)

    if employees:
        for emp in employees:
            emp_leaves = api_get(f"/leaves/employee/{emp['id']}") or []
            pending_c  = sum(1 for l in emp_leaves if l["status"] == "Pending")
            approved_c = sum(1 for l in emp_leaves if l["status"] == "Approved")

            st.markdown(f"""
            <div class="leave-card">
                <div class="leave-card-header">
                    <div>
                        <div class="leave-card-name">{emp['name']}</div>
                        <div class="leave-card-type">{emp['department']}</div>
                        <div class="leave-card-dates">✉️ {emp['email']}</div>
                    </div>
                    <div style="text-align:right;font-size:12px;color:#6b7280;">
                        📋 {len(emp_leaves)} requests<br>
                        <span style="color:#fbbf24;">{pending_c} pending</span> &nbsp;·&nbsp;
                        <span style="color:#34d399;">{approved_c} approved</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="empty-state"><div class="icon">👥</div><p>No employees registered yet.</p></div>', unsafe_allow_html=True)
