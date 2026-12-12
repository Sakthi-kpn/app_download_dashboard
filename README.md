# KPN Fresh – App Download Dashboard

A one-page dashboard for the staff coupon app-download drive. It's hosted on GitHub Pages and refreshed every hour by GitHub Actions from the **Summary** tab of the App download Google Sheet.

## What's in the folder

| File | What it does |
|---|---|
| `index.html` | The dashboard. Reads `data.json` and checks for a new copy every 15 minutes. |
| `data.json` | The latest copy of the Summary tab. Rewritten by the Action. Don't edit it by hand. |
| `scripts/fetch_summary.py` | Downloads the Summary tab and writes `data.json`. Uses only the Python standard library. |
| `.github/workflows/refresh-data.yml` | Runs the script every 15 minutes from 7 am to 10 pm IST and commits `data.json` when the numbers change. |

## One-time setup

1. **Create the repo.** On GitHub, make a new repository, for example `app_download_dashboard`, and upload everything in this folder, including the hidden `.github` folder. Or from the folder:
   ```
   git init
   git add .
   git commit -m "App download dashboard"
   git branch -M main
   git remote add origin https://github.com/Sakthi-kpn/app_download_dashboard.git
   git push -u origin main
   ```
2. **Let the Action save changes.** Go to Settings → Actions → General → Workflow permissions and select **Read and write permissions**.
3. **Turn on Pages.** Go to Settings → Pages → Build and deployment, set Source to **Deploy from a branch**, choose branch `main` and folder `/ (root)`, then Save.
4. **Run it once.** Go to Actions → *Refresh dashboard data* → **Run workflow**. After that it runs every hour on its own.
5. **Open the dashboard.** The address is `https://sakthi-kpn.github.io/app_download_dashboard/`. Share this link.

## Things to know

- **Sheet sharing:** the Google Sheet must stay shared as "Anyone with the link can view", because the Action reads it without signing in.
- **Public data:** on a free GitHub account, the repo has to be public for Pages to work. Anyone with the link can then read `data.json`, which holds outlet-level bills and downloads.
- **Timing:** GitHub can start scheduled runs 5–20 minutes late. Change the time in `refresh-data.yml`; cron times are in UTC, so IST is +5:30.
- **Paused schedule:** GitHub pauses scheduled runs in a repo with no activity for 60 days. The hourly commits count as activity, but only when the numbers change.
- **Summary columns:** the script stops with a clear error, and the dashboard keeps the last good data, if the Summary tab loses any of these columns: Code, Cluster, Outlet Name, Outlet_id, dt, NOB, Number, GNumber, ECOM, App download.
- **Opening the file directly:** `index.html` opened from your computer can't read `data.json`. Use the Pages link, or run `python -m http.server` in the folder and open http://localhost:8000.
