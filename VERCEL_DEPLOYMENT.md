# Deploying to Vercel

## Overview

This guide will help you deploy both the frontend and backend to Vercel. Vercel supports:
- **Frontend**: Static HTML files (served from `frontend/` directory)
- **Backend**: Python serverless functions (FastAPI via Vercel's Python runtime)

## Prerequisites

1. Vercel account (free tier works)
2. Vercel CLI installed: `npm i -g vercel`
3. Git repository (optional but recommended)

## Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

## Step 2: Configure Environment Variables

Before deploying, set your environment variables in Vercel:

### Option A: Via Vercel Dashboard

1. Go to your project on [vercel.com](https://vercel.com)
2. Navigate to Settings → Environment Variables
3. Add these variables:

```
ANTHROPIC_API_KEY=your-api-key-here
CLAUDE_MODEL=claude-3-5-haiku-20241022
MAX_TOKENS=1200
TEMPERATURE=0.3
ENABLE_CACHE=true
CACHE_TTL_SECONDS=3600
```

### Option B: Via CLI

```bash
vercel env add ANTHROPIC_API_KEY
# Paste your API key when prompted
```

## Step 3: Update Frontend API URL

Before deploying, update the frontend to use Vercel's API routes:

1. The frontend will automatically use relative URLs if you set the API URL to `/api/v1`
2. Or update `frontend/index.html` default API URL to your Vercel domain

## Step 4: Deploy

### First Time Deployment

```bash
# Login to Vercel
vercel login

# Deploy (from project root)
vercel

# Follow the prompts:
# - Set up and deploy? Yes
# - Which scope? (select your account)
# - Link to existing project? No
# - Project name? (enter a name or press Enter)
# - Directory? ./
# - Override settings? No
```

### Production Deployment

```bash
vercel --prod
```

## Step 5: Verify Deployment

After deployment, Vercel will provide URLs:
- **Production URL**: `https://your-project.vercel.app`
- **Preview URL**: `https://your-project-git-branch.vercel.app`

Test the endpoints:
- Frontend: `https://your-project.vercel.app`
- Health Check: `https://your-project.vercel.app/api/v1/health`
- API Docs: `https://your-project.vercel.app/api/docs`

## Project Structure for Vercel

```
LLMAssesment/
├── api/
│   └── index.py          # Vercel serverless function entry point
├── app/                   # Your FastAPI application
├── frontend/              # Static frontend files
├── vercel.json           # Vercel configuration
└── requirements.txt       # Python dependencies
```

## Important Notes

### 1. API Routes

All API routes are prefixed with `/api`:
- `/api/v1/analyze` → Your analyze endpoint
- `/api/v1/health` → Health check
- `/api/docs` → FastAPI docs (if enabled)

### 2. Cold Starts

Serverless functions have cold starts. First request may take 2-5 seconds. Subsequent requests are fast.

### 3. Function Timeout

Vercel free tier has 10-second timeout for serverless functions. Your API calls should complete within this time.

### 4. Environment Variables

- Never commit `.env` file
- Set all variables in Vercel dashboard
- Use Vercel's environment variable encryption

### 5. Caching

In-memory cache won't persist across function invocations. Consider:
- Using Vercel KV (Redis) for persistent caching
- Or disable caching for serverless deployment

## Troubleshooting

### Issue: Function timeout

**Solution**: Optimize your prompts (already done) or upgrade to Pro plan (60s timeout)

### Issue: Module not found

**Solution**: Ensure all dependencies are in `requirements.txt`

### Issue: Environment variables not working

**Solution**: 
1. Check variables are set in Vercel dashboard
2. Redeploy after adding variables
3. Use `vercel env pull` to verify locally

### Issue: CORS errors

**Solution**: Update CORS in `app/main.py` to allow your Vercel domain

## Updating CORS for Vercel

Update `app/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-project.vercel.app",
        "https://*.vercel.app",  # Allow all Vercel preview deployments
        "http://localhost:8080"  # For local development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Continuous Deployment

### Connect GitHub Repository

1. Push your code to GitHub
2. Import project in Vercel dashboard
3. Vercel will auto-deploy on every push

### Manual Deployment

```bash
# Deploy to production
vercel --prod

# Deploy preview
vercel
```

## Cost Considerations

- **Free Tier**: 
  - 100GB bandwidth/month
  - 100 serverless function invocations/day
  - Perfect for development and small projects

- **Pro Tier** ($20/month):
  - Unlimited bandwidth
  - Longer function timeouts (60s)
  - Better for production

## Alternative: Separate Deployments

If you prefer, you can:
1. Deploy **frontend only** to Vercel (static hosting)
2. Deploy **backend** to:
   - Railway
   - Render
   - Fly.io
   - AWS Lambda
   - Google Cloud Run

Then update frontend API URL to point to your backend URL.

## Quick Deploy Script

Create `deploy.sh`:

```bash
#!/bin/bash
echo "🚀 Deploying to Vercel..."

# Update frontend API URL for production
sed -i '' 's|http://localhost:8000/api/v1|/api/v1|g' frontend/index.html

# Deploy
vercel --prod

echo "✅ Deployment complete!"
```

## Monitoring

Vercel provides:
- Function logs in dashboard
- Analytics for frontend
- Real-time function metrics

Check your Vercel dashboard for:
- Function execution time
- Error rates
- Request counts

