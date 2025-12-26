# 💬 AI Data Analyst

Conversational AI that transforms natural language questions into Python data analysis code with automatic error correction.

## ✨ Key Features

- **🧠 AI-Powered Code Generation**: Converts natural language questions into optimized pandas code using Groq's Llama model
- **🔧 Self-Correcting Intelligence**: Automatically retries and fixes failed code execution up to 3 times
- **💬 Natural Language Interface**: Ask questions in plain English and get detailed analysis results
- **📊 Dynamic Visualizations**: Generate interactive charts and graphs on demand
- **🎯 Real-time Feedback**: See the generated code, execution results, and visualizations in real-time

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- GROQ API key ([Get one here](https://console.groq.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-data-analyst
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your GROQ API key**
   ```bash
   # Windows
   set GROQ_API_KEY="your_api_key_here"
   
   # macOS/Linux
   export GROQ_API_KEY="your_api_key_here"
   ```

4. **Launch the application**
   ```bash
   streamlit run app.py
   ```

## 📖 How It Works

1. **Upload Data**: Start by uploading your CSV file through the sidebar interface
2. **Ask Questions**: Use natural language to ask questions about your data
3. **AI Analysis**: The system generates optimized Python code to answer your query
4. **Self-Correction**: If the initial code fails, the AI automatically fixes and retries
5. **Get Results**: View both textual analysis and dynamic visualizations

### Example Queries
- "Show me the distribution of sales by month"
- "What are the top 10 customers by revenue?"
- "Create a correlation heatmap for numerical columns"
- "Find outliers in the price data"

## 🏗️ Architecture

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit web interface and user interaction logic |
| `agent.py` | AI code generation using Groq's Llama model |
| `executer.py` | Secure code execution and error handling |
| `sales_data.csv` | Sample dataset for testing and demonstration |

## 🛠️ Technical Stack

- **Frontend**: Streamlit
- **AI Model**: Groq Llama-3.3-70b-versatile
- **Data Processing**: Pandas
- **Visualization**: Matplotlib
- **Code Execution**: Secure Python execution environment

## 🚀 Deployment

### Local Development
Follow the installation steps above, ensuring you have the `GROQ_API_KEY` environment variable set.

### Streamlit Cloud Deployment

1. **Fork/Clone this repository** to your GitHub account
2. **Set up secrets** in Streamlit Cloud:
   - Go to your app settings in Streamlit Cloud
   - Navigate to "Secrets" section
   - Add: `GROQ_API_KEY = "your_actual_groq_api_key_here"`

3. **Deploy**: Connect your GitHub repository to Streamlit Cloud and deploy!

**Note**: The `.streamlit/secrets.toml` file is a template and will be ignored by git. Your actual API key should only be configured in the Streamlit Cloud secrets interface.

## 📊 Sample Output

The tool generates both:
- **Text Results**: Statistical summaries, insights, and analysis
- **Visual Plots**: Charts, graphs, and visualizations using matplotlib

## 🔒 Security Features

- **Sandboxed Execution**: Code runs in a controlled environment
- **Input Validation**: Automatic column name validation and error correction
- **Self-Healing**: Built-in retry mechanism for failed operations

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Ready to explore your data with AI? Upload a CSV and start asking questions!** 🚀
