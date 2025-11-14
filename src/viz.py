import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def normalize_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df

def create_sleep_cgpa_analysis(df):
    """Main analysis: Sleep vs Academic Performance"""
    if all(col in df.columns for col in ["sleep_hours", "cgpa"]):
        st.subheader("💤 Sleep Duration vs Academic Performance")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Scatter plot with trendline
            fig = px.scatter(
                df, 
                x="sleep_hours", 
                y="cgpa",
                color="sleep_quality" if "sleep_quality" in df.columns else None,
                size="study_hours_per_day" if "study_hours_per_day" in df.columns else None,
                trendline="ols",
                labels={
                    "sleep_hours": "Sleep Duration (hours)", 
                    "cgpa": "CGPA",
                    "sleep_quality": "Sleep Quality",
                    "study_hours_per_day": "Study Hours"
                },
                title="Relationship between Sleep and Academic Performance",
                color_continuous_scale="Viridis",
                height=500
            )
            fig.update_layout(
                xaxis=dict(gridcolor='#2d3142', color='#ffffff'),
                yaxis=dict(gridcolor='#2d3142', color='#ffffff'),
                plot_bgcolor='#1e2130',
                paper_bgcolor='#0e1117',
                font=dict(color='#ffffff'),
                title_font=dict(color='#ffffff')
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Calculate correlation
            corr = df["sleep_hours"].corr(df["cgpa"])
            
            st.markdown("### 📈 Key Insight")
            st.metric("Correlation", f"{corr:.3f}")
            
            if corr > 0.5:
                st.success("**Strong positive relationship:** More sleep is associated with higher CGPA")
            elif corr > 0.3:
                st.info("**Moderate positive relationship:** Sleep shows some association with better grades")
            elif corr < -0.3:
                st.warning("**Negative relationship:** Unusual pattern detected")
            else:
                st.info("**Weak relationship:** Sleep hours alone may not predict academic performance")
            
            # Additional stats
            optimal_sleep = df[df['cgpa'] >= df['cgpa'].quantile(0.75)]['sleep_hours'].mean()
            st.markdown(f"**Top performers sleep:** {optimal_sleep:.1f} hours on average")

def create_sleep_quality_distribution(df):
    """Sleep quality analysis"""
    if "sleep_quality" in df.columns:
        st.subheader("🌙 Sleep Quality Distribution")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Histogram with KDE
            fig = go.Figure()
            fig.add_trace(go.Histogram(
                x=df["sleep_quality"],
                nbinsx=20,
                name='Count',
                marker_color='rgb(55, 83, 109)',
                opacity=0.7
            ))
            fig.update_layout(
                title="Sleep Quality Ratings (0-10 scale)",
                xaxis_title="Sleep Quality Score",
                yaxis_title="Number of Students",
                showlegend=False,
                height=400,
                plot_bgcolor='#1e2130',
                paper_bgcolor='#0e1117',
                font=dict(color='#ffffff'),
                xaxis=dict(gridcolor='#2d3142', color='#ffffff'),
                yaxis=dict(gridcolor='#2d3142', color='#ffffff')
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Box plot by CGPA categories
            if 'cgpa' in df.columns:
                df_temp = df.copy()
                df_temp['performance'] = pd.cut(
                    df_temp['cgpa'], 
                    bins=[0, 7, 8, 10], 
                    labels=['Below 7', '7-8', 'Above 8']
                )
                
                fig = px.box(
                    df_temp, 
                    x='performance', 
                    y='sleep_quality',
                    color='performance',
                    labels={'performance': 'CGPA Category', 'sleep_quality': 'Sleep Quality'},
                    title="Sleep Quality by Academic Performance",
                    color_discrete_sequence=['#FF6B6B', '#FFA500', '#4ECDC4']
                )
                fig.update_layout(showlegend=False, height=400, 
                                plot_bgcolor='#1e2130',
                                paper_bgcolor='#0e1117',
                                font=dict(color='#ffffff'),
                                xaxis=dict(color='#ffffff'),
                                yaxis=dict(color='#ffffff'))
                st.plotly_chart(fig, use_container_width=True)

def create_study_lifestyle_analysis(df):
    """Study hours vs lifestyle factors"""
    st.subheader("📚 Study Patterns & Lifestyle Balance")
    
    # Create subplot with multiple relationships
    if all(col in df.columns for col in ["study_hours_per_day", "sleep_hours"]):
        col1, col2 = st.columns(2)
        
        with col1:
            # Study vs Sleep
            fig = px.scatter(
                df, 
                x="study_hours_per_day", 
                y="sleep_hours",
                color="cgpa" if "cgpa" in df.columns else None,
                trendline="lowess",
                labels={
                    "study_hours_per_day": "Daily Study Hours", 
                    "sleep_hours": "Sleep Duration (hours)",
                    "cgpa": "CGPA"
                },
                title="Study Hours vs Sleep Duration",
                color_continuous_scale="RdYlGn",
                height=400
            )
            fig.update_layout(plot_bgcolor='#1e2130',
                            paper_bgcolor='#0e1117',
                            font=dict(color='#ffffff'),
                            xaxis=dict(gridcolor='#2d3142', color='#ffffff'),
                            yaxis=dict(gridcolor='#2d3142', color='#ffffff'))
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Study efficiency (CGPA per study hour)
            if "cgpa" in df.columns:
                df_temp = df.copy()
                df_temp['efficiency'] = df_temp['cgpa'] / df_temp['study_hours_per_day']
                df_temp = df_temp[df_temp['efficiency'] < df_temp['efficiency'].quantile(0.95)]  # Remove outliers
                
                fig = px.histogram(
                    df_temp,
                    x='efficiency',
                    nbins=25,
                    labels={'efficiency': 'Study Efficiency (CGPA per Hour)'},
                    title="Study Efficiency Distribution",
                    color_discrete_sequence=['#9B59B6']
                )
                fig.update_layout(height=400, 
                                plot_bgcolor='#1e2130',
                                paper_bgcolor='#0e1117',
                                font=dict(color='#ffffff'),
                                xaxis=dict(gridcolor='#2d3142', color='#ffffff'),
                                yaxis=dict(gridcolor='#2d3142', color='#ffffff'))
                st.plotly_chart(fig, use_container_width=True)

def create_lifestyle_factors_heatmap(df):
    """Correlation heatmap of key factors"""
    st.subheader("🔗 Interconnected Lifestyle Factors")
    
    key_cols = ['sleep_hours', 'sleep_quality', 'study_hours_per_day', 'cgpa']
    if 'screen_time' in df.columns:
        key_cols.append('screen_time')
    if 'caffeine_intake_cups_per_day' in df.columns:
        key_cols.append('caffeine_intake_cups_per_day')
    if 'physical_activity_hours_per_week' in df.columns:
        key_cols.append('physical_activity_hours_per_week')
    
    available_cols = [col for col in key_cols if col in df.columns]
    
    if len(available_cols) >= 3:
        corr = df[available_cols].corr()
        
        # Create custom labels
        label_map = {
            'sleep_hours': 'Sleep Duration',
            'sleep_quality': 'Sleep Quality',
            'study_hours_per_day': 'Study Hours',
            'cgpa': 'CGPA',
            'screen_time': 'Screen Time',
            'caffeine_intake_cups_per_day': 'Caffeine Intake',
            'physical_activity_hours_per_week': 'Physical Activity'
        }
        
        labels = [label_map.get(col, col) for col in corr.columns]
        
        fig = go.Figure(data=go.Heatmap(
            z=corr.values,
            x=labels,
            y=labels,
            colorscale='RdBu',
            zmid=0,
            text=corr.values,
            texttemplate='%{text:.2f}',
            textfont={"size": 10},
            colorbar=dict(title="Correlation"),
            hovertemplate='%{y} & %{x}<br>Correlation: %{z:.3f}<extra></extra>'
        ))
        
        fig.update_layout(
            title="Correlation Matrix: Key Factors",
            width=800,
            height=600,
            xaxis=dict(side='bottom', tickangle=-45, color='#ffffff'),
            yaxis=dict(autorange='reversed', color='#ffffff'),
            plot_bgcolor='#1e2130',
            paper_bgcolor='#0e1117',
            font=dict(color='#ffffff')
        )
        
        st.plotly_chart(fig, use_container_width=True)

def create_multifactor_comparison(df):
    """Compare multiple factors across student groups"""
    st.subheader("📊 Multi-Factor Comparison")
    
    if 'cgpa' in df.columns:
        df_temp = df.copy()
        df_temp['performance_group'] = pd.cut(
            df_temp['cgpa'], 
            bins=[0, 7, 8, 10], 
            labels=['Low (< 7)', 'Medium (7-8)', 'High (> 8)']
        )
        
        # Select factors to compare
        factors = []
        factor_labels = []
        if 'sleep_hours' in df.columns:
            factors.append('sleep_hours')
            factor_labels.append('Sleep Hours')
        if 'sleep_quality' in df.columns:
            factors.append('sleep_quality')
            factor_labels.append('Sleep Quality')
        if 'study_hours_per_day' in df.columns:
            factors.append('study_hours_per_day')
            factor_labels.append('Study Hours')
        if 'screen_time' in df.columns:
            factors.append('screen_time')
            factor_labels.append('Screen Time')
        
        if len(factors) >= 2:
            # Calculate means by group
            grouped = df_temp.groupby('performance_group')[factors].mean()
            
            fig = go.Figure()
            
            for i, group in enumerate(grouped.index):
                fig.add_trace(go.Scatterpolar(
                    r=grouped.loc[group].values,
                    theta=factor_labels,
                    fill='toself',
                    name=group
                ))
            
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, grouped.values.max() * 1.1]),
                    bgcolor='#1e2130'
                ),
                title="Lifestyle Profile by Academic Performance",
                height=500,
                showlegend=True,
                paper_bgcolor='#0e1117',
                font=dict(color='#ffffff')
            )
            
            st.plotly_chart(fig, use_container_width=True)

