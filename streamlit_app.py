#!/usr/bin/env python3
"""
Streamlit UI for BDD Test Generator
Provides a user-friendly interface for generating BDD tests
"""

import streamlit as st
import asyncio
from main import BDDTestGenerator
from urllib.parse import urlparse
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="Dynamic BDD Test Generator",
    page_icon="T",
    layout="wide"
)

def main():
    st.title("Dynamic BDD Test Generator")
    st.markdown("Generate Gherkin BDD scenarios for websites with hover interactions and popups")
    
    # Sidebar with information
    with st.sidebar:
        st.header("About")
        st.markdown("""
        This tool automatically:
        - Detects hoverable elements
        - Identifies popup behaviors
        - Generates Gherkin scenarios
        - Works with any modern website
        """)
        
        st.header("Example URLs")
        example_urls = [
            "https://example.com",
            "https://httpbin.org",
            "https://jsonplaceholder.typicode.com"
        ]
        
        for url in example_urls:
            if st.button(f"Use {urlparse(url).netloc}", key=url):
                st.session_state.url_input = url
    
    # Main interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        url_input = st.text_input(
            "Enter Website URL:",
            value=st.session_state.get('url_input', ''),
            placeholder="https://example.com",
            help="Enter the URL of the website you want to analyze"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Add spacing
        generate_button = st.button("Generate BDD Tests", type="primary")
    
    if generate_button and url_input:
        if not url_input.startswith(('http://', 'https://')):
            st.error("Please enter a valid URL starting with http:// or https://")
            return
            
        with st.spinner(f"Analyzing {url_input} and generating BDD tests..."):
            try:
                # Run the async function
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                
                generator = BDDTestGenerator()
                gherkin_content = loop.run_until_complete(generator.generate_tests(url_input))
                
                # Display results
                st.success("BDD tests generated successfully!")
                
                # Create tabs for different views
                tab1, tab2, tab3 = st.tabs(["Generated Gherkin", "Download", "Analysis Summary"])
                
                with tab1:
                    st.subheader("Generated Gherkin Scenarios")
                    st.code(gherkin_content, language="gherkin")
                
                with tab2:
                    domain = urlparse(url_input).netloc.replace('.', '_')
                    filename = f"hover_tests_{domain}.feature"
                    
                    st.download_button(
                        label="Download .feature file",
                        data=gherkin_content,
                        file_name=filename,
                        mime="text/plain"
                    )
                    
                    st.info(f"File will be saved as: `{filename}`")
                
                with tab3:
                    st.subheader("Analysis Summary")
                    
                    # Count scenarios
                    scenario_count = gherkin_content.count("Scenario:")
                    popup_scenarios = gherkin_content.count("popup")
                    hover_scenarios = gherkin_content.count("hover")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Total Scenarios", scenario_count)
                    
                    with col2:
                        st.metric("Popup Tests", popup_scenarios)
                    
                    with col3:
                        st.metric("Hover Tests", hover_scenarios)
                    
                    st.markdown("### Test Coverage")
                    if scenario_count > 0:
                        st.success(f"Generated {scenario_count} test scenarios covering interactive elements")
                    else:
                        st.warning("No interactive elements detected. The page might be static or use different interaction patterns.")
                
            except Exception as e:
                st.error(f"Error generating BDD tests: {str(e)}")
                logger.error(f"Streamlit error: {e}")
                
            finally:
                loop.close()
    
    elif generate_button and not url_input:
        st.warning("Please enter a URL to analyze")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "Built with love using Streamlit, Playwright, and BeautifulSoup | "
        "Supports dynamic websites with hover interactions and popups"
    )

if __name__ == "__main__":
    main()