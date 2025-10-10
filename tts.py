import requests
import streamlit as st

def generate_speech(text: str, api_key: str, voice_id: str) -> bytes:
    """Generate speech audio using ElevenLabs."""
    try:
        if not api_key:
            st.error("❌ ElevenLabs API key is missing!")
            return None
            
        if not text or len(text.strip()) < 10:
            st.error("❌ Text is too short for speech generation!")
            return None
            
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        headers = {
            "xi-api-key": api_key,
            "Content-Type": "application/json"
        }
        payload = {
            "model_id": "eleven_multilingual_v2",
            "text": text,
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75
            }
        }
        
        st.info(f"🎙️ Generating speech for {len(text)} characters...")
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code != 200:
            error_msg = f"ElevenLabs API error (Status {response.status_code}): {response.text}"
            st.error(f"❌ {error_msg}")
            return None
            
        return response.content
        
    except requests.exceptions.Timeout:
        st.error("❌ ElevenLabs API request timed out. Please try again.")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"❌ Network error: {str(e)}")
        return None
    except Exception as e:
        st.error(f"❌ Speech generation failed: {str(e)}")
        return None
