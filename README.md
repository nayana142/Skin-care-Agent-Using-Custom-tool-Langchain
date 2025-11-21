# 🧴 SkinBot – Smart Skincare Assistant

A Streamlit-powered AI skincare consultant built using **LangChain**, **Gemini**, and **custom tools** that fetch **real-time Amazon product data**. This project includes an intelligent agent capable of answering skincare questions, giving product recommendations, and searching live product information.
<img width="815" height="564" alt="Screenshot 2025-11-21 163543" src="https://github.com/user-attachments/assets/5736dfa2-5860-42e9-8145-f923e2ada3ad" />

---

## 🚀 Features

* 🤖 **AI Skincare Agent** built with LangChain + Gemini
* 🔍 **Real-time search** using DuckDuckGo tool
* 🛒 **Custom Amazon Product Search Tool** for live pricing, ratings & product links
* 🧴 Skin-specific responses (routine guidance, product suggestions)
* ⚠️ Auto-redirect when user asks non-skincare questions
* 💬 Clean and modern Streamlit UI

---

## 📂 Project Structure

```
skinbot/
│-- app.py                 # Streamlit UI
│-- amazon_product_search/ # Custom Amazon search tool
│-- requirements.txt
│-- README.md
```

---

## 🛠️ Tech Stack

* **Python 3.10+**
* **Streamlit** for UI
* **LangChain** for agent + tool orchestration
* **Gemini (Google AI)** for LLM
* **Custom LangChain Tool** for Amazon product search
* **DuckDuckGo Search** for general web lookup

---

## ⚙️ Installation

### 1️⃣ Clone the repo

```bash
git clone your-repo-url
cd skinbot
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Add your API key

Create a `.env` file:

```
GOOGLE_API_KEY=your_google_api_key
```

---

## 🧠 LangChain Agent Logic

Your agent uses:

* A **prompt template** (SkinBot personality)
* **Gemini LLM**
* **DuckDuckGo Tool**
* **Custom Amazon Search Tool**
* **ReAct Agent** (reasoning + tools)

### 🔹 Sample Agent Code

```python
agent = create_react_agent(
    tools=[search_tool, amazon_search],
    model=llm
)
```

The agent decides when to call:

* DuckDuckGo → for skincare information
* Amazon Tool → for real-time product recommendations

---

## 🛒 Custom Amazon Product Tool

This tool fetches real-time data:

* Product title
* Price
* Rating
* Image URL
* Product link

### Example usage inside agent

```python
response = agent.invoke({
    "messages": [("user", "Recommend a good vitamin C serum under ₹500")] 
})
```

The LLM will automatically call:

```
amazon_search.run("vitamin c serum under 500")
```

And return fresh product data.

---

## 💡 Running the App

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧴 Screenshots (Optional)

*Add UI screenshots here if available.*

---

## 🤝 Contributing

Pull requests are welcome! If you want to add:

* Flipkart search
* Skincare routine generator
* More memory features
  Just open an issue.

---

## 📧 Contact

For support or collaboration:
**Nayana CK**
