# martinosani.it

Personal blog and security advisories, published with GitHub Pages (Jekyll, built by GitHub).

> **This repository is public.** Everything committed here, including drafts and git history,
> is visible to anyone. Keep unpublished or embargoed research elsewhere and copy a post in
> only when it is ready to go live.

## Writing

| What       | Where                                   | URL                         |
|------------|-----------------------------------------|-----------------------------|
| Blog post  | `_posts/YYYY-MM-DD-slug.md`             | `/blog/slug/`               |
| Advisory   | `_advisories/slug.md`                   | `/advisories/slug/`         |
| Images     | `assets/img/<slug>/...`                 | `/assets/img/<slug>/...`    |
| Tool       | add an entry to `_data/tools.yml`       | listed on `/tools/`         |
| About page | `about.md`                              | `/about/`                   |

Start from the templates in `_templates/` (Jekyll does not publish that folder).
Commit and push to `main`; GitHub rebuilds the site in about a minute.

Do not change a slug after publishing: advisory URLs get cited in CVE records.

## Site settings

Name, description, email and social links are in `_config.yml`. Styling is in `assets/css/main.css`.

Feeds: `/feed.xml` (blog) and `/advisories/feed.xml` (advisories).

## Optional local preview

With Docker:

```powershell
docker run --rm -it -p 4000:4000 -v "${PWD}:/srv/jekyll" -w /srv/jekyll ruby:3.3 bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0"
```

Then open http://localhost:4000.
