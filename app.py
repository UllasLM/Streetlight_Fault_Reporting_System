import streamlit as st
from database import init_db, add_report, get_reports, get_report, update_status
from agents import FaultCoordinator

st.set_page_config(page_title="LightWatch | Streetlight Fault Portal", page_icon="💡", layout="wide")

init_db()
coordinator = FaultCoordinator()

st.markdown("""
<style>
    .block-container {padding-top: 2rem; max-width: 1150px;}
    .main-title {font-size: 2.25rem; font-weight: 750; color: #172331;}
    .subtle {color: #687787;}
    div[data-testid="stMetric"] {background: white; border: 1px solid #e4eaf0; padding: 15px; border-radius: 12px;}
    .agent-box {background: #eaf4f7; padding: 16px 18px; border-radius: 12px; border: 1px solid #d5e8ed;}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"
if "selected_report" not in st.session_state:
    st.session_state.selected_report = None

def show_dashboard():
    st.markdown('<div class="main-title">💡 LightWatch</div>', unsafe_allow_html=True)
    st.caption("AI-assisted streetlight fault reporting and maintenance dashboard")
    reports = get_reports()
    total = len(reports)
    open_count = sum(r["status"] == "Open" for r in reports)
    progress_count = sum(r["status"] == "In Progress" for r in reports)
    resolved_count = sum(r["status"] == "Resolved" for r in reports)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total reports", total)
    c2.metric("Open", open_count)
    c3.metric("In progress", progress_count)
    c4.metric("Resolved", resolved_count)

    st.divider()
    left, right = st.columns([3, 1])
    left.subheader("Recent complaints")
    if right.button("＋ Report a fault", use_container_width=True):
        st.session_state.page = "Report a fault"
        st.rerun()

    if not reports:
        st.info("No reports yet. Select **Report a fault** to submit your first sample complaint.")
        return

    for r in reports:
        with st.container(border=True):
            col1, col2, col3, col4 = st.columns([1, 3, 2, 1])
            col1.markdown(f"**#{r['id']}**")
            col2.markdown(f"**{r['location']}**  \n{r['category']}")
            priority_icon = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Normal": "🟢"}.get(r["priority"], "")
            col3.markdown(f"{priority_icon} **{r['priority']}**  \n{r['status']}")
            if col4.button("View", key=f"view_{r['id']}"):
                st.session_state.selected_report = r["id"]
                st.session_state.page = "Report details"
                st.rerun()

def show_report_form():
    st.title("📝 Report a streetlight fault")
    st.write("Enter the location and describe what you noticed. The agent workflow will assess the report and recommend the right team.")
    st.markdown("""
    <div class="agent-box"><b>🤖 What happens next?</b><br>
    1. Triage Agent checks the description and estimates priority.<br>
    2. Routing Agent selects the maintenance department.<br>
    3. Response Agent prepares an acknowledgement.</div>
    """, unsafe_allow_html=True)
    with st.form("fault_form", clear_on_submit=True):
        name = st.text_input("Your name", placeholder="e.g. Alex")
        location = st.text_input("Street / area / landmark", placeholder="e.g. 5th Main Road, HSR Layout")
        description = st.text_area("Describe the fault", placeholder="e.g. Streetlight is not working and the road is dark...", height=130)
        submitted = st.form_submit_button("Analyse and submit report", type="primary", use_container_width=True)

    if submitted:
        if not name.strip() or not location.strip() or not description.strip():
            st.error("Please fill in all required fields.")
        else:
            decision = coordinator.handle_report(description, location)
            report_id = add_report(
                name.strip(), location.strip(), description.strip(),
                decision["category"], decision["priority"], decision["department"],
                decision["recommended_action"], decision["acknowledgement"]
            )
            st.success(f"Report #{report_id} submitted. The agents have analysed and routed it.")
            st.session_state.selected_report = report_id
            st.session_state.page = "Report details"
            st.rerun()
    st.warning("For immediate danger such as exposed wires or fire, stay away and contact local emergency services. This student prototype is not an emergency service.")

def show_details():
    report_id = st.session_state.selected_report
    item = get_report(report_id) if report_id else None
    if not item:
        st.error("Report not found.")
        if st.button("Back to dashboard"):
            st.session_state.page = "Dashboard"
            st.rerun()
        return

    if st.button("← Back to dashboard"):
        st.session_state.page = "Dashboard"
        st.rerun()

    st.title(f"Report #{item['id']} — {item['category']}")
    st.caption(f"{item['location']} · Submitted {item['created_at']}")
    icon = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Normal": "🟢"}.get(item["priority"], "")
    st.subheader(f"{icon} {item['priority']} priority")

    left, right = st.columns(2)
    with left:
        st.subheader("🤖 Agent analysis")
        st.write("**Recommended response**")
        st.write(item["recommended_action"])
        st.write("**Assigned department**")
        st.write(item["department"])
        st.write("**Original description**")
        st.write(item["description"])
    with right:
        st.subheader("🛠️ Maintenance workflow")
        new_status = st.selectbox(
            "Update report status",
            ["Open", "In Progress", "Resolved"],
            index=["Open", "In Progress", "Resolved"].index(item["status"])
        )
        if st.button("Save status", type="primary"):
            update_status(item["id"], new_status)
            st.success("Report status updated.")
            st.rerun()
        st.divider()
        st.subheader("Automated acknowledgement")
        st.info(item["acknowledgement"])

with st.sidebar:
    st.title("💡 LightWatch")
    st.caption("Streetlight Fault Management")
    st.divider()
    page = st.radio("Navigation", ["Dashboard", "Report a fault"], index=0 if st.session_state.page == "Dashboard" else 1 if st.session_state.page == "Report a fault" else 0)
    if page != st.session_state.page and page in ["Dashboard", "Report a fault"]:
        st.session_state.page = page
        st.rerun()
    st.divider()
    st.caption("Prototype · Python + Streamlit + SQLite")

if st.session_state.page == "Dashboard":
    show_dashboard()
elif st.session_state.page == "Report a fault":
    show_report_form()
else:
    show_details()
