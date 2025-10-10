#!/usr/bin/env python3
"""
Test script to verify all components work individually
Run this before using the main app to identify issues
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_environment():
    """Test if all required environment variables are set"""
    print("🔍 Testing Environment Variables...")
    
    deepseek_key = os.getenv("DEEPSEEK_API_KEY")
    elevenlabs_key = os.getenv("ELEVEN_LABS_API_KEY")
    
    if deepseek_key:
        print("✅ DEEPSEEK_API_KEY is set")
    else:
        print("❌ DEEPSEEK_API_KEY is missing")
        
    if elevenlabs_key:
        print("✅ ELEVEN_LABS_API_KEY is set")
    else:
        print("❌ ELEVEN_LABS_API_KEY is missing")
        
    return bool(deepseek_key and elevenlabs_key)

def test_scraper():
    """Test web scraping functionality"""
    print("\n🔍 Testing Web Scraper...")
    try:
        from scraper import scrape_blog
        # Test with a simple blog
        test_url = "https://example.com"
        result = scrape_blog(test_url)
        if result:
            print("✅ Scraper works")
            return True
        else:
            print("❌ Scraper returned None")
            return False
    except Exception as e:
        print(f"❌ Scraper test failed: {e}")
        return False

def test_summarizer():
    """Test summarization functionality"""
    print("\n🔍 Testing Summarizer...")
    try:
        from summarizer import summarize_text
        test_text = "This is a test blog post about artificial intelligence and machine learning."
        
        # Test with DeepSeek first
        print("  Testing DeepSeek provider...")
        result = summarize_text(test_text, provider="DeepSeek")
        if result:
            print("✅ DeepSeek Summarizer works")
            return True
        else:
            print("❌ DeepSeek Summarizer returned None")
            
        # Test with Ollama as fallback
        print("  Testing Ollama provider...")
        result = summarize_text(test_text, provider="Ollama (Mistral)")
        if result:
            print("✅ Ollama Summarizer works")
            return True
        else:
            print("❌ Ollama Summarizer returned None")
            
        print("❌ Both summarizers failed")
        return False
        
    except Exception as e:
        print(f"❌ Summarizer test failed: {e}")
        return False

def test_tts():
    """Test text-to-speech functionality"""
    print("\n🔍 Testing Text-to-Speech...")
    try:
        from tts import generate_speech
        elevenlabs_key = os.getenv("ELEVEN_LABS_API_KEY")
        if not elevenlabs_key:
            print("❌ Cannot test TTS - no API key")
            return False
            
        test_text = "Hello, this is a test of the text to speech functionality."
        voice_id = "pNInz6obpgDQGcFmaJgB"  # Default voice
        result = generate_speech(test_text, elevenlabs_key, voice_id)
        if result:
            print("✅ TTS works")
            return True
        else:
            print("❌ TTS returned None")
            return False
    except Exception as e:
        print(f"❌ TTS test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 BlogCast Component Test Suite")
    print("=" * 40)
    
    tests = [
        test_environment,
        test_scraper,
        test_summarizer,
        test_tts
    ]
    
    results = []
    for test in tests:
        results.append(test())
    
    print("\n" + "=" * 40)
    print("📊 Test Results:")
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! Your BlogCast should work properly.")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        print("\n💡 Common fixes:")
        print("1. Set up your .env file with API keys")
        print("2. Install missing dependencies: pip install -r requirements.txt")
        print("3. Check your internet connection")
        print("4. Verify API keys are valid")

if __name__ == "__main__":
    main()
