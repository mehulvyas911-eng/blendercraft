# Free discovery and marketing plan

BlenderCraft already has a public GitHub repository, search-oriented project metadata, a polished README, relevant GitHub topics, responsive docs assets, and a static site prepared for GitHub Pages. The highest-impact remaining step is to make the site reachable: GitHub Pages is currently disabled, and the deployment workflow fails because there is no Pages site to configure. Search Console, Bing Webmaster Tools, and other live-site audits cannot be used on the docs URL until that is fixed. No free tool, SEO change, directory listing, or crawler setting can guarantee a ranking or make Claude or ChatGPT recommend the project.

This is a prioritized set of free tools and channels relevant to a small open-source Blender/MCP project, not a claim to enumerate every marketing tool worldwide. Free tiers change; check current limits before relying on a provider. The tools below do not require paid plans, though several require an account or site ownership verification.

## Free tools worth using

| Tool | Cost and access | Use for BlenderCraft |
|---|---|---|
| [Google Search Console](https://search.google.com/search-console/) | Free; Google account and verified site property | After Pages is live, check indexing, search queries, clicks and crawl errors. Submit the sitemap and inspect the homepage. Google says sitemap submission and an indexing request do not guarantee inclusion. [1] [2] |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | Free; site verification required | Review Bing crawl and search data, inspect URLs, run Site Scan, check robots rules, submit a sitemap, and use its keyword and backlink reports. Bing also offers IndexNow for participating search engines. [3] |
| [Ahrefs Free](https://ahrefs.com/webmaster-tools) | Free account; ownership verification; 5,000 Site Audit crawl credits per verified project each month and up to 1,000 visible backlinks or keywords at once | Optional second opinion on technical issues, referring sites, search queries, and page traffic after the site is live. [4] |
| [PageSpeed Insights](https://pagespeed.web.dev/) | Free; public live URL needed | Recheck the published page's performance and available field data. A new site may not yet have field data. [5] |
| [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) | Free and open source; runs in Chrome DevTools or from the command line | Audit performance, accessibility, SEO, and best practices locally before publishing and after material changes. [6] |
| [Nu HTML Checker](https://validator.w3.org/nu/) | Free | Catch HTML conformance problems in source or on the live URL. [7] |
| [Schema.org Validator](https://validator.schema.org/) | Free | Check that JSON-LD uses valid Schema.org vocabulary. This checks structured data, not search rank. [8] |
| [Google Rich Results Test](https://search.google.com/test/rich-results) | Free; live page or code input | Check for Google-supported rich-result eligibility. BlenderCraft's generic CreativeWork metadata is not a promise of a special search result. [9] |
| [Google Trends](https://trends.google.com/trends/) | Free | Compare relative interest and seasonality for terms such as “Blender MCP,” “Blender agent skills,” and “Blender Codex.” Trends data is not exact monthly search volume. [10] |

Google Ads Keyword Planner is not included in the no-cost workflow because Google's current setup instructions require billing information to access its basic keyword-idea feature. Do not add payment details just to do SEO research. [11]

## Free distribution channels

GitHub remains the most direct channel for this software. GitHub says a README is often the first thing a repository visitor sees, and repository topics help users find projects by subject. BlenderCraft's README already explains the value, installation, agent clients, production routes, MCP requirement, license, and acknowledgements. Its description and focused topics were updated in the previous SEO pass. [12] [13]

The next organic distribution step is one accurate contribution to a relevant curated directory. The [Awesome Blender](https://github.com/agmmnn/awesome-blender) list has an AI and MCP section and includes agent skill projects, so BlenderCraft fits the topic. Submit only if it meets the list's current contribution rules and the entry can be independently checked. Use one factual sentence, its license, and the repository link. Do not resubmit or ask people to star it in exchange for inclusion. [14]

A [Show HN](https://news.ycombinator.com/showhn.html) post costs nothing, but HN asks for a substantial project people can actually try, made by the person posting. BlenderCraft needs Blender and a separate MCP server, so a post is more credible when it includes a short real workflow demo, exact prerequisites, and a clear way to reproduce the result. Do not ask friends to upvote or comment. [15]

Share a useful release or workflow demonstration in Blender and developer communities only where their current rules allow self-promotion. A post should teach or show something useful even if a reader never installs BlenderCraft. Identify yourself as the maintainer, link once, answer follow-up questions, and avoid repetitive cross-posting. Accounts and access to community spaces may be required, but posting need not involve paid ads.

## AI search and answer-engine discovery

Answer engines are more likely to retrieve information they can access, understand, and trust. For BlenderCraft, the practical work is a working public docs URL, straightforward setup instructions, precise statements about which Blender MCP server is required, real examples, current releases, and links from relevant Blender or agent-tool resources. Google says the usual search foundations also apply to its AI search features, and pages must meet ordinary crawl and index requirements. Eligibility still does not guarantee display. [16]

OpenAI distinguishes `OAI-SearchBot`, which supports ChatGPT search, from `GPTBot`, which relates to model training. Anthropic distinguishes `Claude-SearchBot` for search quality from `ClaudeBot` for training and `Claude-User` for user-directed retrieval. Once a site is live, the owner can choose to permit `OAI-SearchBot` and `Claude-SearchBot` in `robots.txt` while separately deciding whether training crawlers may access the site. These choices should reflect the owner's content preferences; allowing a search crawler does not guarantee that an answer will cite or recommend the repository. [17] [18]

Do not spend time on “AI ranking hacks.” Google's current guidance says it does not use `llms.txt` for Google Search visibility and that no special AI markup is required. A plain `llms.txt` can be maintained for other services that choose to read it, but it is optional and is not a proven ranking lever for Claude or ChatGPT. Do not add fake testimonials, copied directory listings, mass-generated keyword pages, or artificial backlink exchanges. [16]

## What is done and what is still blocked

The previous SEO commit added technical metadata, JSON-LD, responsive lightweight site assets, and relevant README and repository-topic improvements. Local tests reported Lighthouse scores of 95 for Performance and 100 for Accessibility, Best Practices, and SEO. The Nu HTML Checker reported no messages. These are local source checks, not live-site or search-engine performance data.

The URL `https://mehulvyas911-eng.github.io/blendercraft/` currently returns 404. GitHub Actions logs say the `configure-pages` step cannot find an enabled Pages site. I checked the repository API and attempted the Pages setup endpoint; the connected GitHub integration returned `403 Resource not accessible by integration`. The workflow cannot enable Pages by itself with `GITHUB_TOKEN`; GitHub's configure-pages action requires a different token with the appropriate Pages or administration permission to enable it. [19] [20]

To unblock publication, the repository owner should open **Settings → Pages** and choose **GitHub Actions** as the publishing source. Then rerun **Actions → Publish documentation site**. GitHub's standard Actions runners are free for public repositories. After the URL returns HTTP 200, add the exact canonical URL and sitemap, then verify the site in Google Search Console and Bing Webmaster Tools. Do not submit the current 404 URL for indexing. [19] [20]

## A low-cost monthly routine

1. Confirm the homepage and setup links return successfully. Run Lighthouse and the Nu HTML Checker after site changes.
2. Review Search Console and Bing Webmaster Tools for queries, indexed pages, crawl errors, and links. Use Ahrefs Free only if the extra audit or backlink view answers a specific question.
3. Write or improve one genuinely useful page based on real user questions, such as installing the MCP connection in one client or comparing reference-matching workflows. Link it from the README and the site's navigation.
4. Publish a tagged GitHub release when the skill pack meaningfully changes. Include a concise changelog, supported clients, prerequisites, and a reproducible example.
5. Share a demo where Blender users or agent-tool developers already ask for this help. Track referral visits and substantive feedback, not raw impressions or star count alone.

## References

[1]: https://support.google.com/webmasters/answer/9128668 "About Search Console"
[2]: https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview "Learn about sitemaps"
[3]: https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/ "Start Using Bing Webmaster Tools to Improve Your Site Visibility"
[4]: https://ahrefs.com/webmaster-tools "Ahrefs Webmaster Tools"
[5]: https://pagespeed.web.dev/ "PageSpeed Insights"
[6]: https://developer.chrome.com/docs/lighthouse/overview/ "Lighthouse overview"
[7]: https://validator.w3.org/nu/ "Nu HTML Checker"
[8]: https://validator.schema.org/ "Schema.org Validator"
[9]: https://search.google.com/test/rich-results "Rich Results Test"
[10]: https://trends.google.com/trends/ "Google Trends"
[11]: https://support.google.com/google-ads/answer/7337243?hl=en "Use Keyword Planner"
[12]: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes "About the repository README file"
[13]: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics "Classifying your repository with topics"
[14]: https://github.com/agmmnn/awesome-blender "Awesome Blender"
[15]: https://news.ycombinator.com/showhn.html "Show HN"
[16]: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide "Optimizing your website for generative AI features on Google Search"
[17]: https://developers.openai.com/api/docs/bots "Overview of OpenAI Crawlers"
[18]: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler "Does Anthropic crawl data from the web, and how can site owners block the crawler?"
[19]: https://github.com/actions/configure-pages "actions/configure-pages"
[20]: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages "Using custom workflows with GitHub Pages"