def create_actionable_insights(df):
    """Display key insights and recommendations"""
    st.subheader("💡 Key Insights & Recommendations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Findings")
        
        # Calculate key metrics
        if all(col in df.columns for col in ["sleep_hours", "cgpa"]):
            top_performers = df[df['cgpa'] >= df['cgpa'].quantile(0.75)]
            avg_sleep_top = top_performers['sleep_hours'].mean()
            avg_sleep_all = df['sleep_hours'].mean()
            
            st.markdown(f"""
            - **Top 25% students** sleep an average of **{avg_sleep_top:.1f} hours**
            - Overall average sleep is **{avg_sleep_all:.1f} hours**
            - Difference: **{abs(avg_sleep_top - avg_sleep_all):.1f} hours**
            """)
        
        if 'sleep_quality' in df.columns:
            avg_quality = df['sleep_quality'].mean()
            st.markdown(f"- Average sleep quality rating: **{avg_quality:.1f}/10**")
        
        if all(col in df.columns for col in ["sleep_hours", "cgpa"]):
            corr = df["sleep_hours"].corr(df["cgpa"])
            st.markdown(f"- Sleep-CGPA correlation: **{corr:.3f}**")
    
    with col2:
        st.markdown("### ✅ Recommendations")
        st.markdown("""
        1. **Aim for 7-8 hours** of sleep per night
        2. **Maintain consistent** sleep schedules
        3. **Balance study time** with adequate rest
        4. **Limit screen time** before bedtime
        5. **Monitor sleep quality**, not just duration
        6. **Consider individual needs** - one size doesn't fit all
        """)

