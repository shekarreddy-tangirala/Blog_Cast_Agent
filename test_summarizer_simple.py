#!/usr/bin/env python3
"""
Simple test for summarizer without Streamlit dependencies
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_summarizer_direct():
    """Test summarizer directly without Streamlit"""
    print("🔍 Testing Summarizer Directly...")
    
    # Test DeepSeek
    print("  Testing DeepSeek...")
    deepseek_key = os.getenv("DEEPSEEK_API_KEY")
    if not deepseek_key:
        print("❌ No DeepSeek API key found")
        return False
        
    try:
        from openai import OpenAI as DeepSeekClient
        client = DeepSeekClient(
            api_key=deepseek_key,
            base_url="https://api.deepseek.com"
        )
        
        test_text = "This is a test blog post about artificial intelligence and machine learning."
        prompt_text = f"""
        Summarize the following blog content in a clear, conversational style.
        Keep it under 2000 characters:

        {test_text}
        """
        
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": prompt_text}]
        )
        
        result = response.choices[0].message.content.strip()
        if result:
            print(f"✅ DeepSeek Summarizer works! Result: {result[:100]}...")
            return True
        else:
            print("❌ DeepSeek returned empty result")
            return False
            
    except Exception as e:
        print(f"❌ DeepSeek test failed: {e}")
        return False

def test_ollama_direct():
    """Test Ollama directly"""
    print("  Testing Ollama...")
    try:
        from langchain_community.chat_models import ChatOllama
        from langchain_core.prompts import ChatPromptTemplate
        
        test_text = "This is a test blog post about artificial intelligence and machine learning."
        prompt_text = f"""
        Summarize the following blog content in a clear, conversational style.
        Keep it under 2000 characters:

        {test_text}
        """
        
        llm = ChatOllama(model="mistral")
        prompt = ChatPromptTemplate.from_template("{blog_text}")
        chain = prompt | llm
        result = chain.invoke({"blog_text": prompt_text})
        
        if result and result.content:
            print(f"✅ Ollama Summarizer works! Result: {result.content[:100]}...")
            return True
        else:
            print("❌ Ollama returned empty result")
            return False
            
    except Exception as e:
        print(f"❌ Ollama test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Direct Summarizer Test")
    print("=" * 30)
    
    deepseek_works = test_summarizer_direct()
    ollama_works = test_ollama_direct()
    
    print("\n" + "=" * 30)
    if deepseek_works or ollama_works:
        print("🎉 At least one summarizer works!")
        if deepseek_works:
            print("✅ Use DeepSeek provider in the app")
        if ollama_works:
            print("✅ Use Ollama provider in the app")
    else:
        print("❌ Both summarizers failed")
        print("💡 Check your API keys and internet connection")
