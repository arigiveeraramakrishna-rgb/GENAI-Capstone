# 🚀 Quick Setup Without Docker

## Why No Docker?

Docker is great for **production/deployment**, but for **local development**, you don't need it. You can run everything directly with Python!

---

## ⚡ Quick Setup (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
cp .env.template .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### Step 3: Run Backend (Terminal 1)
```bash
uvicorn app.main:app --reload --port 8001
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8001
INFO:     Application startup complete
```

### Step 4: Run Frontend (Terminal 2)
```bash
streamlit run ui/streamlit_app.py
```

**Expected output:**
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

### Step 5: Open Browser
- **Frontend**: http://localhost:8501
- **API Docs**: http://localhost:8001/docs

---

## ✅ That's It!

Your app is now running locally without Docker!

---

## 📝 Using Makefile (Even Easier)

If you have `make` installed:

```bash
make install      # One time setup
make run-backend  # Terminal 1
make run-frontend # Terminal 2
```

---

## 🧪 Test It

### Submit a Loan via Frontend
1. Go to http://localhost:8501
2. Fill in the form
3. Click "Evaluate Loan"
4. See the decision!

### Test via API
```bash
curl http://localhost:8001/
```

Should return:
```json
{
  "status": "healthy",
  "message": "Agentic AI Loan Approval System is running"
}
```

---

## 🛑 Stop the Application

```bash
# In both terminals
Ctrl+C
```

---

## ❓ Troubleshooting

### Port Already in Use
```bash
# Use different port
uvicorn app.main:app --reload --port 8002
streamlit run ui/streamlit_app.py --server.port 8502
```

### Missing Dependencies
```bash
pip install -r requirements.txt
```

### API Key Not Working
```bash
# Check .env file
cat .env

# Should have: ANTHROPIC_API_KEY=sk-...
```

---

## 💡 When Would I Use Docker?

You'd use Docker for:
- **Deploying to production servers**
- **Running in cloud (AWS, GCP, Azure)**
- **Ensuring same environment everywhere**
- **Team collaboration** (everyone uses same setup)

For **local development**, Python direct is simpler and faster!

---

## ✨ You're Ready!

No Docker needed. Just Python, requirements, and you're good to go! 🎉

