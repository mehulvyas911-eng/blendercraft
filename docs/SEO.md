# Free SEO workflow

BlenderCraft's docs homepage is a live static page with descriptive title/description, Open Graph and Twitter preview data, JSON-LD CreativeWork metadata, responsive markup, a compressed hero asset, a self-referencing canonical, and a one-page sitemap. The canonical origin is `https://mehulvyas911-eng.github.io/blendercraft/`.

## Make the site crawlable

GitHub Pages is enabled with **GitHub Actions** as the publishing source. The custom workflow in `.github/workflows/pages.yml` deploys `site/`; the generated root-Jekyll starter workflow has been removed to prevent it replacing the designed homepage. The latest custom deployment succeeded, and the public homepage, hero image, `robots.txt`, and `sitemap.xml` return HTTP 200.

Use the exact public URL consistently. The page now has a self-referencing canonical and `og:url`; the sitemap contains only the live homepage. The deployed `robots.txt` allows `OAI-SearchBot` and `Claude-SearchBot` and currently allows all user agents. That wildcard also allows training crawlers such as `GPTBot` and `ClaudeBot`; change it only if the owner prefers to opt out of training access. Do not set `noindex` on public docs.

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

Search Console and Bing are not connected to this repository, so no ownership verification, sitemap submission, indexing request, or search-performance read has been performed. The live Nu HTML Checker returned zero messages. The [December 18 mobile PageSpeed report](https://pagespeed.web.dev/analysis/https-mehulvyas911-eng-github-io-blendercraft/gaun7t64fz2myc8tcc7ykd?form_factor=mobile) scored 100 for Performance, Accessibility, Best Practices, and SEO; field data was unavailable. A sitemap improves URL discovery but does not guarantee crawling or indexing. Rankings depend on relevance, competition, links, site history, and search-engine evaluation; no score or setup can guarantee a top position.

## On-page direction

Target natural, specific queries already represented by the product: “Blender MCP skills”, “Blender MCP for Cursor”, “Blender AI agent skills”, and “Blender game asset workflow”. Keep headings and body text useful to artists; do not stuff keywords, generate doorway pages, or add unsubstantiated feature claims. Add distinct, genuinely useful workflow pages before creating more landing pages. Earn relevant links from Blender and agent-tool communities rather than buying or automating links.
