# Deploying Kelly to Vercel

## Steps to Deploy:

### 1. Add Your API Key to Vercel

In your Vercel project settings:
1. Go to **Settings** → **Environment Variables**
2. Add these variables:
   - Key: `GEMINI_API_KEY`
   - Value: `your-actual-api-key-here`
   - Environment: Production, Preview, Development
   
3. Add optional variables (recommended):
   - Key: `GEMINI_MODEL`, Value: `gemini-2.5-flash`
   - Key: `GEMINI_API_BASE_URL`, Value: `https://generativelanguage.googleapis.com/v1`

### 2. Update Your GitHub Repository

```bash
# Make sure all files are committed
git add .
git commit -m "Add Vercel configuration"
git push origin main
```

### 3. Configure Vercel Project

In your Vercel dashboard:
1. Go to your project settings
2. Under **Build & Development Settings**:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
   - **Install Command**: `npm install`

### 4. Redeploy

After adding environment variables and updating settings, click **Redeploy** in Vercel.

## Alternative: Deploy Backend Separately

If the serverless function approach doesn't work well, you can:

1. **Deploy backend to Render/Railway/Fly.io** (free Python hosting)
2. **Update frontend** to use that backend URL:
   - In Vercel, add environment variable: `VITE_API_URL` = `https://your-backend-url.com/api`

## Local Development

To test locally with your setup:
```bash
# Terminal 1 - Backend
cd C:\Users\kevin\kelly
python app.py

# Terminal 2 - Frontend  
cd C:\Users\kevin\kelly\frontend
npm run dev
```

## Troubleshooting

- **"API key not found"**: Make sure you added `GEMINI_API_KEY` in Vercel environment variables
- **"Cannot connect to backend"**: Check Vercel logs to see if serverless function is running
- **CORS errors**: The backend has CORS enabled, but double-check Vercel logs

## Notes

- `.env` is in `.gitignore` - your local API key is safe
- Vercel will use environment variables you set in the dashboard
- Backend runs as serverless function on `/api/*` routes
- Frontend is static and served from root `/`
