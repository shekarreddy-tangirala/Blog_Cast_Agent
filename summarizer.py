import os
import streamlit as st
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from openai import OpenAI as DeepSeekClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def summarize_text(text: str, provider: str = "Ollama (Mistral)") -> str:
    """Summarize text using the selected LLM provider."""
    prompt_text = f"""
    Summarize the following blog content in a clear, conversational style.
    Keep it under 2000 characters:

    {text}
    """

    try:
        if provider == "Ollama (Mistral)":
            try:
                llm = ChatOllama(model="mistral")
                prompt = ChatPromptTemplate.from_template("{blog_text}")
                chain = prompt | llm
                result = chain.invoke({"blog_text": prompt_text})
                return result.content
            except Exception as ollama_error:
                error_msg = str(ollama_error)
                if "404" in error_msg or "model is not found" in error_msg:
                    st.error("❌ Mistral model not found. Please run: `ollama pull mistral` in your terminal")
                elif "connection" in error_msg.lower():
                    st.error("❌ Cannot connect to Ollama. Please ensure Ollama is running: `ollama serve`")
                else:
                    st.error(f"❌ Ollama error: {error_msg}")
                return None

        elif provider == "DeepSeek":
            deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
            if not deepseek_api_key:
                st.error("❌ DEEPSEEK_API_KEY not found in environment. Please set it in your .env file.")
                return None
            try:
                client = DeepSeekClient(
                    api_key=deepseek_api_key,
                    base_url="https://api.deepseek.com"
                )
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[{"role": "user", "content": prompt_text}]
                )
                return response.choices[0].message.content.strip()
            except Exception as deepseek_error:
                if "401" in str(deepseek_error) or "invalid_api_key" in str(deepseek_error):
                    st.error("❌ Invalid DeepSeek API key. Please check your .env file and get a valid key from https://platform.deepseek.com/")
                else:
                    st.error(f"❌ DeepSeek API error: {str(deepseek_error)}")
                return None
        else:
            st.error(f"❌ Unknown provider: {provider}")
            return None

    except Exception as e:
        st.error(f"❌ Summarization failed: {str(e)}")
        return None
