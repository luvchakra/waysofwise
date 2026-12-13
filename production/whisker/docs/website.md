# The Ways of the Wise website (website/ folder)

A copy of the site code from github.com/luvchakra/waysofwise, branch `claude/project-thread-noe5vd` (pull request 1), as of 12 December 2026.

- Pages: index.html (hub), whisker.html, season.html?s=N (one feed per season), vedas.html.
- Data: episodes.json (one row per Whisker episode, field `video` = epNN.mp4), vedas.json, img/ (posters).
- config.js: VIDEO_BASE (where the mp4s live) and VIDEO_API (a signed-link endpoint for a future paywall; it returns {url, ttl}, and 401/402 means locked).
- Plan: host the site on Vercel and the videos on Cloudflare R2 (private, signed links), with a paywall later (Supabase + Razorpay/Stripe). Vercel Hobby is non-commercial only; a paywall needs Vercel Pro or another host such as Cloudflare Pages.
- Adding an episode: upload epNN.mp4 to the video host, add img/epNN.jpg and a row in episodes.json.
- The GitHub copy has no Instagram "Post" button (that needs the Claude desktop app).
