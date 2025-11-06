# Alternative Deployment Options

Since Vercel has issues with Python serverless functions, here are easier alternatives:

---

## ✅ Option 1: Render (RECOMMENDED)

**Free tier:** 750 hours/month, automatic deploys from GitHub

### Steps:

1. **Sign up**: Go to https://render.com and sign in with GitHub

2. **Create Web Service**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repo: `kevinnjaison/kelly`
   - Configure:
     - **Name**: `kelly-backend`
     - **Environment**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python app.py`
     - **Plan**: `Free`

3. **Add Environment Variables**:
   - Click "Environment" tab
   - Add:
     - `GEMINI_API_KEY` = your-api-key
     - `GEMINI_MODEL` = gemini-2.5-flash
     - `GEMINI_API_BASE_URL` = https://generativelanguage.googleapis.com/v1

4. **Deploy Backend**: Click "Create Web Service"

5. **Deploy Frontend** (Render Static Site):
   - Click "New +" → "Static Site"
   - Connect same repo
   - Configure:
     - **Build Command**: `cd frontend && npm install && npm run build`
     - **Publish Directory**: `frontend/dist`
   - Add Environment Variable:
     - `VITE_API_URL` = `https://kelly-backend.onrender.com/api`

6. **Done!** Your site will be live at `https://kelly-frontend.onrender.com`

**Note:** Free tier sleeps after 15 min of inactivity. First request takes ~30s to wake up.

---

## ✅ Option 2: Railway

**Free tier:** $5 credit/month (usually enough)

### Steps:

1. **Sign up**: Go to https://railway.app and sign in with GitHub

2. **New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose `kevinnjaison/kelly`

3. **Add Environment Variables**:
   - Click on your service
   - Go to "Variables" tab
   - Add:
     - `GEMINI_API_KEY` = your-api-key
     - `GEMINI_MODEL` = gemini-2.5-flash
     - `GEMINI_API_BASE_URL` = https://generativelanguage.googleapis.com/v1
     - `PORT` = 5000

4. **Configure**:
   - Railway auto-detects Python
   - It will automatically run `python app.py`

5. **Get Domain**:
   - Click "Settings" → "Generate Domain"
   - Your API will be at: `https://your-app.railway.app/api`

6. **Deploy Frontend to Vercel** (since frontend works):
   - Keep using Vercel for frontend only
   - Update environment variable: `VITE_API_URL` = `https://your-app.railway.app/api`

---

## ✅ Option 3: PythonAnywhere

**Free tier:** Always free, simple setup

### Steps:

1. **Sign up**: https://www.pythonanywhere.com

2. **Upload Code**:
   - Go to "Files" tab
   - Upload all your Python files (app.py, llm_handler.py, prompts folder)
   - Or clone from GitHub: `git clone https://github.com/kevinnjaison/kelly.git`

3. **Install Dependencies**:
   - Go to "Consoles" → "Bash"
   - Run: `pip install flask flask-cors`

4. **Create Web App**:
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Flask"
   - Python version: 3.10
   - Path to Flask app: `/home/yourusername/kelly/app.py`

5. **Set Environment Variables**:
   - In Web tab, scroll to "Environment variables"
   - Add your GEMINI variables

6. **Reload**: Click "Reload" button

7. **Your API**: `https://yourusername.pythonanywhere.com/api`

---

## 🚀 Quick Recommendation

**For easiest setup**: Use **Render**
- Backend on Render (Python web service)
- Frontend on Render (Static site) or keep on Vercel

**Push to GitHub first**:
```bash
git add .
git commit -m "Add deployment configurations"
git push origin main
```

Then follow the Render steps above!

---

## Update Frontend to Use New Backend

Once your backend is deployed, update the frontend:

1. In Vercel (or wherever frontend is):
   - Go to Settings → Environment Variables
   - Update `VITE_API_URL` to your new backend URL
   - Example: `https://kelly-backend.onrender.com/api`

2. Redeploy frontend

Done! 🎉
