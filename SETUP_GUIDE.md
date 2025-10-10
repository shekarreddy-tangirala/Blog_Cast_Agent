# 🚀 BlogCast Setup Guide (Updated for DeepSeek)

## 🔧 **Issues Found & Fixed**

Your test showed **3/4 components working**, with the **summarizer failing**. Here's what I found and fixed:

### ❌ **Problems Identified:**
1. **Invalid OpenAI API Key** - Your current key is not working
2. **Missing Ollama Model** - Mistral model not installed
3. **Silent Error Handling** - Errors weren't being displayed properly

### ✅ **Solutions Applied:**
1. **Switched to DeepSeek API** - More cost-effective and reliable
2. **Enhanced Error Messages** - Now shows specific error details
3. **Better API Validation** - Checks keys before making requests
4. **Improved Error Handling** - Clear instructions for fixing issues

---

## 🛠️ **Setup Instructions**

### **Step 1: Fix Your API Keys**

Create or update your `.env` file:

```bash
# Get a valid DeepSeek API key from: https://platform.deepseek.com/
DEEPSEEK_API_KEY=your-valid-deepseek-key-here

# Get ElevenLabs API key from: https://elevenlabs.io/app/settings/api-keys
ELEVEN_LABS_API_KEY=your-valid-elevenlabs-key-here
```

### **Step 2: Choose Your LLM Provider**

#### **Option A: Use DeepSeek (Recommended)**
- Get API key from [DeepSeek Platform](https://platform.deepseek.com/)
- Add to `.env` file as `DEEPSEEK_API_KEY`
- Select "DeepSeek" in the app
- **Benefits**: More cost-effective than OpenAI, excellent performance

#### **Option B: Use Ollama (Free, Local)**
1. Install Ollama: https://ollama.ai/download
2. Pull the mistral model:
   ```bash
   ollama pull mistral
   ```
3. Start Ollama service:
   ```bash
   ollama serve
   ```
4. Select "Ollama (Mistral)" in the app

### **Step 3: Test Your Setup**

```bash
# Test all components
python test_components.py

# Test summarizer specifically
python test_summarizer_simple.py
```

### **Step 4: Run the App**

```bash
streamlit run app.py
```

---

## 🎯 **Expected Results**

After fixing the API keys, you should see:
- ✅ Environment Variables: 2/2 (DEEPSEEK_API_KEY + ELEVEN_LABS_API_KEY)
- ✅ Web Scraper: Working
- ✅ Summarizer: Working (with valid DeepSeek API key)
- ✅ Text-to-Speech: Working

**Total: 4/4 components working!**

---

## 🚨 **Common Issues & Solutions**

| Issue | Error Message | Solution |
|-------|---------------|----------|
| Invalid DeepSeek Key | `401 - Incorrect API key` | Get new key from DeepSeek platform |
| Missing Ollama Model | `404 - model not found` | Run `ollama pull mistral` |
| Ollama Not Running | `Connection error` | Run `ollama serve` |
| Missing ElevenLabs Key | `API key is missing` | Add key to `.env` file |

---

## 🎉 **Next Steps**

1. **Get your DeepSeek API key** from https://platform.deepseek.com/
2. **Update your `.env` file** with `DEEPSEEK_API_KEY=your_key_here`
3. **Test the components** with the test scripts
4. **Run the main app** with `streamlit run app.py`
5. **Try with a real blog URL** to generate your first podcast!

The app will now show clear error messages instead of hanging, making it much easier to debug any remaining issues.

## 🎯 **DeepSeek Benefits**
- **Cost-effective**: Much cheaper than OpenAI
- **High quality**: Excellent summarization capabilities
- **Fast**: Quick response times
- **Reliable**: Stable API service
