import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langgraph.prebuilt import create_react_agent
from langchain_community.tools import DuckDuckGoSearchRun
from amazon_product_search import amazon_search  # import your amazon tool

# 🔹 Step 1: SkinBot Prompt
prompt = ChatPromptTemplate.from_template(
    """
You are SkinBot, a friendly skincare consultant.
Answer all skincare and beauty-related queries clearly and concisely step by step.
If the question is not about skin or beauty, politely redirect the user.

User: {user_input}
SkinBot:
"""
)

# 🔹 Step 2: Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="AIzaSyAce8OSwax-nFqsL_6lM3u0baXYXIGFrf0",
    temperature=0.7
)

# 🔹 Step 3: Tools
search_tool = DuckDuckGoSearchRun()
tools = [search_tool, amazon_search]

agent = create_react_agent(
    tools=tools,
    model=llm
)

# --------------------------
# 🔹 Streamlit UI
# --------------------------
st.set_page_config(page_title="SkinBot", page_icon="🧴")
# st.title("✨ Your GlowMate 🧴")

st.markdown(
    """
    <h1 style='text-align: center;'>
        ✨ Your GlowMate 🧴
    </h1>
    """,
    unsafe_allow_html=True
)

st.write("Ask me anything related to skincare, beauty routines, or cosmetic products!")

# Chat input
user_input = st.text_input(label="",placeholder="Your question:")

# Button row
col_empty1,col_empty2,col1,col2 = st.columns([1,1,1,1])

with col1:
    ask_btn = st.button("Let’s Glow")

with col2:
    clear_btn = st.button("Clear", use_container_width=True)

# Clear logic
if clear_btn:
    st.session_state.pop("last_answer", None)
    st.experimental_rerun()


# When user clicks Ask SkinBot
if ask_btn:
    with st.spinner("SkinBot is thinking..."):
        response = agent.invoke({"messages": [("user", user_input)]})

    content = response["messages"][-1].content

    # Clean output
    if isinstance(content, list):  #Checking if the model output is a list
        answer = "\n".join(
            [part["text"] for part in content if part.get("type") == "text"]  #Extract only the text parts
        )
    else:
        answer = str(content)

    st.session_state["last_answer"] = answer  # store answer

# Show last answer
if "last_answer" in st.session_state:
    st.success("SkinBot says:")
    st.markdown(st.session_state["last_answer"])
