import streamlit as st
import os
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from agent import get_agent


load_dotenv()

st.set_page_config(page_title="Agentic Data Analyst", layout="wide")
st.title("Agentic Data Analysis System (Groq Edition)")


st.sidebar.header("Configuration")
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    api_key = st.sidebar.text_input("Enter Groq API Key", type="password")

csv_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

if csv_file and api_key:
    
    with open("temp_data.csv", "wb") as f:
        f.write(csv_file.getbuffer())
    
    try:
        
        agent = get_agent("temp_data.csv", api_key)
        st.sidebar.success("System Ready")
        
        
        st.subheader("Recommended Questions")
        st.info("""
        - *Find anomalies in cycle_time_in_days*
        - *What is the average throughput?*
        - *Is throughput correlated with cycle_time_in_days?*
        - *Plot a bar chart of incidents*
        """)
        
        
        if "messages" not in st.session_state:
            st.session_state.messages = []

        
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                

        if prompt := st.chat_input("Ask a question about your data..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                with st.spinner("Analyzing..."):
                    try:
                        
                        if os.path.exists("plot.png"):
                            os.remove("plot.png")

                        
                        final_prompt = prompt + " IMPORTANT: If you generate a plot, save it as 'plot.png' and do NOT use plt.show()."
                        
                        response = agent.invoke(final_prompt)
                        output_text = response['output']
                        
                        st.markdown(output_text)
                        st.session_state.messages.append({"role": "assistant", "content": output_text})

                        
                        if os.path.exists("plot.png"):
                            st.image("plot.png", caption="Generated Plot")
                            

                    except Exception as e:
                        st.error(f"Error: {e}")

    except Exception as e:
        st.error(f"Connection Failed: {e}")

elif not api_key:
    st.warning("API Key missing.")
else:
    st.info("Please upload a CSV file to start.")