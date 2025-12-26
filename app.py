import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from agent import generate_python_code
from executer import execute_generated_code

# 1. PAGE CONFIG
st.set_page_config(page_title="AI Data Analyst Agent", page_icon="📊", layout="wide")

st.title("🤖 Autonomous Data Analyst Agent")
st.markdown("Upload a CSV file and ask questions about your data. The agent will generate and execute Python code to provide answers.")

# 2. SIDEBAR
with st.sidebar:
    st.header("Upload Data")
    uploaded_file = st.file_uploader("Upload a CSV file", type="csv")
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            df.columns = df.columns.str.strip() # Clean column names
            df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x) # Clean string data
            st.success("Data Loaded!")
            st.write("Columns detected:")
            st.write(list(df.columns)) # Show user actual column names
        except Exception as e:
            st.error(f"Error loading CSV: {e}")

# 3. CHAT INTERFACE
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "plot" in message:
            st.pyplot(message["plot"])

# 4. MAIN LOGIC (THE SELF-CORRECTION LOOP)
if uploaded_file is not None:
    if user_query := st.chat_input("Ask something..."):
        
        with st.chat_message("user"):
            st.markdown(user_query)
        st.session_state.messages.append({"role": "user", "content": user_query})
        
        with st.chat_message("assistant"):
            status = st.empty()
            
            # --- THE LOOP STARTS HERE ---
            MAX_RETRIES = 3
            current_code = None
            last_error = None
            final_response = "Could not generate a response."
            figure = None
            
            for attempt in range(MAX_RETRIES):
                try:
                    if attempt == 0:
                        status.markdown(f"🧠 **Thinking (Attempt 1)...**")
                        # First try
                        current_code = generate_python_code(df, user_query)
                    else:
                        status.markdown(f"🔧 **Fixing Error (Attempt {attempt+1})...**")
                        # Retry with error message
                        current_code = generate_python_code(df, user_query, current_code, last_error)
                    
                    # Show code (Transparency)
                    with st.expander(f"Attempt {attempt+1} Code"):
                        st.code(current_code, language='python')
                    
                    # Execute
                    text_output, figure, error = execute_generated_code(current_code, df)
                    
                    if error:
                        # If execution failed, store error and loop again
                        last_error = error
                        print(f"Attempt {attempt+1} failed: {error}") # Log to terminal
                        continue 
                    
                    # IF WE GET HERE, SUCCESS!
                    status.empty()
                    if text_output:
                        final_response = f"**Result:**\n```\n{text_output}\n```"
                    else:
                        final_response = "Done."
                    
                    if figure:
                         st.pyplot(figure, use_container_width=True)
                    st.markdown(final_response)
                    break # Break out of the loop
                    
                except Exception as e:
                    last_error = str(e)
            
            # Save to history
            if last_error and not figure and "Result" not in final_response:
                st.error(f"Failed: {last_error}")
                final_response = f"I failed to run the code. Error: {last_error}"
            
            msg_payload = {"role": "assistant", "content": final_response}
            if figure: msg_payload["plot"] = figure
            st.session_state.messages.append(msg_payload)

else:
    st.info("👈 Please upload a CSV file in the sidebar to start.")