def create_sankey_diagram(df):
    """Create Sankey diagram showing flow from sleep to performance"""
    st.subheader("🌊 Student Journey Flow: Sleep → Study → Performance")
    
    if all(col in df.columns for col in ['sleep_hours', 'study_hours_per_day', 'cgpa']):
        # Categorize data
        df_temp = df.copy()
        df_temp['sleep_cat'] = pd.cut(df_temp['sleep_hours'], bins=[0, 6, 8, 12], labels=['Low Sleep', 'Optimal Sleep', 'High Sleep'])
        df_temp['study_cat'] = pd.cut(df_temp['study_hours_per_day'], bins=[0, 4, 7, 15], labels=['Low Study', 'Moderate Study', 'High Study'])
        df_temp['cgpa_cat'] = pd.cut(df_temp['cgpa'], bins=[0, 7, 8.5, 10], labels=['Below 7', '7-8.5', 'Above 8.5'])
        
        # Count flows
        flow_sleep_study = df_temp.groupby(['sleep_cat', 'study_cat']).size().reset_index(name='count')
        flow_study_cgpa = df_temp.groupby(['study_cat', 'cgpa_cat']).size().reset_index(name='count')
        
        # Create node labels
        sleep_nodes = ['Low Sleep', 'Optimal Sleep', 'High Sleep']
        study_nodes = ['Low Study', 'Moderate Study', 'High Study']
        cgpa_nodes = ['Below 7', '7-8.5', 'Above 8.5']
        
        all_nodes = sleep_nodes + study_nodes + cgpa_nodes
        
        # Create links
        source = []
        target = []
        value = []
        
        for _, row in flow_sleep_study.iterrows():
            source.append(all_nodes.index(row['sleep_cat']))
            target.append(all_nodes.index(row['study_cat']))
            value.append(row['count'])
        
        for _, row in flow_study_cgpa.iterrows():
            source.append(all_nodes.index(row['study_cat']))
            target.append(all_nodes.index(row['cgpa_cat']))
            value.append(row['count'])
        
        # Create Sankey
        fig = go.Figure(data=[go.Sankey(
            node=dict(
                pad=15,
                thickness=20,
                line=dict(color="white", width=0.5),
                label=all_nodes,
                color=['#667eea', '#667eea', '#667eea', '#764ba2', '#764ba2', '#764ba2', '#f093fb', '#f093fb', '#f093fb']
            ),
            link=dict(
                source=source,
                target=target,
                value=value,
                color='rgba(102, 126, 234, 0.3)'
            )
        )])
        
        fig.update_layout(
            title="Flow from Sleep Patterns to Academic Performance",
            font=dict(size=12, color='#ffffff'),
            plot_bgcolor='#1e2130',
            paper_bgcolor='#0e1117',
            height=600
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.info("💡 **Insight:** Follow the flow to see how sleep patterns influence study habits and ultimately affect academic performance. Thicker flows indicate more students following that path.")

def create_3d_scatter(df):
    """Create 3D scatter plot"""
    st.subheader("🎯 3D Analysis: Sleep, Study, and Performance")
    
    if all(col in df.columns for col in ['sleep_hours', 'study_hours_per_day', 'cgpa']):
        fig = go.Figure(data=[go.Scatter3d(
            x=df['sleep_hours'],
            y=df['study_hours_per_day'],
            z=df['cgpa'],
            mode='markers',
            marker=dict(
                size=5,
                color=df['sleep_quality'] if 'sleep_quality' in df.columns else df['cgpa'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Sleep Quality" if 'sleep_quality' in df.columns else "CGPA"),
                line=dict(color='rgba(255, 255, 255, 0.3)', width=0.5)
            ),
            text=[f"Sleep: {s:.1f}h<br>Study: {st:.1f}h<br>CGPA: {c:.2f}" 
                  for s, st, c in zip(df['sleep_hours'], df['study_hours_per_day'], df['cgpa'])],
            hovertemplate='%{text}<extra></extra>'
        )])
        
        fig.update_layout(
            scene=dict(
                xaxis=dict(title='Sleep Hours', backgroundcolor='#1e2130', gridcolor='#2d3142', color='#ffffff'),
                yaxis=dict(title='Study Hours', backgroundcolor='#1e2130', gridcolor='#2d3142', color='#ffffff'),
                zaxis=dict(title='CGPA', backgroundcolor='#1e2130', gridcolor='#2d3142', color='#ffffff'),
                bgcolor='#1e2130'
            ),
            title="3D Relationship Between Key Factors",
            height=700,
            paper_bgcolor='#0e1117',
            font=dict(color='#ffffff')
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.info("💡 **Tip:** Rotate the 3D plot by clicking and dragging. Use scroll to zoom in/out.")

def create_visualizations(df):
    """Main function to create all visualizations"""
    df = normalize_column_names(df)
    
    # Primary analysis
    create_sleep_cgpa_analysis(df)
    st.markdown("---")
    
    # 3D Visualization
    create_3d_scatter(df)
    st.markdown("---")
    
    # Sankey Diagram
    create_sankey_diagram(df)
    st.markdown("---")
    
    # Sleep quality
    create_sleep_quality_distribution(df)
    st.markdown("---")
    
    # Study patterns
    create_study_lifestyle_analysis(df)
    st.markdown("---")
    
    # Correlation heatmap
    create_lifestyle_factors_heatmap(df)
    st.markdown("---")
    
    # Multi-factor comparison
    create_multifactor_comparison(df)
    st.markdown("---")
    
    # Insights
    create_actionable_insights(df)
    
    st.markdown("---")
    st.success("✅ Analysis Complete")