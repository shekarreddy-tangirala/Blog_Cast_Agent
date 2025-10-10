import requests
from bs4 import BeautifulSoup
import streamlit as st

def scrape_blog(url: str) -> str:
    """Fetch and extract text from a webpage."""
    try:
        if not url or not url.strip():
            st.error("❌ Please provide a valid URL")
            return None
            
        st.info(f"🔍 Scraping content from: {url}")
        response = requests.get(url, timeout=15, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        # Try multiple selectors for better content extraction
        paragraphs = soup.find_all("p")
        if not paragraphs:
            # Fallback to div content
            paragraphs = soup.find_all("div", class_=lambda x: x and any(
                keyword in x.lower() for keyword in ['content', 'post', 'article', 'text']
            ))
        
        if not paragraphs:
            # Last resort: get all text
            text = soup.get_text()
        else:
            text = "\n".join(p.get_text().strip() for p in paragraphs if p.get_text().strip())
        
        # Clean up the text
        text = "\n".join(line.strip() for line in text.split("\n") if line.strip())
        
        if len(text) < 50:
            st.error("❌ Could not extract enough content from this URL. Please try a different blog.")
            return None
            
        st.success(f"✅ Extracted {len(text)} characters of content")
        return text.strip()
        
    except requests.exceptions.Timeout:
        st.error("❌ Request timed out. Please check the URL and try again.")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"❌ Failed to fetch URL: {str(e)}")
        return None
    except Exception as e:
        st.error(f"❌ Scraping failed: {str(e)}")
        return None
