# Free discovery and marketing plan

BlenderCraft's public documentation site is now live at [mehulvyas911-eng.github.io/blendercraft](https://mehulvyas911-eng.github.io/blendercraft/). The custom GitHub Actions deployment publishes the designed `site/` homepage, and the live page has a canonical URL, sitemap, and explicit access for the ChatGPT and Claude search crawlers. Search Console, Bing Webmaster Tools, and other owner dashboards still need separate site verification. No free tool, SEO change, directory listing, or crawler setting can guarantee a ranking or make Claude or ChatGPT recommend the project.

This is a prioritized set of free tools and channels relevant to a small open-source Blender/MCP project, not a claim to enumerate every marketing tool worldwide. Free tiers change; check current limits before relying on a provider. The tools below do not require paid plans, though several require an account or site ownership verification.

## Free tools worth using

| Tool | Cost and access | Use for BlenderCraft |
|---|---|---|
| [Google Search Console](https://search.google.com/search-console/) | Free; Google account and verified site property | Verify the live site, inspect indexing, search queries, clicks and crawl errors, then submit the sitemap. Google says a sitemap or indexing request does not guarantee inclusion. [1] [2] |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | Free; site verification required | Review Bing crawl and search data, inspect URLs, run Site Scan, check robots rules, submit a sitemap, and use its keyword and backlink reports. Bing also offers IndexNow for participating search engines. [3] |
| [Ahrefs Free](https://ahrefs.com/webmaster-tools) | Free account; ownership verification; 5,000 Site Audit crawl credits per verified project each month and up to 1,000 visible backlinks or keywords at once | Optional second opinion on technical issues, referring sites, search queries, and page traffic. [4] |
| [PageSpeed Insights](https://pagespeed.web.dev/) | Free; public live URL needed | The [December 18 mobile report](https://pagespeed.web.dev/analysis/https-mehulvyas911-eng-github-io-blendercraft/gaun7t64fz2myc8tcc7ykd?form_factor=mobile) scored 100 in Performance, Accessibility, Best Practices, and SEO. Field data: No Data. [5] |
| [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) | Free and open source; runs in Chrome DevTools or from the command line | Audit performance, accessibility, SEO, and best practices locally before publishing and after material changes. The previous local audit scored 95 Performance and 100 in the other listed categories. [6] |
| [Nu HTML Checker](https://validator.w3.org/nu/) | Free | Catch HTML conformance problems in source or on the live URL. The deployed homepage returned zero messages in the live validation run. [7] |
| [Schema.org Validator](https://validator.schema.org/) | Free | Check that JSON-LD uses valid Schema.org vocabulary. This checks structured data, not search rank. [8] |
| [Google Rich Results Test](https://search.google.com/test/rich-results) | Free; live page or code input | Check for Google-supported rich-result eligibility. BlenderCraft's generic CreativeWork metadata is not a promise of a special search result. [9] |
| [Google Trends](https://trends.google.com/trends/) | Free | Compare relative interest and seasonality for terms such as “Blender MCP,” “Blender agent skills,” and “Blender Codex.” Trends data is not exact monthly search volume. [10] |

Google Ads Keyword Planner is not included in the no-cost workflow because Google's current setup instructions require billing information to access its basic keyword-idea feature. Do not add payment details just to do SEO research. [11]

## Free distribution channels

GitHub remains the most direct channel for this software. GitHub says a README is often the first thing a repository visitor sees, and repository topics help users find projects by subject. BlenderCraft's README explains the value, installation, agent clients, production routes, MCP requirement, license, and acknowledgements. Its description and focused topics were updated in the previous SEO pass. [12] [13]

The next organic distribution step is one accurate contribution to a relevant curated directory. The [Awesome Blender](https://github.com/agmmnn/awesome-blender) list has an AI and MCP section and includes agent skill projects, so BlenderCraft fits the topic. Submit only if it meets the list's current contribution rules and the entry can be independently checked. Use one factual sentence, its license, and the repository link. Do not resubmit or ask people to star it in exchange for inclusion. [14]

A [Show HN](https://news.ycombinator.com/showhn.html) post is a possible later launch channel. HN asks for a substantial project people can actually try, made by the person posting. BlenderCraft needs Blender and a separate MCP server, so a post is more credible when it includes a short real workflow demo, exact prerequisites, and a clear way to reproduce the result. Do not ask friends to upvote or comment. [15]

Share a useful release or workflow demonstration in Blender and developer communities only where their current rules allow self-promotion. A post should teach or show something useful even if a reader never installs BlenderCraft. Identify yourself as the maintainer, link once, answer follow-up questions, and avoid repetitive cross-posting. Accounts and access to community spaces may be required, but posting need not involve paid ads.

## AI search and answer-engine discovery

Answer engines are more likely to retrieve information they can access, understand, and trust. For BlenderCraft, the practical work is a working public docs URL, straightforward setup instructions, precise statements about which Blender MCP server is required, real examples, current releases, and links from relevant Blender or agent-tool resources. Google says the usual search foundations also apply to its AI search features, and pages must meet ordinary crawl and index requirements. Eligibility still does not guarantee display. [16]

OpenAI distinguishes `OAI-SearchBot`, which supports ChatGPT search, from `GPTBot`, which relates to model training. Anthropic distinguishes `Claude-SearchBot` for search quality from `ClaudeBot` for training and `Claude-User` for user-directed retrieval. BlenderCraft's current `robots.txt` allows both search crawlers. It also has a wildcard allow rule, which permits training crawlers such as `GPTBot` and `ClaudeBot`; change that rule if the owner wants to opt out of training access while retaining search access. A crawler allowance does not guarantee that an answer will cite or recommend the repository. [17] [18]

Do not spend time on “AI ranking hacks.” Google's current guidance says it does not use `llms.txt` for Google Search visibility and that no special AI markup is required. A plain `llms.txt` can be maintained for other services that choose to read it, but it is optional and is not a proven ranking lever for Claude or ChatGPT. Do not add fake testimonials, copied directory listings, mass-generated keyword pages, or artificial backlink exchanges. [16]

## What is done and what remains

The previous SEO pass added technical metadata, JSON-LD, responsive lightweight site assets, and relevant README and repository-topic improvements. The marketing playbook is now linked from the README. GitHub Pages is enabled, the generated root-Jekyll starter workflow was removed, and the custom `site/` workflow deployed successfully in run [50328776885](https://github.com/mehulvyas911-eng/blendercraft/actions/runs/50328776885).

The live homepage, hero image, `robots.txt`, and `sitemap.xml` return HTTP 200. The page contains its canonical URL and Open Graph URL. The live Nu HTML Checker returned zero messages. The prior local Lighthouse audit scored 95 for Performance and 100 for Accessibility, Best Practices, and SEO. The public PageSpeed mobile report scored 100 in its four listed categories and showed no field data. These are lab checks, not search-ranking results.

Google Search Console, Bing Webmaster Tools, and Ahrefs are not connected to this repository. No owner verification, sitemap submission, indexing request, or search-performance review has been done. The repository owner can add the public URL as a site property in each service, complete that service's verification steps, submit `https://mehulvyas911-eng.github.io/blendercraft/sitemap.xml`, then use its URL inspection and performance reports. A sitemap helps discovery but does not guarantee crawling or indexing. [1] [2] [3] [4]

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
