import streamlit as st
import sqlite3
from auth import AuthManager
from db import DatabaseManager
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Healthcare Management System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
DatabaseManager.initialize_db()

# Custom CSS
st.markdown("""
<style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .main-header {
        text-align: center;
        padding: 40px 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        margin-bottom: 30px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
    }
    
    .main-header h1 {
        font-size: 2.5em;
        margin-bottom: 10px;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    .main-header p {
        font-size: 1.1em;
        opacity: 0.95;
    }
    
    .card {
        background: white;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        padding: 30px;
        margin-bottom: 20px;
        border-left: 5px solid #0066cc;
    }
    
    .form-group {
        margin-bottom: 20px;
    }
    
    label {
        display: block;
        margin-bottom: 8px;
        font-weight: 600;
        color: #1a1a1a;
    }
    
    .btn-primary {
        background: #0066cc;
        color: white;
        padding: 12px 25px;
        border-radius: 8px;
        border: none;
        cursor: pointer;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .btn-primary:hover {
        background: #0052a3;
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 102, 204, 0.3);
    }
    
    .badge-pending {
        background: #fff3cd;
        color: #856404;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
    }
    
    .badge-approved {
        background: #d4edda;
        color: #155724;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
    }
    
    .badge-rejected {
        background: #f8d7da;
        color: #721c24;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
    }
    
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 20px;
        border-left: 4px solid #28a745;
    }
    
    .error-message {
        background: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 20px;
        border-left: 4px solid #cc0000;
    }
    
    .info-message {
        background: #d1ecf1;
        color: #0c5460;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 20px;
        border-left: 4px solid #0066cc;
    }
    
    .stTabs [data-baseweb="tab-list"] button {
        font-weight: 600;
        padding: 12px 25px;
    }
    
    .welcome-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 40px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .welcome-box h2 {
        font-size: 2em;
        margin-bottom: 15px;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 20px;
        margin-top: 30px;
    }
    
    .feature-card {
        background: white;
        padding: 20px;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .feature-card h3 {
        color: #0066cc;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.role = None

def logout():
    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.role = None
    st.rerun()

def render_welcome_page():
    """Render welcome page"""
    st.markdown("""
    <div class="welcome-box">
        <h2>🏥 Healthcare Management System</h2>
        <p style="font-size: 1.1em; margin-bottom: 20px;">Your trusted online appointment management platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📅 Easy Booking</h3>
            <p>Book appointments in just a few clicks with our intuitive interface</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>✅ Quick Approval</h3>
            <p>Get instant confirmation status for your appointments</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>🔒 Secure</h3>
            <p>Your data is protected with enterprise-grade security</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔐 Login", use_container_width=True, key="welcome_login"):
            st.session_state.page = "login"
            st.rerun()
    
    with col2:
        if st.button("📝 Sign Up", use_container_width=True, key="welcome_signup"):
            st.session_state.page = "signup"
            st.rerun()

def render_login_page():
    """Render login page"""
    st.markdown("""
    <div class="main-header">
        <h1>🔐 Login</h1>
        <p>Access your healthcare account</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        tab1, tab2 = st.tabs(["Login", "Forgot Password"])
        
        with tab1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            
            username = st.text_input("👤 Username", key="login_username")
            password = st.text_input("🔑 Password", type="password", key="login_password")
            
            if st.button("🔓 Login", use_container_width=True, key="login_btn"):
                if username and password:
                    user = AuthManager.get_user(username)
                    if user and AuthManager.verify_password(password, user['password']):
                        st.session_state.authenticated = True
                        st.session_state.user_id = user['id']
                        st.session_state.username = user['username']
                        st.session_state.role = user['role']
                        st.success("✅ Login successful!")
                        st.session_state.page = None
                        st.rerun()
                    else:
                        st.error("❌ Invalid username or password")
                else:
                    st.error("❌ Please enter both username and password")
            
            if st.button("← Back to Home", use_container_width=True, key="login_back"):
                st.session_state.page = None
                st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with tab2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            
            reset_username = st.text_input("👤 Username", key="reset_username")
            user_data = AuthManager.get_user(reset_username) if reset_username else None
            
            if user_data:
                st.info(f"🔒 Security Question: {user_data['security_question']}")
                security_answer = st.text_input("Answer the security question:", key="security_answer")
                new_password = st.text_input("🔑 New Password", type="password", key="new_password")
                confirm_password = st.text_input("🔑 Confirm Password", type="password", key="confirm_password")
                
                if st.button("🔄 Reset Password", use_container_width=True, key="reset_btn"):
                    if not security_answer or not new_password or not confirm_password:
                        st.error("❌ Please fill all fields")
                    elif new_password != confirm_password:
                        st.error("❌ Passwords do not match")
                    elif not AuthManager.verify_security_answer(reset_username, security_answer):
                        st.error("❌ Incorrect security answer")
                    else:
                        if AuthManager.reset_password(reset_username, new_password):
                            st.success("✅ Password reset successfully!")
                        else:
                            st.error("❌ Failed to reset password")
            
            st.markdown('</div>', unsafe_allow_html=True)

def render_signup_page():
    """Render signup page"""
    st.markdown("""
    <div class="main-header">
        <h1>📝 Sign Up</h1>
        <p>Create your healthcare account</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        
        username = st.text_input("👤 Username", key="signup_username")
        email = st.text_input("📧 Email", key="signup_email")
        password = st.text_input("🔑 Password", type="password", key="signup_password")
        confirm_pwd = st.text_input("🔑 Confirm Password", type="password", key="signup_confirm")
        
        st.markdown("---")
        st.subheader("🔒 Security Question")
        
        questions = [
            "What is your mother's maiden name?",
            "What was the name of your first pet?",
            "What is your favorite book?",
            "In what city were you born?",
            "What is your favorite movie?"
        ]
        
        security_question = st.selectbox("Choose a security question:", questions)
        security_answer = st.text_input("Answer:", key="security_answer_signup")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("✅ Sign Up", use_container_width=True, key="signup_btn"):
                if not all([username, email, password, confirm_pwd, security_answer]):
                    st.error("❌ Please fill all fields")
                elif password != confirm_pwd:
                    st.error("❌ Passwords do not match")
                elif len(password) < 6:
                    st.error("❌ Password must be at least 6 characters")
                else:
                    if AuthManager.create_user(username, password, email, "user", 
                                              security_question, security_answer):
                        st.success("✅ Account created successfully! Please login.")
                        st.session_state.page = "login"
                        st.rerun()
                    else:
                        st.error("❌ Username or email already exists")
        
        with col2:
            if st.button("← Back", use_container_width=True, key="signup_back"):
                st.session_state.page = None
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)

# Main app logic
if not st.session_state.authenticated:
    page = st.session_state.get("page", None)
    
    if page == "login":
        render_login_page()
    elif page == "signup":
        render_signup_page()
    else:
        render_welcome_page()
else:
    # Authenticated user
    with st.sidebar:
        st.markdown(f"### 👤 Welcome, {st.session_state.username}!")
        st.markdown(f"**Role:** {st.session_state.role.capitalize()}")
        st.markdown("---")
        
        if st.button("🚪 Logout", use_container_width=True):
            logout()
    
    # Route to appropriate dashboard
    if st.session_state.role == "admin":
        st.markdown("""
        <div class="main-header">
            <h1>👨‍💼 Admin Dashboard</h1>
            <p>Manage appointments and user requests</p>
        </div>
        """, unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["📋 Pending Requests", "📅 All Appointments"])
        
        with tab1:
            st.subheader("Pending Appointment Requests")
            pending = DatabaseManager.get_pending_appointments()
            
            if pending:
                for apt in pending:
                    col1, col2, col3 = st.columns([2, 1, 1])
                    
                    with col1:
                        st.markdown(f"""
                        <div class="card">
                            <strong>👤 Patient:</strong> {apt['username']}<br>
                            <strong>📧 Email:</strong> {apt['email']}<br>
                            <strong>📅 Date:</strong> {apt['appointment_date']}<br>
                            <strong>⏰ Time:</strong> {apt['appointment_time']}<br>
                            <strong>📝 Reason:</strong> {apt['reason']}<br>
                            <strong>📋 Status:</strong> <span class="badge-pending">Pending</span>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col2:
                        doctor = st.text_input(f"Doctor for {apt['id']}:", key=f"doctor_{apt['id']}")
                    
                    with col3:
                        if st.button("✅ Approve", key=f"approve_{apt['id']}", use_container_width=True):
                            if DatabaseManager.approve_appointment(apt['id'], doctor or "Dr. Not Assigned"):
                                st.success("✅ Appointment approved!")
                                st.rerun()
                        
                        if st.button("❌ Reject", key=f"reject_{apt['id']}", use_container_width=True):
                            if DatabaseManager.reject_appointment(apt['id']):
                                st.success("✅ Appointment rejected!")
                                st.rerun()
            else:
                st.info("ℹ️ No pending appointment requests")
        
        with tab2:
            st.subheader("All Appointments")
            all_apts = DatabaseManager.get_all_appointments()
            
            if all_apts:
                df = pd.DataFrame(all_apts)
                st.dataframe(df[['id', 'username', 'email', 'appointment_date', 'appointment_time', 'reason', 'status', 'doctor_assigned']], 
                           use_container_width=True)
            else:
                st.info("ℹ️ No appointments found")
    
    else:
        # User dashboard
        st.markdown("""
        <div class="main-header">
            <h1>👤 User Dashboard</h1>
            <p>Book and manage your appointments</p>
        </div>
        """, unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["📅 Book Appointment", "📋 My Appointments"])
        
        with tab1:
            st.subheader("Book a New Appointment")
            
            st.markdown('<div class="card">', unsafe_allow_html=True)
            
            apt_date = st.date_input("📅 Appointment Date")
            apt_time = st.time_input("⏰ Appointment Time")
            reason = st.text_area("📝 Reason for Visit")
            
            if st.button("✅ Book Appointment", use_container_width=True):
                if reason:
                    if DatabaseManager.create_appointment(st.session_state.user_id, 
                                                         str(apt_date), str(apt_time), reason):
                        st.success("✅ Appointment booked! Awaiting admin approval.")
                        st.rerun()
                    else:
                        st.error("❌ Failed to book appointment")
                else:
                    st.error("❌ Please fill all fields")
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with tab2:
            st.subheader("My Appointments")
            
            user_apts = DatabaseManager.get_user_appointments(st.session_state.user_id)
            
            if user_apts:
                for apt in user_apts:
                    status_badge = f"badge-{apt['status']}"
                    st.markdown(f"""
                    <div class="card">
                        <strong>📅 Date:</strong> {apt['appointment_date']}<br>
                        <strong>⏰ Time:</strong> {apt['appointment_time']}<br>
                        <strong>📝 Reason:</strong> {apt['reason']}<br>
                        <strong>👨‍⚕️ Doctor:</strong> {apt['doctor_assigned'] or 'Not assigned yet'}<br>
                        <strong>📋 Status:</strong> <span class="{status_badge}">{apt['status'].upper()}</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("ℹ️ You have no appointments yet. Book one to get started!")