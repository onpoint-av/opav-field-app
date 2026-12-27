# OPAV Field App – crew page

The crew-facing screens of the On Point Audio Visual Field App, hosted on GitHub Pages so crew don't see Google's
"This application was created by a Google Apps Script user" banner.

- **Live page:** https://justin-opav.github.io/opav-field-app/ (opened from a show's crew QR code: `?join=<code>`)
- **Engine:** the Field App's Google Apps Script project. This page sends every action to the crew deployment's `doPost`;
  all data, photos, PDFs and email stay in Google (the "OPAV Field App Data" Sheet and its Drive folders).
- **Nothing secret lives here.** The join code in each QR is what lets crew into their show; the server decides what they can see and do.

## How it's built

`index.html` is generated from the Apps Script project's `Index.html` by `build_pages.py` (kept with the Apps Script code).
Only two things differ: the join code is read from the address bar, and calls go through `fetch` to the Apps Script
web app instead of `google.script.run`. Don't edit `index.html` by hand; change `Index.html`, rebuild, and commit.

Staff keep using the Google staff link (company sign-in).
