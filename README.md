## What Is ChatRecipe AI?

ChatRecipe AI is a conversational cooking assistant powered by Groq's LLaMA 3.3 model. It uses **AI Tool Calling** to intelligently select the right function based on what the user asks — no manual routing needed.

---

## Key Features

- **AI Tool Calling** — Model automatically selects the right function
- **Recipe Generator** — Full recipes with ingredients and step-by-step instructions
- **Ingredient Substitutes** — Smart alternatives with explanations
- **Cooking Assistant** — General cooking questions and tips
- **Session Stats** — Tracks recipes generated, substitutes found, and questions answered
- **Beautiful UI** — Dark gradient interface with smooth interactions

---

## How AI Tool Calling Works
User sends message

↓

Groq LLaMA receives message + available tools

↓

AI decides which tool fits the request

↓

generate_recipe()     OR     get_substitute()     OR     general_chat()

↓

Result returned to user

This means the AI intelligently routes requests without any hardcoded logic.

---

## Tech Stack

| Technology | Purpose |
|-----------|---------|
| Groq LLaMA 3.3 | Core AI model for all responses |
| AI Tool Calling | Intelligent function selection |
| Streamlit | Interactive web interface |
| Python | Backend logic |
| python-dotenv | Secure API key management |

---

## Project Structure
chat-recipe/

├── app.py          # Streamlit UI with custom CSS

├── tools.py        # AI tool calling logic and functions

├── .env            # API keys (not uploaded to GitHub)

├── requirements.txt

└── README.md

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/Olaniyibenaya/chat-recipe.git
cd chat-recipe
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API key
Create a `.env` file:
GROQ_API_KEY=your_groq_key_here

### 5. Run the app
```bash
streamlit run app.py
```

### 6. Open in browser
http://localhost:8501

---

## Example Interactions

| You say | Tool Selected | What happens |
|---------|--------------|--------------|
| "Make me a vegan pasta recipe" | Recipe Generator | Full recipe with ingredients |
| "What can replace butter?" | Ingredient Substitute | 4 alternatives with explanations |
| "How do I know when oil is hot?" | Cooking Assistant | Helpful cooking tip |

---

## Interview Talking Points

- Implemented **AI Tool Calling** where the LLM autonomously selects functions
- Built **stateful chat interface** maintaining conversation history
- Used **Groq's LLaMA 3.3** for fast, free AI inference
- Designed **responsive dark UI** with custom CSS in Streamlit

---

## Future Improvements

- Add voice input with Whisper audio transcription
- Integrate Spoonacular API for real recipe database
- Add nutritional information per recipe
- Deploy to Streamlit Cloud
- Add meal planning feature
