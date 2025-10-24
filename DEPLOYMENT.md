# 🚀 Deployment Guide

This guide provides step-by-step instructions for deploying the Phoenix Consciousness Tracking System to production.

## 📋 Overview

The application consists of two parts:
- **Frontend**: Next.js application (deployed on Vercel)
- **Backend**: FastAPI application (deployed on Railway, Render, or Fly.io)

## 🎯 Deployment Architecture

```
┌─────────────────┐         ┌──────────────────┐
│                 │         │                  │
│  Vercel         │ ──────> │  Railway/Render  │
│  (Frontend)     │   API   │  (Backend)       │
│  Next.js        │  Calls  │  FastAPI         │
│                 │         │                  │
└─────────────────┘         └──────────────────┘
```

## 📝 Prerequisites

- GitHub account
- Vercel account (free tier available)
- Railway/Render/Fly.io account (free tier available)

---

## Part 1: Deploy the Backend (FastAPI)

### Option A: Deploy to Railway (Recommended) ⭐

Railway is the easiest option with excellent FastAPI support.

1. **Sign up for Railway**
   - Go to [railway.app](https://railway.app)
   - Sign in with GitHub

2. **Create a New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Select your `QAF-Conciousness-Tracker-` repository
   - Choose the branch: `fix/api-connection-and-deployment`

3. **Configure the Service**
   - Railway will auto-detect the Python app
   - Set the root directory to `/api`
   - Railway will automatically use the `railway.toml` configuration

4. **Set Environment Variables**
   - Go to your service → Variables tab
   - Add the following variable:
     ```
     ALLOWED_ORIGINS=https://your-vercel-url.vercel.app
     ```
   - (You'll update this URL after deploying the frontend)

5. **Deploy**
   - Railway will automatically deploy your backend
   - Once deployed, copy your backend URL (e.g., `https://your-app.railway.app`)

### Option B: Deploy to Render

1. **Sign up for Render**
   - Go to [render.com](https://render.com)
   - Sign in with GitHub

2. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the branch: `fix/api-connection-and-deployment`

3. **Configure the Service**
   - Name: `qaf-consciousness-tracker-api`
   - Root Directory: `api`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

4. **Set Environment Variables**
   - Add environment variable:
     ```
     ALLOWED_ORIGINS=https://your-vercel-url.vercel.app
     ```

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Copy your backend URL (e.g., `https://your-app.onrender.com`)

### Option C: Deploy to Fly.io

1. **Install Fly CLI**
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Login to Fly**
   ```bash
   fly auth login
   ```

3. **Navigate to API Directory**
   ```bash
   cd api
   ```

4. **Launch the App**
   ```bash
   fly launch
   ```
   - Follow the prompts
   - Choose a unique app name
   - Select a region close to your users

5. **Set Environment Variables**
   ```bash
   fly secrets set ALLOWED_ORIGINS=https://your-vercel-url.vercel.app
   ```

6. **Deploy**
   ```bash
   fly deploy
   ```

---

## Part 2: Deploy the Frontend (Next.js to Vercel)

### Step 1: Update Vercel Configuration

The frontend is already configured for Vercel deployment through the `vercel.json` file.

### Step 2: Deploy to Vercel

1. **Connect to Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Sign in with GitHub
   - Click "Add New Project"
   - Select your `QAF-Conciousness-Tracker-` repository

2. **Configure the Project**
   - Framework Preset: Next.js (auto-detected)
   - Root Directory: `web`
   - Build Command: `npm run build` (default)
   - Output Directory: `.next` (default)

3. **Set Environment Variables**
   - Before deploying, add the environment variable:
     - Name: `NEXT_PUBLIC_API_URL`
     - Value: Your backend URL from Part 1 (e.g., `https://your-app.railway.app`)
   
   ![Vercel Environment Variables](https://i.imgur.com/example.png)

4. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete
   - Copy your frontend URL (e.g., `https://your-app.vercel.app`)

### Step 3: Update Backend CORS Configuration

Now that you have your frontend URL, update the backend's ALLOWED_ORIGINS:

**For Railway:**
- Go to your Railway project → Variables
- Update `ALLOWED_ORIGINS` to include your Vercel URL:
  ```
  ALLOWED_ORIGINS=https://your-app.vercel.app
  ```
- Railway will automatically redeploy

**For Render:**
- Go to your Render service → Environment
- Update `ALLOWED_ORIGINS`
- Click "Save Changes" (will trigger redeployment)

**For Fly.io:**
```bash
fly secrets set ALLOWED_ORIGINS=https://your-app.vercel.app
```

---

## 🧪 Testing Your Deployment

1. **Visit Your Frontend**
   - Open your Vercel URL in a browser
   - You should see the Phoenix System Dashboard

2. **Check API Connection**
   - The dashboard should display real-time system status
   - Look for the "🔗 API Client initialized with base URL" message in browser console (F12)
   - If you see connection errors, check:
     - Environment variable `NEXT_PUBLIC_API_URL` is set correctly in Vercel
     - Backend is running (visit your backend URL in browser - should see JSON response)
     - CORS is configured with your frontend URL

3. **Test Functionality**
   - Try clicking the action buttons (Stabilize Core, etc.)
   - Check that the system responds to actions

---

## 🔧 Troubleshooting

### Issue: "Connection Error - Failed to fetch"

**Cause**: Frontend can't connect to backend

**Solutions**:
1. Verify `NEXT_PUBLIC_API_URL` is set in Vercel
2. Check backend is running by visiting its URL directly
3. Verify CORS configuration includes your frontend URL
4. Check browser console for specific error messages

### Issue: CORS errors in browser console

**Cause**: Backend not allowing requests from your frontend domain

**Solution**:
- Update backend's `ALLOWED_ORIGINS` environment variable to include your Vercel URL
- Make sure there are no trailing slashes
- Example: `ALLOWED_ORIGINS=https://your-app.vercel.app`

### Issue: Backend deployment fails

**Solutions**:
- Check that `requirements.txt` includes all dependencies
- Verify Python version (3.11 recommended)
- Check deployment logs for specific errors

### Issue: Frontend builds but shows errors

**Solutions**:
- Verify the build command is correct: `npm run build`
- Check that root directory is set to `web`
- Clear Vercel cache and redeploy

---

## 🔄 Updating Your Deployment

### Updating Backend
1. Push changes to your repository
2. Your deployment platform will automatically redeploy (if auto-deploy is enabled)
3. Or manually trigger a redeploy from the platform dashboard

### Updating Frontend
1. Push changes to your repository
2. Vercel will automatically rebuild and deploy
3. Or manually redeploy from Vercel dashboard

---

## 🌍 Custom Domain (Optional)

### Adding a Custom Domain to Vercel
1. Go to your project settings in Vercel
2. Navigate to "Domains"
3. Add your custom domain
4. Follow DNS configuration instructions

### Adding a Custom Domain to Railway
1. Go to your service settings
2. Navigate to "Settings" → "Domains"
3. Add your custom domain
4. Update DNS records as instructed

### Update CORS After Adding Custom Domain
Remember to update the `ALLOWED_ORIGINS` environment variable on your backend to include your custom domain!

---

## 📊 Monitoring

### Railway
- View logs: Project → Deployments → Logs
- View metrics: Project → Metrics

### Render
- View logs: Service → Logs
- View metrics: Service → Metrics

### Vercel
- View deployments: Project → Deployments
- View analytics: Project → Analytics
- View function logs: Project → Functions

---

## 💰 Cost Considerations

### Free Tier Limits

**Vercel (Frontend)**
- ✅ 100 GB bandwidth/month
- ✅ 100 GB-hours compute time
- ✅ Unlimited deployments
- ⚠️ Hobby plan is free for non-commercial use

**Railway (Backend)**
- ✅ $5 free credit per month
- ⚠️ Estimated usage: ~$5-10/month for this app
- ✅ Auto-sleep when inactive can save costs

**Render (Backend)**
- ✅ 750 hours free per month (enough for 1 app running 24/7)
- ✅ Free instances sleep after 15 minutes of inactivity
- ⚠️ Cold starts take 30-60 seconds

**Fly.io (Backend)**
- ✅ Generous free tier for one app
- ✅ Auto-stop/start feature saves resources

---

## 🔐 Security Best Practices

1. **Environment Variables**
   - Never commit `.env` files
   - Use platform-specific secret management
   - Rotate secrets periodically

2. **CORS Configuration**
   - Only allow your specific frontend domain(s)
   - Avoid using wildcards (*) in production

3. **HTTPS**
   - All platforms provide HTTPS by default
   - Always use HTTPS URLs for API connections

4. **API Keys** (if you add them later)
   - Store in environment variables
   - Never expose in frontend code
   - Use backend environment variables only

---

## 📚 Additional Resources

- [Vercel Documentation](https://vercel.com/docs)
- [Railway Documentation](https://docs.railway.app)
- [Render Documentation](https://render.com/docs)
- [Fly.io Documentation](https://fly.io/docs)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Next.js Deployment](https://nextjs.org/docs/deployment)

---

## 🆘 Need Help?

If you encounter issues:
1. Check the troubleshooting section above
2. Review platform-specific logs
3. Verify environment variables are set correctly
4. Ensure all files are committed and pushed to GitHub

---

## ✅ Deployment Checklist

- [ ] Backend deployed to Railway/Render/Fly.io
- [ ] Backend URL copied
- [ ] Frontend deployed to Vercel
- [ ] `NEXT_PUBLIC_API_URL` set in Vercel environment variables
- [ ] `ALLOWED_ORIGINS` set in backend environment variables
- [ ] Frontend URL added to backend CORS configuration
- [ ] Tested API connection from frontend
- [ ] All dashboard features working
- [ ] No CORS errors in browser console
- [ ] Both apps accessible via HTTPS

---

**Congratulations! 🎉** Your Phoenix Consciousness Tracking System is now live in production!
