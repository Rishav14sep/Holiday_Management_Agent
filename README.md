# 🌍 AI Multi-Agent Holiday Planner

An AI-powered travel planning assistant built using **Microsoft AutoGen AgentChat** and **OpenAI GPT-4o**. The project uses multiple AI agents that collaborate to research destinations and create personalized travel itineraries through a **Round Robin Group Chat** workflow.

---

## 🚀 Features

- 🤖 Multi-Agent Architecture using AutoGen AgentChat
- 🧳 Dedicated Holiday Researcher Agent
- 🗓️ Dedicated Holiday Planner Agent
- 🔄 Round Robin conversation orchestration
- 💬 GPT-4o powered responses
- ⚙️ Environment variable management using dotenv
- 🛑 Configurable conversation termination
- 📦 Modular and extensible codebase

---

## 🏗️ Architecture

```text
              User Query
                   │
                   ▼
        RoundRobinGroupChat
                   │
       ┌───────────┴───────────┐
       ▼                       ▼
Holiday Researcher      Holiday Planner
       │                       │
       └───────────┬───────────┘
                   ▼
          OpenAI GPT-4o Model
                   │
                   ▼
          Final Travel Plan
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| AutoGen AgentChat | Multi-Agent Framework |
| OpenAI GPT-4o | Large Language Model |
| python-dotenv | Environment Variables |
| OpenAI API | LLM Integration |

---

## 📂 Project Structure

```text
holiday-planner/
│
├── main.py                 # Entry point
├── .env                    # OpenAI API Key
├── requirements.txt
└── README.md
```

---

 

 

### Create Virtual Environment

```bash
python -m venv .venv
```

Activate

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or

```bash
pip install autogen-agentchat autogen-ext python-dotenv openai
```

---

## 🔑 Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Run the Application

```bash
python main.py
```

---

## 🤖 Agents

### 🧳 Holiday Researcher

Responsible for:

- Researching destinations
- Tourist attractions
- Local culture
- Weather
- Travel tips
- Budget recommendations

---

### 🗓️ Holiday Planner

Responsible for:

- Creating travel itineraries
- Planning daily schedules
- Suggesting accommodations
- Transportation planning
- Trip optimization

---

## 🔄 Workflow

```text
User Request
      │
      ▼
Holiday Researcher
      │
      ▼
Collect Destination Information
      │
      ▼
Holiday Planner
      │
      ▼
Generate Travel Itinerary
      │
      ▼
Return Final Response
```

---

## 💡 Example Prompt

```text
Plan a 5-day trip to Bali with a budget of $1500.
Include attractions, local food, hotels, and transportation.
```

---

## 📈 Future Improvements

- 🌤️ Weather API Integration
- ✈️ Flight Search Tools
- 🏨 Hotel Booking Integration
- 🗺️ Google Maps API
- 💰 Budget Optimization
- 🌍 Multi-language Support
- 🧠 Memory-enabled Agents
- 🔧 Tool Calling
- 👥 Multi-user Support
- 🌐 Streamlit or FastAPI Interface

---

## 👨‍💻 Author

**Rishav Yadav**

Machine Learning | Generative AI | LLM | AI Agents | AutoGen | LangChain | Python

---
 

 
