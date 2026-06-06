import streamlit as st

def apply_custom_theme():
    """Injects professional, modern light styles with high-contrast text and clean UI."""
    st.markdown("""
        <style>
        /* Base page background adjustments to light theme */
        .stApp {
            background-color: #F9FAFB !important;
            color: #111827 !important;
        }
        
        /* Sidebar styles adjustments for light mode */
        section[data-testid="stSidebar"] {
            background-color: #F3F4F6 !important;
            border-right: 1px solid #E5E7EB !important;
        }
        
        /* Main heading branding styles with rich deep blue/teal contrast */
        .appwise-header {
            font-size: 2.3rem;
            font-weight: 800;
            background: linear-gradient(135deg, #1E40AF, #0D9488);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.2rem;
        }
        
        .appwise-subheader {
            font-size: 1.1rem;
            color: #4B5563 !important;
            margin-bottom: 2rem;
        }

        /* Modern dashboard cards styles in Light Mode */
        .app-card {
            background-color: #FFFFFF !important;
            border: 1px solid #E5E7EB !important;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px 0 rgba(0, 0, 0, 0.03);
            transition: transform 0.2s, border-color 0.2s, box-shadow 0.2s;
        }
        .app-card:hover {
            border-color: #2563EB !important;
            transform: translateY(-2px);
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.08), 0 2px 4px -1px rgba(0, 0, 0, 0.04);
        }
        .card-title {
            font-size: 1.4rem;
            font-weight: 700;
            color: #111827 !important;
            margin-bottom: 0.5rem;
        }
        .card-category {
            font-size: 0.85rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #2563EB !important;
            margin-bottom: 0.8rem;
        }
        .card-description {
            color: #374151 !important;
            font-size: 0.95rem;
            line-height: 1.5;
            margin-bottom: 1rem;
        }
        .metric-pill {
            display: inline-block;
            background-color: #F3F4F6 !important;
            color: #1F2937 !important;
            padding: 0.25rem 0.6rem;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
            border: 1px solid #E5E7EB !important;
            margin-right: 0.5rem;
        }
        
        /* UI lists and indicators with dark green/red contrast */
        .pro-bullet { 
            color: #059669 !important; 
            font-weight: bold; 
            margin-right: 4px; 
        }
        .con-bullet { 
            color: #DC2626 !important; 
            font-weight: bold; 
            margin-right: 4px; 
        }
        </style>
    """, unsafe_allow_html=True)