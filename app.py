import streamlit as st
from src.data_loader import load_data
from src.viz import create_visualizations
import time

def normalize_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df

def animated_metric(label, value, prefix="", suffix=""):
    """Create animated counting metric"""
    placeholder = st.empty()
    
    if isinstance(value, (int, float)):
        steps = 20
        for i in range(steps + 1):
            current = value * (i / steps)
            if isinstance(value, int):
                placeholder.metric(label, f"{prefix}{int(current)}{suffix}")
            else:
                placeholder.metric(label, f"{prefix}{current:.2f}{suffix}")
            time.sleep(0.02)
    else:
        placeholder.metric(label, f"{prefix}{value}{suffix}")

# Main app
st.set_page_config(
    page_title="Student Sleep Analysis Dashboard",
    page_icon="😴",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS with animations and glassmorphism
st.markdown("""
    <style>
    /* Dark theme configuration */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0e1117 0%, #1a1d2e 100%);
    }
    [data-testid="stHeader"] {
        background-color: rgba(14, 17, 23, 0.8);
        backdrop-filter: blur(10px);
    }
    .main > div {
        padding-top: 2rem;
    }
    
    /* Animated gradient title */
    h1 {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient 3s ease infinite;
        font-size: 2.8rem !important;
        font-weight: 800 !important;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    h2, h3 {
        color: #ffffff !important;
    }
    
    /* Glassmorphism metrics */
    .stMetric {
        background: rgba(46, 52, 70, 0.5);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .stMetric:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.5);
    }
    
    [data-testid="stMetricValue"] {
        color: #ffffff;
        font-size: 2rem !important;
        font-weight: 700;
    }
    
    [data-testid="stMetricLabel"] {
        color: #b0b0b0;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Markdown text */
    .stMarkdown {
        color: #e0e0e0;
    }
    
    /* Dividers with glow */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 2rem 0;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e2130 0%, #2d3142 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdown"] {
        color: #ffffff;
    }
    
    /* Dataframe styling */
    .dataframe {
        color: #ffffff !important;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Success/Info boxes with glow */
    .stSuccess {
        background: rgba(0, 255, 127, 0.1);
        border-left: 4px solid #00ff7f;
        border-radius: 10px;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.8; }
    }
    
    /* Download button styling */
    .download-section {
        background: rgba(46, 52, 70, 0.3);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin: 1rem 0;
    }
    
    /* Slider styling */
    .stSlider > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    </style>
    """, unsafe_allow_html=True)

DATA_PATH = "data/student_sleep_patterns.csv"

# Loading animation
with st.spinner('🚀 Loading dashboard...'):
    try:
        df = load_data(DATA_PATH)
        df = normalize_column_names(df)
        time.sleep(0.5)  # Brief pause for loading effect
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        st.stop()

# Sidebar Navigation with icons
st.sidebar.markdown("## 🎯 Navigation")
page = st.sidebar.radio(
    "Select Page:",
    ["🏠 Dashboard", "📊 Dataset Overview", "🔮 Predictions", "⚖️ Comparison"],
    index=0
)

# Sidebar Filters
st.sidebar.markdown("---")
st.sidebar.markdown("## 🎛️ Filters")

# CGPA Filter
if 'cgpa' in df.columns:
    cgpa_range = st.sidebar.slider(
        "CGPA Range",
        float(df['cgpa'].min()),
        float(df['cgpa'].max()),
        (float(df['cgpa'].min()), float(df['cgpa'].max())),
        0.1
    )
    df_filtered = df[(df['cgpa'] >= cgpa_range[0]) & (df['cgpa'] <= cgpa_range[1])]
else:
    df_filtered = df.copy()

# Sleep Hours Filter
if 'sleep_hours' in df.columns:
    sleep_range = st.sidebar.slider(
        "Sleep Hours Range",
        float(df['sleep_hours'].min()),
        float(df['sleep_hours'].max()),
        (float(df['sleep_hours'].min()), float(df['sleep_hours'].max())),
        0.5
    )
    df_filtered = df_filtered[(df_filtered['sleep_hours'] >= sleep_range[0]) & 
                               (df_filtered['sleep_hours'] <= sleep_range[1])]

# Study Hours Filter
if 'study_hours_per_day' in df.columns:
    study_range = st.sidebar.slider(
        "Study Hours Range",
        float(df['study_hours_per_day'].min()),
        float(df['study_hours_per_day'].max()),
        (float(df['study_hours_per_day'].min()), float(df['study_hours_per_day'].max())),
        0.5
    )
    df_filtered = df_filtered[(df_filtered['study_hours_per_day'] >= study_range[0]) & 
                               (df_filtered['study_hours_per_day'] <= study_range[1])]

# Theme Toggle
st.sidebar.markdown("---")
st.sidebar.markdown("## 🎨 Theme")
theme = st.sidebar.selectbox("Color Scheme", ["Cosmic Purple", "Ocean Blue", "Sunset Orange"])

# Reset Filters Button
if st.sidebar.button("🔄 Reset All Filters"):
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Showing {len(df_filtered)} of {len(df)} records**")

# =============================================================================
# PAGE: DASHBOARD
# =============================================================================
if page == "🏠 Dashboard":
    # Title and Introduction
    st.title("🎓 Student Sleep Patterns & Academic Performance")
    st.markdown("""
    <div style='background: rgba(46, 52, 70, 0.3); padding: 1.5rem; border-radius: 15px; border-left: 4px solid #667eea;'>
    Explore the fascinating relationships between sleep patterns, lifestyle factors, and academic success. 
    This interactive dashboard uses advanced visualizations to uncover insights that can help students optimize their performance.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)

    # Key Metrics Section with Animation
    st.subheader("📊 Key Statistics")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        avg_sleep = df_filtered['sleep_hours'].mean() if 'sleep_hours' in df_filtered.columns else 0
        st.metric("Avg Sleep", f"{avg_sleep:.1f} hrs", delta=f"{avg_sleep - 7.5:.1f} from ideal")
    
    with col2:
        avg_cgpa = df_filtered['cgpa'].mean() if 'cgpa' in df_filtered.columns else 0
        st.metric("Avg CGPA", f"{avg_cgpa:.2f}", delta=f"{((avg_cgpa/10)*100):.0f}%")
    
    with col3:
        avg_study = df_filtered['study_hours_per_day'].mean() if 'study_hours_per_day' in df_filtered.columns else 0
        st.metric("Avg Study", f"{avg_study:.1f} hrs", delta="per day")
    
    with col4:
        avg_quality = df_filtered['sleep_quality'].mean() if 'sleep_quality' in df_filtered.columns else 0
        st.metric("Sleep Quality", f"{avg_quality:.1f}/10", delta=f"{(avg_quality/10*100):.0f}%")
    
    with col5:
        total_students = len(df_filtered)
        st.metric("Students", f"{total_students}", delta=f"{(total_students/len(df)*100):.0f}% of total")

    st.markdown("---")

    # Main Visualizations
    create_visualizations(df_filtered)
    
    # Download Section
    st.markdown("---")
    st.markdown("### 📥 Export Data")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        csv = df_filtered.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📊 Download Filtered Data (CSV)",
            data=csv,
            file_name="filtered_student_data.csv",
            mime="text/csv"
        )
    
    with col2:
        st.download_button(
            label="📈 Download Statistics (CSV)",
            data=df_filtered.describe().to_csv().encode('utf-8'),
            file_name="statistics_summary.csv",
            mime="text/csv"
        )

# =============================================================================
# PAGE: DATASET OVERVIEW
# =============================================================================
elif page == "📊 Dataset Overview":
    st.title("📋 Dataset Overview")
    
    # Dataset Summary
    st.subheader("📊 Dataset Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", len(df))
    with col2:
        st.metric("Total Features", len(df.columns))
    with col3:
        st.metric("Numeric Features", len(df.select_dtypes(include=['number']).columns))
    with col4:
        missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns)) * 100)
        st.metric("Missing Data", f"{missing_pct:.1f}%")
    
    st.markdown("---")
    
    # Statistical Summary
    st.subheader("📈 Statistical Summary")
    st.dataframe(
        df.describe().style.background_gradient(cmap='viridis', axis=1),
        use_container_width=True,
        height=400
    )
    
    st.markdown("---")
    
    # Sample Dataset
    st.subheader("🔍 Sample Dataset (First 20 Records)")
    st.dataframe(
        df.head(20),
        use_container_width=True,
        height=500
    )

# =============================================================================
# PAGE: PREDICTIONS (What-If Calculator)
# =============================================================================
elif page == "🔮 Predictions":
    st.title("🔮 Sleep Performance Predictor")
    
    st.markdown("""
    <div style='background: rgba(46, 52, 70, 0.3); padding: 1.5rem; border-radius: 15px; border-left: 4px solid #667eea;'>
    Use this interactive calculator to predict how changes in your sleep habits might affect your academic performance.
    Adjust the sliders below to see projected outcomes based on patterns in the data.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("⚙️ Input Your Habits")
        
        pred_sleep = st.slider("Sleep Hours per Night", 3.0, 12.0, 7.0, 0.5)
        pred_study = st.slider("Study Hours per Day", 1.0, 12.0, 5.0, 0.5)
        pred_quality = st.slider("Sleep Quality (0-10)", 0.0, 10.0, 7.0, 0.5)
        pred_screen = st.slider("Screen Time (hours)", 0.0, 10.0, 3.0, 0.5)
        
        if st.button("🎯 Calculate Prediction", use_container_width=True):
            st.session_state.calc_clicked = True
    
    with col2:
        st.subheader("📈 Predicted Outcomes")
        
        if 'calc_clicked' in st.session_state and st.session_state.calc_clicked:
            # Simple linear regression-based prediction
            if all(col in df.columns for col in ['sleep_hours', 'cgpa']):
                from scipy import stats
                
                # Calculate correlation and prediction
                slope, intercept, r_value, p_value, std_err = stats.linregress(
                    df['sleep_hours'], df['cgpa']
                )
                
                predicted_cgpa = slope * pred_sleep + intercept
                predicted_cgpa = max(0, min(10, predicted_cgpa))  # Clamp between 0-10
                
                # Factor in sleep quality
                quality_factor = (pred_quality / 10) * 0.3
                predicted_cgpa = min(10, predicted_cgpa + quality_factor)
                
                # Display prediction with animation
                st.markdown("### 🎓 Predicted CGPA")
                st.markdown(f"<h1 style='text-align: center; font-size: 4rem;'>{predicted_cgpa:.2f}</h1>", 
                           unsafe_allow_html=True)
                
                # Comparison with average
                avg_cgpa = df['cgpa'].mean()
                diff = predicted_cgpa - avg_cgpa
                
                if diff > 0:
                    st.success(f"✅ {diff:.2f} points above average!")
                elif diff < 0:
                    st.warning(f"⚠️ {abs(diff):.2f} points below average")
                else:
                    st.info("📊 Right at the average")
                
                # Recommendations
                st.markdown("### 💡 Recommendations")
                
                if pred_sleep < 7:
                    st.warning("😴 Consider increasing sleep to 7-8 hours for better performance")
                elif pred_sleep > 9:
                    st.info("🛌 You might be oversleeping. 7-8 hours is typically optimal")
                else:
                    st.success("✅ Your sleep duration is in the optimal range!")
                
                if pred_quality < 6:
                    st.warning("🌙 Focus on improving sleep quality through better sleep hygiene")
                
                if pred_screen > 4:
                    st.warning("📱 High screen time may affect sleep quality. Consider reducing it")
        else:
            st.info("👆 Adjust the sliders and click 'Calculate Prediction' to see results")

# =============================================================================
# PAGE: COMPARISON MODE
# =============================================================================
elif page == "⚖️ Comparison":
    st.title("⚖️ Performance Comparison")
    
    st.markdown("""
    <div style='background: rgba(46, 52, 70, 0.3); padding: 1.5rem; border-radius: 15px; border-left: 4px solid #667eea;'>
    Compare lifestyle habits and outcomes between different performance groups to identify success patterns.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if 'cgpa' in df.columns:
        # Define performance groups
        top_25 = df[df['cgpa'] >= df['cgpa'].quantile(0.75)]
        bottom_25 = df[df['cgpa'] <= df['cgpa'].quantile(0.25)]
        
        st.subheader("📊 Top 25% vs Bottom 25% Performers")
        
        col1, col2, col3 = st.columns(3)
        
        # Sleep Comparison
        with col1:
            st.markdown("### 😴 Sleep Hours")
            top_sleep = top_25['sleep_hours'].mean() if 'sleep_hours' in top_25.columns else 0
            bottom_sleep = bottom_25['sleep_hours'].mean() if 'sleep_hours' in bottom_25.columns else 0
            
            subcol1, subcol2 = st.columns(2)
            with subcol1:
                st.metric("Top 25%", f"{top_sleep:.1f} hrs")
            with subcol2:
                st.metric("Bottom 25%", f"{bottom_sleep:.1f} hrs")
            
            diff = top_sleep - bottom_sleep
            if diff > 0:
                st.success(f"✅ Top performers sleep {diff:.1f} hours more")
            else:
                st.info(f"Bottom group sleeps {abs(diff):.1f} hours more")
        
        # Study Hours Comparison
        with col2:
            st.markdown("### 📚 Study Hours")
            top_study = top_25['study_hours_per_day'].mean() if 'study_hours_per_day' in top_25.columns else 0
            bottom_study = bottom_25['study_hours_per_day'].mean() if 'study_hours_per_day' in bottom_25.columns else 0
            
            subcol1, subcol2 = st.columns(2)
            with subcol1:
                st.metric("Top 25%", f"{top_study:.1f} hrs")
            with subcol2:
                st.metric("Bottom 25%", f"{bottom_study:.1f} hrs")
            
            diff = top_study - bottom_study
            if abs(diff) < 0.5:
                st.info("📊 Similar study hours between groups")
            elif diff > 0:
                st.success(f"✅ Top performers study {diff:.1f} hours more")
            else:
                st.warning(f"⚠️ Bottom group studies {abs(diff):.1f} hours more")
        
        # Sleep Quality Comparison
        with col3:
            st.markdown("### 🌙 Sleep Quality")
            top_quality = top_25['sleep_quality'].mean() if 'sleep_quality' in top_25.columns else 0
            bottom_quality = bottom_25['sleep_quality'].mean() if 'sleep_quality' in bottom_25.columns else 0
            
            subcol1, subcol2 = st.columns(2)
            with subcol1:
                st.metric("Top 25%", f"{top_quality:.1f}/10")
            with subcol2:
                st.metric("Bottom 25%", f"{bottom_quality:.1f}/10")
            
            diff = top_quality - bottom_quality
            if diff > 0:
                st.success(f"✅ Top performers have {diff:.1f} points better quality")
        
        st.markdown("---")
        
        # Visual Comparison
        st.subheader("📈 Visual Comparison")
        
        import plotly.graph_objects as go
        
        categories = ['Sleep Hours', 'Study Hours', 'Sleep Quality', 'CGPA']
        
        top_values = [
            top_25['sleep_hours'].mean() if 'sleep_hours' in top_25.columns else 0,
            top_25['study_hours_per_day'].mean() if 'study_hours_per_day' in top_25.columns else 0,
            top_25['sleep_quality'].mean() if 'sleep_quality' in top_25.columns else 0,
            top_25['cgpa'].mean()
        ]
        
        bottom_values = [
            bottom_25['sleep_hours'].mean() if 'sleep_hours' in bottom_25.columns else 0,
            bottom_25['study_hours_per_day'].mean() if 'study_hours_per_day' in bottom_25.columns else 0,
            bottom_25['sleep_quality'].mean() if 'sleep_quality' in bottom_25.columns else 0,
            bottom_25['cgpa'].mean()
        ]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=top_values,
            theta=categories,
            fill='toself',
            name='Top 25%',
            line_color='#00ff7f'
        ))
        
        fig.add_trace(go.Scatterpolar(
            r=bottom_values,
            theta=categories,
            fill='toself',
            name='Bottom 25%',
            line_color='#ff6b6b'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, max(max(top_values), max(bottom_values)) * 1.2]),
                bgcolor='#1e2130'
            ),
            showlegend=True,
            title="Performance Group Comparison",
            height=600,
            paper_bgcolor='#0e1117',
            font=dict(color='#ffffff')
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Key Insights
        st.markdown("---")
        st.subheader("💡 Key Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### ✅ Success Patterns")
            st.markdown(f"""
            - Top performers sleep **{top_sleep:.1f} hours** on average
            - Sleep quality of **{top_quality:.1f}/10**
            - Average CGPA of **{top_25['cgpa'].mean():.2f}**
            - Study **{top_study:.1f} hours** per day
            """)
        
        with col2:
            st.markdown("### 📈 Improvement Areas")
            if top_sleep > bottom_sleep:
                st.markdown(f"- Increase sleep by **{(top_sleep - bottom_sleep):.1f} hours**")
            if top_quality > bottom_quality:
                st.markdown(f"- Improve sleep quality by **{(top_quality - bottom_quality):.1f} points**")
            st.markdown("- Maintain consistent sleep schedules")
            st.markdown("- Balance study time with adequate rest")