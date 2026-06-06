import streamlit as st
import pandas as pd
import plotly.express as px

def render_sidebar():
    """Generates structural navigation and key project status information inside the sidebar."""
    with st.sidebar:
        # Dark high-contrast title for sidebar
        st.markdown("<div style='text-align: center;'><h2 style='color:#111827;'>⚡ AppWise AI</h2></div>", unsafe_allow_html=True)
        st.write("---")
        
        # Navigation controller
        nav_choice = st.radio(
            "Navigate Platform Tools",
            ["Discover & Recommend", "Compare Center", "Market Trends", "AI Chat Assistant"],
            index=0
        )
        
        st.write("---")
        # System health indicators
        st.subheader("System Status")
        st.success("FAISS Engine: Active")
        st.success("API Integration: Active")
        st.info("Embedding: Sentence-Transformers")
        
        st.write("---")
        st.caption("AppWise AI © 2026. Made using Gemini 2.5 Flash and LangChain-FAISS stack.")
        
    return nav_choice

def render_app_card(app: dict):
    """Renders high-contrast details cards representing a single application product profile."""
    st.markdown(f"""
        <div class="app-card">
            <div class="card-title">{app['name']}</div>
            <div class="card-category">{app['category']}</div>
            <p class="card-description">{app['description']}</p>
            <div style='margin-bottom: 1rem;'>
                <span class="metric-pill">Overall Score: {app['overall_score']}/100</span>
                <span class="metric-pill">Pricing: {app['pricing_tier']}</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Pros:**")
        for pro in app['pros']:
            st.markdown(f"<span class='pro-bullet'>✓</span> {pro}", unsafe_allow_html=True)
    with col2:
        st.markdown("**Cons:**")
        for con in app['cons']:
            st.markdown(f"<span class='con-bullet'>✗</span> {con}", unsafe_allow_html=True)
    st.write("---")

def render_comparison_table(apps: list):
    """Generates clean side-by-side structures using native components and tables."""
    if not apps:
        st.warning("No applications selected for active comparison.")
        return
        
    data = {
        "Attribute": ["Category", "Pricing Tier", "Starting Cost", "Score / 100", "Top Features"],
    }
    
    for app in apps:
        data[app["name"]] = [
            app["category"],
            app["pricing_tier"],
            app["starting_price"],
            f"{app['overall_score']}",
            ", ".join(app["features"][:3]) + "..."
        ]
        
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True, hide_index=True)

def render_trend_analysis_chart(apps: list):
    """Draws Plotly visualizations capturing trend evolution matrices in light mode."""
    if not apps:
        return
        
    time_periods = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    chart_data = []
    
    for app in apps:
        for index, period in enumerate(time_periods):
            chart_data.append({
                "Month": period,
                "Relative Activity Score": app["monthly_active_users_trend"][index],
                "Application": app["name"]
            })
            
    df = pd.DataFrame(chart_data)
    
    # Render with the bright, high-contrast white template
    fig = px.line(
        df, 
        x="Month", 
        y="Relative Activity Score", 
        color="Application",
        title="Software Popularity & Growth Run-Rates",
        markers=True,
        template="plotly_white"
    )
    
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=40, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)