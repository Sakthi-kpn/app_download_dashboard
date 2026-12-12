# KPN Fresh – App Download Dashboard

A one-page dashboard for the staff coupon app-download drive, hosted on GitHub Pages:
https://sakthi-kpn.github.io/app_download_dashboard/

## How it gets its data

`index.html` reads the **Summary** tab of the App download Google Sheet directly in the viewer's browser. The sheet refreshes itself every hour. The page re-reads it every 15 minutes, when the viewer comes back to the tab, and when they press Refresh. There's no build step, GitHub job or token.

It needs only one thing: the Google Sheet must stay shared as **"Anyone with the link can view"**. If that's turned off, the page says it couldn't read the Summary tab.

## Summary tab columns the page uses

Code, Cluster, Outlet Name, Outlet_id, dt (day/month/year), NOB, Number, GNumber, ECOM, App download.

## Changing the dashboard

Edit `index.html` and commit. GitHub Pages republishes within a minute or two.
