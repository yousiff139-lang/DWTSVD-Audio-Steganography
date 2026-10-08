# Netlify Deploy Folder

This folder contains the compiled, production-ready static assets for the DWT-SVD Audio Steganography Web Application.

## How to Deploy to Netlify

### Option 1: Drag-and-Drop (Netlify Drop)
1. Go to [https://app.netlify.com/drop](https://app.netlify.com/drop) in your browser.
2. Log into your Netlify account.
3. Drag and drop this entire `netlify_deploy` folder into the upload box on the Netlify page.
4. Netlify will immediately publish your website and assign a live URL (e.g. `https://your-site.netlify.app`).

### Option 2: Continuous Deployment via GitHub (Recommended)
1. Go to [https://app.netlify.com](https://app.netlify.com).
2. Click **Add new site** -> **Import an existing project**.
3. Select **GitHub** and authorize your repository (`DWTSVD-Audio-Steganography`).
4. Netlify will automatically detect the settings from `netlify.toml`:
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `dist`
5. Click **Deploy Site**.

## Setting Netlify as Your DNS Host (Custom Domain)
1. In your Netlify site dashboard, navigate to **Site configuration** -> **Domain management**.
2. Click **Add a domain** and enter your custom domain (e.g., `example.com`).
3. Click **Set up Netlify DNS**.
4. Netlify will provide 4 nameservers (for example: `dns1.p01.nsone.net`, `dns2.p01.nsone.net`, etc.).
5. Log into your domain registrar (GoDaddy, Namecheap, Cloudflare, etc.) and update the custom nameservers to point to Netlify's nameservers.
6. Once nameservers propagate, Netlify handles all DNS records, CDN routing, and automatically provisions a free SSL/TLS certificate (Let's Encrypt).

## Connecting the Backend API
This frontend connects to the audio steganography Python backend via `VITE_API_URL`:
- **Local Testing**: Defaults to `http://localhost:8000`.
- **Production Backend**: If you host the FastAPI backend on a cloud host (Render, Railway, Fly.io, or VPS), set the environment variable in Netlify:
  - Go to **Site configuration** -> **Environment variables**.
  - Add: `VITE_API_URL` = `https://your-backend-api-url.com`.
