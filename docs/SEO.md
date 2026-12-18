# Free SEO workflow

BlenderCraft's docs homepage is a static, content-bearing HTML page with descriptive title/description, Open Graph and Twitter preview data, JSON-LD CreativeWork metadata, responsive markup and a compressed hero asset. A canonical URL and sitemap are intentionally absent while the GitHub Pages URL returns 404; emitting a canonical or sitemap entry for an unpublished origin would be misleading. The repository README remains publicly reachable on GitHub.

## Make the site crawlable

In the repository, open **Settings → Pages** and choose **GitHub Actions** as the publishing source. The workflow in `.github/workflows/pages.yml` is ready to deploy `site/`. Verify that the public Pages URL returns HTTP 200 before configuring canonical URLs or submitting the site to search engines. GitHub's workflow-based Pages publishing must be enabled for the repository by an account with the appropriate permissions.

Once the public site is live, use its exact URL consistently. Add a self-referencing canonical, `og:url`, sitemap and robots.txt that reference only live indexable URLs. For this one-page site, include the home page in the sitemap; keep repository docs discoverable through the homepage links and README. Do not set `noindex` on public docs.

## Free diagnostic tools

| Tool | Best use | Access |
|---|---|---|
| [Google Search Console](https://search.google.com/search-console/) | Verify ownership, submit the sitemap, inspect indexing and queries | Free; requires site/property verification |
| [PageSpeed Insights](https://pagespeed.web.dev/) | Public URL Lighthouse lab analysis and available field data | Free; needs the live URL; field data may not exist for a new site |
| [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) | Local performance, accessibility, best-practices and SEO audit | Free/open source; run against a local or live page |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | Site Scan, URL inspection, keyword research and sitemap monitoring | Free; requires ownership verification |
| [Google Rich Results Test](https://search.google.com/test/rich-results) | Check supported structured data on a live URL | Free; requires a crawlable URL |
| [Schema.org Validator](https://validator.schema.org/) | Validate JSON-LD vocabulary and shape | Free; can inspect a live page or markup |
| [W3C Nu HTML Checker](https://validator.w3.org/nu/) | Catch malformed HTML and document structure errors | Free; accepts a URL or source |

Search Console and Bing are not connected to this repository, so no ownership verification, sitemap submission, indexing request, or search-performance read has been performed. A sitemap improves URL discovery but does not guarantee crawling or indexing. Rankings depend on relevance, competition, links, site history, and search-engine evaluation; no score or setup can guarantee a top position.

## On-page direction

Target natural, specific queries already represented by the product: “Blender MCP skills”, “Blender MCP for Cursor”, “Blender AI agent skills”, and “Blender game asset workflow”. Keep headings and body text useful to artists; do not stuff keywords, generate doorway pages, or add unsubstantiated feature claims. Add distinct, genuinely useful workflow pages before creating more landing pages. Earn relevant links from Blender and agent-tool communities rather than buying or automating links.
