# ARAMI Invoice Generator - Render Deployment Guide

## 🚀 Deployment Steps

### 1. Prepare Your Repository
- Ensure all files are committed to your Git repository
- Make sure the repository is public (for free Render deployment)

### 2. Deploy on Render

1. **Go to Render Dashboard**
   - Visit [render.com](https://render.com)
   - Sign up/Login with your GitHub account

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the repository containing this project

3. **Configure Service Settings**
   - **Name**: `arami-invoice-generator`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Plan**: Free (or choose paid plan for better performance)

4. **Environment Variables** (Optional)
   - `FLASK_ENV`: `production`
   - `FLASK_DEBUG`: `false`

5. **Deploy**
   - Click "Create Web Service"
   - Render will automatically build and deploy your app
   - Wait for deployment to complete (usually 2-5 minutes)

### 3. Access Your Application
- Once deployed, you'll get a URL like: `https://arami-invoice-generator.onrender.com`
- The invoice generator will be accessible at this URL

## 📁 Project Structure
```
invoice_generator/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile             # Render deployment file
├── render.yaml          # Render configuration
├── templates/
│   └── index.html       # Web form
├── static/
│   ├── logo_new.png     # Company logo
│   └── [generated PDFs] # Generated invoices
└── DEPLOYMENT.md        # This file
```

## 🔧 Configuration Files

### requirements.txt
```
Flask==3.1.2
reportlab==4.4.4
Pillow==12.0.0
```

### Procfile
```
web: python app.py
```

### render.yaml
```yaml
services:
  - type: web
    name: arami-invoice-generator
    env: python
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: python app.py
    envVars:
      - key: FLASK_ENV
        value: production
      - key: FLASK_DEBUG
        value: false
```

## 🎯 Features After Deployment
- ✅ Professional invoice generation
- ✅ Dynamic form with bedroom type dropdown
- ✅ Legal/Individual customer types
- ✅ VAT calculations
- ✅ PDF download functionality
- ✅ Company logo integration
- ✅ Single-page invoice layout

## 📝 Notes
- Free tier has some limitations (sleeps after inactivity)
- For production use, consider upgrading to a paid plan
- All generated PDFs are temporary and cleaned up automatically
- The application is fully functional and ready for production use

## 🆘 Troubleshooting
- If deployment fails, check the build logs in Render dashboard
- Ensure all dependencies are in requirements.txt
- Make sure the repository is public (for free tier)
- Check that all file paths are correct
