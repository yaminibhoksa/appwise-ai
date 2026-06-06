import os
import sys

# 1. Get the absolute directory of your project root (where app.py lives)
project_root = os.path.dirname(os.path.abspath(__file__))

# 2. Define the path to your 'src' directory
src_dir = os.path.join(project_root, "src")

# 3. Force Python to check both the 'src' folder and the project root first
if os.path.exists(src_dir):
    sys.path.insert(0, src_dir)

if project_root not in sys.path:
    sys.path.insert(0, project_root)

import streamlit as st
from dotenv import load_dotenv, find_dotenv

# Force-load .env at system startup using find_dotenv
load_dotenv(find_dotenv(), override=True)

# Safely check Streamlit secrets for Cloud deployment
try:
    if "GOOGLE_API_KEY" in st.secrets:
        os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]
except Exception:
    pass

import config
from frontend.styles import apply_custom_theme
from frontend.components import (
    render_sidebar, 
    render_app_card, 
    render_comparison_table, 
    render_trend_analysis_chart
)
from backend.agent import AgenticCoordinator
from backend.tools import MarketTools


def get_agent_system():
    """Initializes and returns a fresh copy of the agent."""
    return AgenticCoordinator()


def main():
    apply_custom_theme()
    
    try:
        agent = get_agent_system()
    except Exception as e:
        st.error(f"Failed to load RAG Engine index: {e}")
        return

    # Render Sidebar navigation
    navigation = render_sidebar()

    # Title branding banner
    st.markdown("<h1 class='appwise-header'>AppWise AI</h1>", unsafe_allow_html=True)
    st.markdown("<p class='appwise-subheader'>Decide which enterprise app is best for your workflows using RAG and agent analysis.</p>", unsafe_allow_html=True)

    # Fetch app metadata from database
    all_apps = MarketTools.load_raw_database()

    # 1. Page Route: Discover & Recommend
    if navigation == "Discover & Recommend":
        st.subheader("Semantic App Finder")
        st.write("Describe your team setup, workflow needs, or budget to search our database using RAG.")
        
        search_query = st.text_input("Example: 'I need a fast, offline-first personal note taking tool for markdown'", "")
        
        if search_query:
            with st.spinner("Analyzing context and drafting options..."):
                response = agent.route_and_solve(
                    f"Help the user find the right tool. They said: '{search_query}'. Present the recommendations in a structured markdown overview."
                )
                st.write(response)
                
        st.write("---")
        st.subheader("Explore Available Tools")
        cols = st.columns(2)
        for i, app in enumerate(all_apps):
            with cols[i % 2]:
                render_app_card(app)

    # 2. Page Route: Compare Center
    elif navigation == "Compare Center":
        st.subheader("Dynamic Head-to-Head Comparisons")
        st.write("Select two or more applications from our database to compare their operational parameters side-by-side.")
        
        app_names = MarketTools.get_all_app_names()
        selections = st.multiselect("Select Apps for Analysis:", app_names, default=app_names[:2])
        
        if selections:
            matched_profiles = MarketTools.get_comparison_matrix(selections)
            
            st.markdown("### Specifications Checklist")
            render_comparison_table(matched_profiles)
            
            st.markdown("### Interactive Comparative Insights")
            app_list_str = ", ".join(selections)
            with st.spinner("Synthesizing comparative parameters..."):
                analysis_prompt = (
                    f"Perform a meticulous head-to-head comparison between {app_list_str}. "
                    f"Detail the specific use-cases that favor one over the others, analyze cost-benefit trade-offs, and "
                    f"provide clear alignment recommendations based on organizational sizes."
                )
                comparison_analysis = agent.route_and_solve(analysis_prompt)
                st.write(comparison_analysis)
        else:
            st.warning("Please choose multiple apps to populate the comparison dashboard.")

    # 3. Page Route: Market Trends
    elif navigation == "Market Trends":
        st.subheader("Software Adoption Trends & Trajectories")
        st.write("Visualize relative popularity metrics and track current market positioning scores.")
        
        render_trend_analysis_chart(all_apps)
        
        st.write("---")
        st.markdown("### Growth Insights Summary")
        with st.spinner("Compiling trend vectors..."):
            trend_prompt = (
                "Provide an analysis of modern user adoption trends for collaborative digital tools. "
                "Highlight why local-first systems like Obsidian are rising in popularity relative to cloud workspace hubs, "
                "and explain the challenges legacy messaging tools face from comprehensive business suites based on the provided dataset."
            )
            trend_summary = agent.route_and_solve(trend_prompt)
            st.write(trend_summary)

    # 4. Page Route: AI Chat Assistant
    elif navigation == "AI Chat Assistant":
        st.subheader("AppWise Intelligence Assistant")
        st.write("Interact with our grounding agent to discuss app structures, performance logs, or price structures.")

        if "messages" not in st.session_state:
            st.session_state.messages = []

        if st.button("Clear Thread"):
            st.session_state.messages = []
            st.rerun()

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if user_msg := st.chat_input("Ask a question (e.g., 'What are the main drawbacks of Notion's offline mode?')"):
            with st.chat_message("user"):
                st.markdown(user_msg)
            
            st.session_state.messages.append({"role": "user", "content": user_msg})
            
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                with st.spinner("Querying vector stores and analyzing text..."):
                    output = agent.route_and_solve(user_msg, conversation_history=st.session_state.messages)
                    message_placeholder.markdown(output)
            
            st.session_state.messages.append({"role": "assistant", "content": output})


if __name__ == "__main__":
    main()