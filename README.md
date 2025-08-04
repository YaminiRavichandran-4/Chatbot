👾 Chattyy — Gemini-Powered Streamlit Chatbot
A simple web-based chatbot powered by Google's Gemini Pro 2.5 model using the google-generativeai library, built with Streamlit. Ask anything and get instant AI-generated answers!

✨ Features
Chat interface built with Streamlit

Real-time responses using Gemini 2.5 Pro

Clean UI with chat history

Environment variables for API key management

🛠️ Setup Instructions
1. Clone the repository
bash
Copy
Edit
git clone https://github.com/your-username/chattyy-gemini-chatbot.git
cd chattyy-gemini-chatbot
2. Create a virtual environment (optional but recommended)
bash
Copy
Edit
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
3. Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
Your requirements.txt should include:

nginx
Copy
Edit
streamlit
google-generativeai
python-dotenv
4. Get your Gemini API key
Sign up at https://makersuite.google.com/app

Go to API keys section

Copy your API key

5. Set up environment variable
Create a .env file in the project root:

ini
Copy
Edit
GEMINI_API_KEY=your_api_key_here
6. Run the app
bash
Copy
Edit
streamlit run app.py
Replace app.py with your actual script name if it's different.

