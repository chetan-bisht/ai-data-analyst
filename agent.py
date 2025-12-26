import pandas as pd
import os
from groq import Groq

# Get API key from environment variable or Streamlit secrets - required for security
api_key = os.environ.get("GROQ_API_KEY")

# Try to get from Streamlit secrets if running in Streamlit
try:
    import streamlit as st
    if not api_key:
        api_key = st.secrets.get("GROQ_API_KEY")
except ImportError:
    pass  # Streamlit not available

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is required. "
        "Please set it as an environment variable or in Streamlit secrets."
    )

client = Groq(api_key=api_key)

def get_dataframe_info(df):
    """
    Enhanced schema: Includes column names, types, AND unique values for categories.
    """
    info = []
    for col in df.columns:
        # Get unique values if the column is categorical (object)
        if df[col].dtype == 'object' and df[col].nunique() < 10:
            unique_vals = df[col].unique().tolist()
            info.append(f"{col} ({df[col].dtype}) - Unique Values: {unique_vals}")
        else:
            info.append(f"{col} ({df[col].dtype}) - Sample: {df[col].iloc[0]}")
    return "\n".join(info)

def generate_python_code(df, user_query, previous_code=None, error_message=None):
    schema = get_dataframe_info(df)
    columns_list = list(df.columns) # Get raw list of columns
    
    # SYSTEM PROMPT
    system_prompt = f"""
    You are an expert Python Data Analyst.
    Your task is to write PANDAS code to analyze a dataframe named 'df'.
    
    The dataframe has the following columns:
    {schema}
    
    Rules:
    1. USE THE EXACT COLUMN NAMES from the schema.
    2. Assume 'df' is already loaded.
    3. Use 'print()' to output text results.
    4. IF PLOTTING: You must use 'plt.figure()' first, then plot, then 'plt.show()'.
    5. Return ONLY the code.
    """
    
    # DYNAMIC PROMPTS
    if error_message:
        # --- THE FIX IS HERE ---
        # We explicitly show the valid columns again in the error prompt
        user_prompt = f"""
        The previous code failed with this error:
        {error_message}
        
        You likely used a wrong column name.
        Here are the ONLY valid columns in the dataframe:
        {columns_list}
        
        Please rewrite the code using the correct column names from the list above.
        """
    else:
        user_prompt = f"User Question: {user_query}\n\nWrite the Python code:"
    
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        model="llama-3.3-70b-versatile",
        temperature=0
    )
    
    code = response.choices[0].message.content
    code = code.replace("```python", "").replace("```", "").strip()
    
    return code