# 🤖 Virtual Support Assistant

A simple **LLM-powered chatbot** built with **Streamlit** and **OpenAI**.
This project was created as part of **SkillCraft Technology – Prompt Engineering Internship (Task 04: Simulating an Assistant)**.

The assistant acts as a **friendly customer support bot**, helping users with basic issues like Wi-Fi, mobile data, and troubleshooting.

---

## ✨ Features

* 🗨️ Chat-style interface (WhatsApp-like bubbles).
* 💾 Conversation memory across turns.
* 🔐 Secure API key management via `.env`.
* ⚡ Powered by **OpenAI GPT models** (`gpt-4o-mini` or `gpt-3.5-turbo`).
* 🎨 Built with **Streamlit** for a simple, modern web UI.

---

## 📂 Project Structure

```
sct_pe_04/
│── main/
│    ├── assistant_app.py   # Main chatbot code
│    ├── requirements.txt   # Dependencies
│    ├── .env               # API key (not committed to Git)
│    └── README.md          # Documentation
```

---

## 🔧 Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/sct_pe_04.git
cd sct_pe_04/main
```

### 2. Install Requirements

```bash
pip install -r requirements.txt
```

### 3. Add Your OpenAI API Key

Create a `.env` file in the `main/` folder:

```
OPENAI_API_KEY=your_api_key_here
```

### 4. Run the Assistant

```bash
streamlit run assistant_app.py
```

If `streamlit` isn’t recognized:

```bash
python -m streamlit run assistant_app.py
```

The app will open in your browser at 👉 `http://localhost:8501`

---

## 🖼️ Demo Screenshot

*(Insert screenshot of your running chatbot UI here)*

---

## 🚀 Future Improvements

* Add a **Reset Chat** button.
* Allow multiple personas (Tutor, Interview Bot, Customer Support).
* Save chat history to a database.
* Deploy on **Streamlit Cloud** or **Render** for public access.

---

## 👩‍💻 Author

Built by **Ariba Hurrain Hussain**
SkillCraft Technology – Prompt Engineering Internship (Task 04)
