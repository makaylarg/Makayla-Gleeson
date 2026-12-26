# Makayla Gleeson — Marketing Portfolio
GitHub Pages export of approved version 18. All website pages and local media come from the approved source, commit 23018810195c56dd5b3475a0f67a9069446a49bf. No redesign or publication was performed during export.

## Publish (recommended: GitHub Actions)
1. Extract this ZIP, keeping the folder structure intact.
2. Create a **public** GitHub repository named `marketing-portfolio` (or `YOUR-USERNAME.github.io` if you want the root personal-site URL). Use the `main` branch.
3. Upload the **contents** of the extracted ZIP to the repository root, not the ZIP or an enclosing folder. Include the hidden `.github` folder and `.nojekyll` file. GitHub Desktop or Git is recommended if the web uploader skips hidden items. The root should contain `index.html`, the case-study HTML pages, image directories and fonts.
4. Commit/push the files to `main`.
5. In the GitHub repository, open **Settings → Pages**. Under Build and deployment, select **GitHub Actions** as Source.
6. Open **Actions**, select **Publish portfolio to GitHub Pages**, then **Run workflow** on `main` (or rerun if the initial run preceded Pages setup).
7. When the run succeeds, open **Settings → Pages** to find the published URL. Typically: `https://YOUR-USERNAME.github.io/marketing-portfolio/` or `https://YOUR-USERNAME.github.io/` for the personal-site repository.

The included workflow only packages existing static files and resolves canonical URLs, social-sharing metadata, structured data, sitemap and robots.txt using the actual Pages address. No application framework or server is required. Future pushes to main automatically redeploy. GitHub Pages hosts publicly; publish only when ready.

If uploading through the website omits the hidden workflow files, use GitHub Desktop or add `.github/workflows/pages.yml` and `.github/prepare-pages.py` using GitHub's **Add file → Create new file** and paste their contents.

## Local preview
Open index.html or, for the closest server-like behavior, run `python -m http.server 8000` from this directory and open `http://localhost:8000/`.

## Deployment notes
- All website navigation and bundled media use relative paths so the site works at a repository subpath. The portfolio's external links (including the separate interactive Preparing to Launch 2027 vision board, LinkedIn and resume) retain their approved targets.
- The main portfolio uses .html links, as supported by GitHub Pages. Metadata is relative before deployment; the included workflow makes it absolute and writes a valid sitemap and robots.txt for the actual URL.
- Branch-based publishing (Settings → Pages → Deploy from a branch → main → / (root)) can serve the same pages, but does not run the included SEO preparation; use the recommended Actions method for full URL-aware metadata.
- The newsletter metrics remain pending as in the approved version. No new metrics, project claims, or content changes were introduced.
- The existing ChatGPT-hosted site was not changed. Original Sites hosting configuration and Git credentials are not included.

## Export verification
- Matched approved Git source commit and compared all HTML outside the hosting-specific SEO tags; approved markup, CSS and scripts are unchanged.
- All bundled images, fonts and logo match the approved source byte for byte.
- Tested the generated deployment for a representative repository subpath: 11 HTML files, 229 local file/fragment references and slide assets checked with no missing targets.
- External URLs are preserved; the October newsletter's original remote images are still served from Towson University, and the separately hosted vision board is still linked. Their availability depends on the external hosts. External URLs were not re-tested in this export.
