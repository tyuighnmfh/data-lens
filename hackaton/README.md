# DataLens | Conversational BI Dashboard

DataLens is a production-grade, scalable web platform that enables non-technical stakeholders to interact with structured data using natural language. It interprets plain English queries, translates them into optimized SQL, and visualizes the results instantly.

## 🚀 Features

- **Natural Language to SQL**: Powered by Google Gemini.
- **Dynamic Visualizations**: Automatic selection of Bar, Line, Pie, or KPI charts based on data shape.
- **Modern UI**: Sleek, glassmorphic design built with Next.js and Tailwind CSS.
- **Secure Execution**: Strict query validation and sanitized LLM outputs.

## 🏗️ Architecture

- **Frontend**: Next.js (App Router), Recharts, Tailwind CSS.
- **Backend**: FastAPI (Python), SQLAlchemy, SQLite.
- **AI Layer**: Google Gemini API for NL → SQL translation.

---

## 🛠️ Getting Started

### Prerequisites

- Node.js (v18+)
- Python (3.9+)
- Google Gemini API Key

### 1. Clone the Repository
```bash
git clone <repository-url>
cd gourav9
```

### 2. Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the `backend/` directory:
```env
GEMINI_API_KEY=your_actual_api_key_here
```

Start the backend:
```bash
uvicorn main:app --port 8000 --reload
```

### 3. Frontend Setup
```bash
cd ../frontend
npm install
```

Start the frontend:
```bash
npm run dev
```

The application will be available at [http://localhost:3000](http://localhost:3000).

---

## 📊 Data Schema Reference

The system is pre-loaded with a dummy dataset containing:
- **Products**: `name`, `category`, `price`
- **Sales**: `product_id`, `region`, `quantity`, `total_amount`, `sale_date`

Try asking:
- "What are our highest performing products?"
- "Show revenue trends over time"
- "Break down performance by region"
