# 🚀 Deployment Guide - Interview Prep Chatbot

## 1. 🌟 Streamlit Cloud (Recommended - FREE)

### Prerequisites
- GitHub account
- Your OpenAI API key

### Steps:

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Interview Prep Chatbot"
   git branch -M main
   git remote add origin https://github.com/yourusername/interview-prep-chatbot.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path: `app.py`
   - Click "Deploy"

3. **Add Secrets**
   - In your app dashboard, click "Settings" → "Secrets"
   - Add:
     ```toml
     OPENAI_API_KEY = "your_openai_api_key_here"
     ```

### ✅ Your app will be live at: `https://yourusername-interview-prep-chatbot-app-xyz123.streamlit.app`

---

## 2. 🐳 Docker + Cloud Platforms

### Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Deploy Options:
- **Heroku**: `heroku create your-app-name`
- **Railway**: Connect GitHub repo
- **Render**: Connect GitHub repo
- **Google Cloud Run**: `gcloud run deploy`

---

## 3. 🔧 Vercel (Alternative)

1. Install Vercel CLI: `npm i -g vercel`
2. Create `vercel.json`:
   ```json
   {
     "builds": [
       {
         "src": "app.py",
         "use": "@vercel/python"
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "app.py"
       }
     ]
   }
   ```
3. Deploy: `vercel --prod`

---

## 🔒 Security Notes

- Never commit API keys to GitHub
- Use environment variables or platform secrets
- Enable HTTPS in production
- Consider rate limiting for public deployments

---

## 📊 Monitoring & Analytics

- **Streamlit Cloud**: Built-in analytics
- **Custom**: Add Google Analytics or Mixpanel
- **Logs**: Monitor via platform dashboards

Choose Streamlit Cloud for the easiest deployment experience!
