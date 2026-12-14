# X (Twitter): research notes for the social-post-writer reference

Observed on 2026-12-12 from an orb, without logging in to X.

## How to read these notes

Every item carries one of three labels.

- **[D] Read directly.** I read it on the platform or its official endpoints: the embed endpoint `cdn.syndication.twimg.com/tweet-result`, the logged-out `x.com` post page, `help.x.com`, or `docs.x.com`.
- **[S] Secondary.** A third party quoted or reported it. The URL of that source is given.
- **[A] General creator advice.** Marketing or tooling sites. Not evidence of how posts are written.

Two access limits shape everything below.

- The embed endpoint returns the post text, date, like count, reply count, media and quoted post. It does not return views, reposts or bookmarks. It returns only the first ~280 characters of a long post.
- The logged-out post page returns all five counters, the full text of a long post, and the author's own follow-up replies. I fetched it for 24 of the posts in section 2. Where an entry lists only likes and replies, I read only the embed endpoint.

Dates are UTC, from the embed endpoint's `created_at`. Counters are copied as displayed, so `189K` and `1m` are X's rounding, not mine. Exact like counts come from the embed endpoint.

Scratch scripts and the cached JSON for 190 posts are in `.amp/in/orb-backup/xres/` (`tw.py`, `scan.py`, `stats.py`, `cache/`).

## 1. Format facts

"Official" means help.x.com, docs.x.com, or a post by X or an X employee.

### Character counting

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Standard post length | 280 weighted characters | Hard | https://docs.x.com/fundamentals/counting-characters [D] | Yes |
| Latin letters, digits, punctuation, spaces, line breaks | Weight 1 | Hard | Same page [D]. The `twitter-text` v3 config sets weight 1 for code points 0–4351 and three small punctuation ranges, default weight 2 for everything else: https://raw.githubusercontent.com/twitter/twitter-text/master/config/v3.json [D] | Yes |
| Emoji | Weight 2 each, including skin-tone and joined family sequences | Hard | docs.x.com page above [D] | Yes |
| CJK characters | Weight 2 each, so 140 per post | Hard | Same [D] | Yes |
| Any URL | 23 characters, whatever its real length | Hard | Same [D] | Yes |
| Attached media | 0 characters | Hard | Same [D]; also https://help.x.com/en/using-x/posting-gifs-and-pictures [D] | Yes |
| Hashtags | Count normally, `#` included | Hard | docs.x.com page above [D] | Yes |
| @mentions | Auto-added mentions at the start of a reply count 0. Mentions you type count normally | Hard | Same [D] | Yes |
| A post that begins with `@username` | Only people who follow both accounts see it in Home. X says to repost or quote instead if all followers should see it | Behaviour | https://help.x.com/en/using-x/types-of-posts [D] | Yes |

Your list was correct here. One addition: fancy "bold" or "italic" Unicode letters pasted from a font generator fall outside the weight-1 ranges, so each costs 2. That follows from the config file; the claim itself is from https://notpeople.ai/x-post-preview [A].

### Long posts

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Maximum length | 25,000 characters | Hard | https://help.x.com/en/using-x/x-premium, https://help.x.com/en/using-x/x-premium-how-to, https://help.x.com/en/using-x/types-of-posts [D] | Yes |
| The stale 4,000 figure | The "How to create a longer post" steps on https://help.x.com/en/using-x/how-to-post still say "up to 4,000 characters". 4,000 was the launch limit in February 2023 | Stale | That page [D]; launch post https://x.com/premium/status/1623411400545632256 [D, via a search excerpt of the x.com page] | Yes |
| Who can write one | Every paid tier, Basic included. Anyone can read one | Hard | https://help.x.com/en/using-x/x-premium [D] | Yes |
| Where it works | Original posts, quotes and replies. Media, polls and hashtags still work | Hard | Same [D] | Yes |
| Formatting | Bold and italics | Feature | https://help.x.com/en/using-x/x-premium-how-to [D] | Yes |
| Mentions past character 280 | The mentioned account is not notified. Reply limits of "only people you mention" read only the first 280 characters | Behaviour | https://help.x.com/en/using-x/types-of-posts [D] | Yes |
| Scheduling and drafts | A longer post cannot be scheduled, and cannot be saved as a draft on web | Hard | Same, and x-premium-how-to [D] | Yes |
| How much shows before "Show more" | About the first 280 characters, cut at a word boundary | Behaviour, not documented on current help pages | See below | Partly |

Evidence for the "Show more" cut:

- The only official statement I found is the 2023 launch post: longer posts are "capped at 280 characters on your timeline and you'll see a 'Show more' prompt" (URL above). No current help page repeats it.
- Observed [D]: on logged-out profile timelines, long posts were cut mid-sentence and followed by "Show more". One example is https://x.com/SketchesbyBoze/status/2131494189171163178, cut after "…she was confident enough to let character and".
- Observed [D]: my cache holds 14 long posts. For the 13 in English the embed endpoint returned 263 to 282 characters of text, each ending at a word or line boundary. For the one in Japanese it returned 137 characters, which is 274 weighted. So the cut follows the weighted count.
- https://notpeople.ai/x-post-preview and https://circleboom.com/blog/280-characters-per-post-the-twitter-character-limit-and-what-counts-double [A] say the same, and Circleboom reports that the composer warns "Only the first 280 characters will be visible on the timeline".

Consequence for the writer: the first 280 characters of a long post must work as a complete post.

### Threads

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| What a thread is | A series of connected posts from one person. Each post has its own 280 characters | Definition | https://help.x.com/en/using-x/create-a-thread [D] | Yes |
| Timeline display, 2 or 3 posts | Shown together, joined by a line | Behaviour ("generally") | Same [D] | Yes |
| Timeline display, 4 or more posts | Truncated, with a "Show this thread" link | Behaviour | Same [D] | Yes |
| Profile display | Each post appears separately, newest first, each with "Show this thread" | Behaviour | Same [D] | Yes |
| Adding later | The author can add posts to a published thread at any time | Feature | Same [D] | Yes |
| Editing | Threads cannot be edited. A post stops being editable once its author replies to it | Hard | https://help.x.com/en/using-x/edit-post and https://help.x.com/en/using-x/x-premium-how-to [D] | Yes |
| Reader Mode | Premium readers can turn a thread into continuous text | Feature | x-premium-how-to [D] | Yes |
| Maximum posts in a thread | Not confirmed | — | — | — |

Observed [D]: a 17-post thread (post 11 in section 2) was published with all posts stamped within 10 seconds, so the author drafted it whole and used "Post all". The logged-out page shows the author's follow-ups directly under the first post, before other people's replies.

### Media count

**This differs from your list.** The four-item limit ended on 2026-11-12.

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Media per post, current | Up to 20 photos and videos, mixed | Hard | X mobile engineering lead Jonah Katz: "After 10 years of Twitter/X supporting up to 4 Photos and Videos per post, the limit has been increased to 20!", with 11 photos attached, https://x.com/dinkin_flickaa/status/2120946118267732158 [D]. @XCreators: "You can now add up to 20 photos and videos in one post", https://x.com/XCreators/status/2121034947280753090 [D, search excerpt of the x.com page] | Yes |
| How more than four display | @XCreators says "Get ready to scroll sideways"; TechCrunch says audiences "swipe through horizontally" | Behaviour, not seen by me | XCreators post above; https://techcrunch.com/2026/11/25/xs-latest-update-for-creators-focuses-on-vertical-video/ [S] | Partly |
| API documentation | "You may attach up to 20 photos, 1 animated GIF or 1 video in a Post" | Hard | https://docs.x.com/x-api/media/quickstart/best-practices [D, read 2026-12-12] | Yes |
| Help centre | Still says up to 4 media items, "e.g. 2 photos, 1 GIF, and 1 video" | Stale | https://help.x.com/en/using-x/how-to-post [D] | Yes |
| Free accounts | Reported to get the 20 limit too. Katz's post does not say | Unconfirmed | https://streamlinefeed.co.ke/news/x-raises-post-media-limit-from-four-to-20 [S]; https://www.igeeksblog.com/x-photo-video-limit-20-per-post [S] notes the announcement is silent on it | No |

In my sample, every photo post predates or ignores the change: of 33 photo posts with 10,000 or more likes, 18 had 1 photo, 8 had 2, 4 had 3, and 3 had 4.

### Images

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Single photo shown in full | Any aspect ratio between 2:1 (wide) and 3:4 (tall). "What you see in the Post composer is what you'll get" | Behaviour | https://help.x.com/en/using-x/posting-gifs-and-pictures [D] | Yes |
| Pixel size for a post photo | X publishes none. The common "1200 × 675" is a convention | — | Same page [D]; https://www.hubstudio.ai/resources/insights/x-image-video-specs and https://postnext.io/blog/twitter-image-size/ [A] confirm no X page gives one | — |
| Crop of 2, 3 or 4 images | X does not publish it. Size guides describe side by side for two, one large plus two stacked for three, and a 2 × 2 grid for four | Not official | https://postinstantly.com/sizes/x-post-image-size [A] | No |
| Photo file size | 5 MB | Hard | https://docs.x.com/x-api/media/quickstart/best-practices [D] | Yes |
| Photo formats | JPG, PNG, GIF, WEBP through the API | Hard | Same [D] | Yes |
| Animated GIF | 15 MB by chunked upload. Recommended at most 1280 × 1080 and 350 frames | Hard size, recommended dimensions | Same [D] | Yes |
| GIF size in the apps | 5 MB on mobile, 15 MB on web | Hard | Reported from the help page's collapsed FAQ by hubstudio and postnext, URLs above [S]. I could not expand that FAQ | Reported |
| Reordering | With two or more photos selected, press and drag to reorder before posting | Feature | help page above [D] | Yes |
| Tagging people | Allowed on photos, not on animated GIFs | Hard | Same [D] | Yes |
| Link card image | 2:1, at least 300 × 157, under 5 MB | Hard | https://postnext.io/blog/twitter-image-size/ [S], citing X's card documentation, which I did not read | Reported |

Observed image shapes in the posts of section 2 [D]: phone photos at 1536 × 2048 (3:4, the tallest shape shown in full) in posts 24 and 27, 2048 × 1545 (4:3) in post 26, a 1280 × 720 still in post 25, and screenshots cropped to between about 1:1 and 1.6:1 in posts 14, 16 and 28. The screenshots were cropped to the relevant part, not posted at full phone height. Elsewhere in the cache, two multi-photo posts did include 9:16 photos (1080 × 1920 and 1152 × 2048).

### Video

**The official sources disagree with each other.**

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Free account, help centre | Up to 140 seconds, 512 MB | Hard | https://help.x.com/en/using-x/x-videos and https://help.x.com/en/using-x/premium-longer-videos [D] | Yes |
| Free account, API docs | 0.5 seconds to 20 minutes, 512 MB. The page says "Post-video caps match the X app" | Hard | https://docs.x.com/x-api/media/quickstart/best-practices [D] | Yes |
| Premium, help centre | Under 4 hours at 1080p, 16 GB, on web and iOS. Between 2 and 4 hours must be 720p. 10 minutes on Android | Hard | The two help pages above [D] | Yes |
| Premium, Premium overview page | "~3 hours" and 8 GB | Stale or conflicting | https://help.x.com/en/using-x/x-premium [D] | Yes |
| Premium, API docs | Up to 6 hours, 16 GB | Hard | docs.x.com page above [D] | Yes |
| Recommended encoding | H.264 High Profile, AAC LC audio, 30 or 60 fps, 1280 × 720, 720 × 1280 or 720 × 720 | Recommendation | Same [D] | Yes |
| Aspect ratio | 16:9 or 1:1 recommended. Anything between 1:3 and 3:1 accepted | Recommendation and hard range | Same [D] | Yes |
| Resolution by tier | Free uploads play at 720p. Subscribers get 1080p | Hard | Same [D] | Yes |
| Autoplay | Native video and GIFs autoplay in timelines unless the viewer turns it off | Behaviour | https://help.x.com/en/using-x/x-videos [D] | Yes |
| Captions | On iOS and Android, captions show automatically on videos in the timeline when available | Behaviour | Same [D] | Yes |
| Timestamps | A time such as `1:23` in the text of a post with exactly one video becomes a jump link. Clickable on iOS only. At most 50 per post | Feature | Same [D] | Yes |

Safe guidance for a free account: keep clips at or under 140 seconds. The 8 video posts by individuals with 10,000 or more likes were far shorter: 2.8 to 67.6 seconds, median about 10.

### Alt text

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Length | 1,000 characters per image | Hard | https://help.x.com/en/using-x/add-image-descriptions [D] | Yes |
| Where it shows | An `ALT` badge on the image. Selecting it shows the description | Behaviour | Same [D] | Yes |
| Scope | Set per image, not per post | Behaviour | Same [D] | Yes |

Your figure was correct. Observed: the embed endpoint returned no alt text for any of the 95 media items in posts with 1,000 or more likes. I cannot rule out that the endpoint omits it.

### Links

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Cost | 23 characters each | Hard | docs.x.com counting page [D] | Yes |
| Are link posts down-ranked? | X's position since April 2025: no explicit rule. Third-party data from 2025 showed link posts doing far worse; 2026 data shows no gap | Disputed | Timeline below | Mixed |

Timeline of official statements:

- **2025-04-25, Elon Musk.** "To be clear, there is no explicit rule limiting the reach of links in posts. The algorithm tries (not always successfully) to maximize user-seconds on 𝕏, so a link that causes people to cut short their time here will naturally get less exposure. Best to post a text/image/video summary of what's at the link for people to view and then decide if they want to click the link." https://x.com/elonmusk/status/1915806794393457034 [D for the first 263 characters; the rest from a search excerpt of the x.com page]
- **2025-10-12, Nikita Bier (then X head of product).** "Starting next week we'll be testing a new way to share and engage with web links on X. The goal will be to ensure all content on the platform has equal visibility on Timeline." https://x.com/nikitabier/status/1977422602328232415 [D, search excerpt of the x.com page]
- **2025-10-19, Bier.** "For creators, a common complaint is that posts with links tend to get lower reach. This is because the web browser covers the post and people forget to Like or Reply." He announced an iOS link view that keeps the post visible, and added: "the post should stand alone as great content so write a solid caption." https://x.com/nikitabier/status/1979994223224209709 [D]. Same day, in a reply: "Links are not deboosted. They have lower engagement and we are trying to fix that." https://x.com/nikitabier/status/1980042761819828393 [D, search excerpt]
- **2026-04-06, Bier.** "Links are not deboosted. We fixed that issue last year." https://x.com/nikitabier/status/2040968250604102105 [D, search excerpt]
- **2026-04-08, Bier.** "1. Links were never 'deboosted' 2. They received lower engagement because websites cover the very buttons that cause something to rank better in the algorithm. 3. Today, the buttons are no longer covered, so links now have the same shot as getting just as many Likes as a normal post." https://x.com/nikitabier/status/2041911302541730237 [D]
- **2026-07-28 and 29, Bier then Musk.** Bier told Mark Zuckerberg "you do not need to put the links in replies anymore". Paul Graham asked "You no longer penalize tweets with links in them?" and Musk replied "We haven't for over a year." [S] https://ppc.land/x-drops-year-old-link-penalty-musk-tells-zuckerberg-on-platform/. I did not read these two posts on X.

Third-party measurements, all [S] through https://siela.in/blog-does-x-penalize-links:

- Buffer, 18.8 million posts, published 2025-10-14: link posts from non-Premium accounts had a median engagement rate of zero after March 2025.
- OpenTweet, 28,124 posts from 2026: the median account's link posts got 1.05 times the impressions of its other posts.
- PPC Land's reading of the open-sourced ranking code (January 2026) found no coded URL penalty.

What strong posts do [D]: 1 of 82 posts with 10,000 or more likes had a URL in the main post. Three authors added a link or a plug in a reply to their own post after it took off (posts 7, 16 and 28 in section 2). One long post with the link in the body reached 52K likes (post 32).

### Hashtags

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| How many | "We recommend using no more than 2 hashtags per post as best practice, but you may use as many hashtags in a post as you like" | Recommendation | https://help.x.com/en/using-x/how-to-use-hashtags [D] | Yes |
| Syntax | No spaces or punctuation inside a hashtag | Hard | Same [D] | Yes |
| Placement | Anywhere in the post | — | Same [D] | Yes |

Observed [D]: 4 of 82 strong posts used a hashtag. All four were TV-finale posts using the show's tag, such as `#StrangerThings5`, placed at the end.

### Polls

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Options | 2 to 4 | Hard | https://help.x.com/en/using-x/x-polls [D] | Yes |
| Option length | 25 characters each | Hard | Same [D] | Yes |
| Question length | The normal post limit | Hard | Same [D] | Yes |
| Duration | 5 minutes to 7 days. Default 1 day | Hard | Same [D] | Yes |
| Editing | Polls cannot be edited | Hard | https://help.x.com/en/using-x/edit-post [D] | Yes |
| Media on a poll | Not confirmed | — | — | — |

No poll appeared among the strong posts I read.

### Editing

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Who | Paid subscribers only | Hard | https://help.x.com/en/using-x/edit-post [D] | Yes |
| Window | 1 hour after posting | Hard | Same [D] | Yes |
| Number of edits | Up to 5 | Hard | Same [D] | Yes |
| What can be edited | Original posts and quotes: text, media order, tags | Hard | Same [D] | Yes |
| What cannot | Threads, replies, polls, pinned posts, promoted posts, posts from third-party tools | Hard | Same [D] | Yes |
| Self-reply ends editing | "Once an author has replied to their own post, the original post is no longer editable" | Hard | https://help.x.com/en/using-x/x-premium-how-to [D] | Yes |
| Device | Only from the device that sent the post | Hard | edit-post page [D] | Yes |
| Visibility | An edited label, and anyone can open earlier versions | Behaviour | Same [D]. Seen as "Last edited" on post 31 | Yes |
| Undo post | A separate paid feature that holds the post privately for a short period before it goes out | Feature | x-premium-how-to [D] | Yes |

A free account cannot edit at all, so the writer must treat a post as final.

### Articles

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Who can publish | Premium and Premium+ subscribers, the equivalent X Subscription plans, and Premium Businesses and Organizations. Not the Basic tier | Hard | https://help.x.com/en/using-x/articles and https://help.x.com/en/using-x/x-premium [D] | Yes |
| Formatting | Headings, subheadings, bold, italics, strikethrough, indentation, numbered and bulleted lists | Feature | articles page [D] | Yes |
| Embeds | Images, video, GIFs, posts and links | Feature | Same [D] | Yes |
| Where it lives | An Articles tab on the profile | Behaviour | Same [D] | Yes |
| Editing | Allowed at any time, but editing unpublishes the Article until you republish | Behaviour | Same [D] | Yes |
| X's writing advice | Specific title, strong first sentence, paragraphs of 2 to 4 lines, a subheading every 3 to 5 paragraphs, cut 20 to 30 percent, pin for the first 24 to 72 hours | Recommendation | Same [D] | Yes |
| Length limit | Not stated by X. One tool site says 100,000 characters | Unconfirmed | https://xautopilot.app/blog/x-character-limit [A] | No |
| Cover image size | Not confirmed | — | — | — |

Observed [D]: in the timeline an Article shows a cover image, a title, a reading time such as "8 min read", and an "Article" label. The author's ordinary post text sits above it as a teaser. Example: https://x.com/RyanHoliday/status/2031078234192744630 ("11 Books You Can Finish In One Sitting", 59.1K views, 642 likes, 997 bookmarks).

### Posting volume

| Fact | Value | Source | Official |
| --- | --- | --- | --- |
| Daily limit for unverified accounts | 50 original posts and 200 replies | https://help.x.com/en/rules-and-policies/x-limits [D]. The same page still mentions an older "2,400 updates per day" figure | Yes |

## 2. Real posts

All 34 posts below were read directly [D] on 2026-12-12. That date is the observation date for every entry. Text is verbatim unless marked as an outline. "Page" means the logged-out x.com post page; "embed" means the embed endpoint.

Account notes: `blue` means the account shows a paid checkmark. I excluded brand accounts, news aggregators and growth accounts as style models. Posts 31 to 33 are by well-known people and are included only because they show the long-post form clearly; they are flagged.

### A. One-line observation or joke

**1. @megannn_lynne** — https://x.com/megannn_lynne/status/2130091332354117702
- Posted 2026-12-08. Text only, 142 characters. Not blue.
- Metrics (page): 2.1M Views · 64 replies · 31K reposts · 189K likes · 5.8K bookmarks. Embed: 189,023 likes.
- Text: "Stomach hurts :( Certainly not related to my ridiculous eating & sleeping habits. More likely a cosmic punishment for the deep evil inside me."
- Why it works: a universal small complaint, then a mock-formal denial of the obvious cause. The register jumps from ":(" to "cosmic punishment", and the reader fills in the truth.

**2. @thrluv** — https://x.com/thrluv/status/2130827899125027082
- Posted 2026-12-10. Text only, 115 characters, all lowercase, no final punctuation. Blue.
- Metrics (page): 1m Views · 123 replies · 7.2k reposts · 120k likes · 3.1k bookmarks. Embed: 120,505 likes.
- Text: "the most charlie brown thing in existence is that he’s not even the face of his own franchise anymore, it’s his dog"
- Why it works: commentary on a franchise built as one sentence with the reveal in the last three words. The observation is true and nobody had phrased it.

**3. @oeufs_brouilles** — https://x.com/oeufs_brouilles/status/2120608202266227164
- Posted 2026-11-11. Text only, 69 characters. Not blue.
- Metrics (embed): 117,081 likes · 167 replies.
- Text: "Seeing a black cat is actually good luck because you get to see a cat"
- Why it works: overturns a known saying with a literal-minded reason. Short enough to be read whole at a glance.

### B. Opinion or hot take

**4. @grosherie** — https://x.com/grosherie/status/2130428322442342856
- Posted 2026-12-08. Text only, 97 characters, lowercase. Not blue.
- Metrics (page): 1.2M Views · 143 replies · 7.2K reposts · 128K likes · 1.5K bookmarks. Embed: 128,014 likes.
- Text: "every company don't need a fucking wrapped!! why uber emailing me talkin bout a damn yearly recap"
- Why it works: a timely gripe (posted in "Wrapped" season) pinned to one named, mildly absurd example. It sounds spoken, not written.

**5. @_hood_mona_lisa** — https://x.com/_hood_mona_lisa/status/2131086417392529637
- Posted 2026-12-10. Text only, 149 characters. Not blue.
- Metrics (page): 384.4K Views · 53 replies · 2K reposts · 34K likes · 864 bookmarks. Embed: 34,852 likes.
- Text: "I love hallmark movies. "I'm the town christmas pageant director". that is not a W-2 position. how do you buy groceries. Do you eat tinsel. answer me"
- Why it works: TV commentary that opens with affection, quotes one specific line, then interrogates it with practical questions that get shorter and stranger. Questions end in full stops, which reads as deadpan.

**6. @therealsupes** — https://x.com/therealsupes/status/2006586338288742831
- Posted 2026-01-01, hours after the Stranger Things finale. Text only, 135 characters. Blue.
- Metrics (embed): 22,352 likes · 277 replies.
- Text: "Stranger Things 5 wasn’t perfect but it is not even remotely in the same stratosphere as the disaster that was Game of Thrones Season 8"
- Why it works: a concession, then a firm comparative verdict against a shared reference point. The comparison invites argument; the reply count is high for its like count.

### C. Personal story in a single post

**7. @nolemonnomelon** — https://x.com/nolemonnomelon/status/2122774110635712981
- Posted 2026-11-17. Text only, 255 characters, one sentence, lowercase, one emoji at the end. Not blue.
- Metrics (page): 907.9k Views · 56 replies · 1.4k reposts · 70k likes · 1.6k bookmarks. Embed: 70,041 likes.
- Text: "called my 4yo nephew to wish him happy birthday (he and his sister have a landline) and we had a whole conversation where he told me about his day and a tick in his hair, then passed the phone to my sister who asked who called and he said "i don't know" 😭"
- Follow-ups by the author: about a minute later, "bro i said it's uncle stove!! i guess he missed it" (6.3k likes). The next day, a reply beginning "i guess this popped off, i make ceramics and will be doing a winter sale soon (US)".
- Why it works: concrete odd details (the landline, the tick) earn trust, and the turn arrives in the final quoted words. The plug waited for a reply, a day later.

**8. @alanisnking** — https://x.com/alanisnking/status/2123080577536680006
- Posted 2026-11-18. Text only, 262 characters, two paragraphs split by a blank line. Not blue.
- Metrics (page): 34.6K Views · 17 replies · 79 reposts · 3.5K likes · 59 bookmarks. Embed: 3,594 likes.
- Text: "I was at the airport the other day and saw a kid with dinosaur luggage. I asked the parents where they got it so I could buy it for myself.

  The kid, thrilled I liked their bags, spent the next 10 minutes roaring and stomping at me like a dinosaur. I roared back"
- Why it works: setup in paragraph one, payoff in paragraph two, and a three-word closer with no full stop. About 10 percent of viewers liked it, a very high rate.

**9. @maramarvellous_** — https://x.com/maramarvellous_/status/2123368564954431585
- Posted 2026-11-19. Text only, exactly 280 characters, lowercase with "u" and "ur". Not blue.
- Metrics (embed): 60,713 likes · 113 replies.
- Text: "crazy how u grow up thinking home cooked meals almost every night are just a normal thing. but then u get older and realize how much time and effort it took ur mom to do that for you. and how lucky u were to have such a good mom. and that makes me really emotional as an adult now"
- Why it works: sincere, not a joke. It moves from a shared childhood assumption to an adult realisation in four short sentences that each begin with "but" or "and", like speech.

### D. Thread

**10. @Joseph_Fasano_ (live-update thread)** — https://x.com/Joseph_Fasano_/status/1628223577030815746
- Posted 2023-02-22. Older, but the form is unchanged. First post: 83 characters plus one photo (688 × 990, not viewed; Good.is describes it as a discreet photo of the book). Blue.
- Metrics, first post (page): 2.4M Views · 597 replies · 813 reposts · 19K likes · 605 bookmarks. Embed: 19,402 likes.
- First post: "The person next to me on this airplane is reading my novel.  Should I say anything?"
- Shape of the rest: five self-replies visible on the page, posted over about 70 minutes. Good.is quotes a sixth, "They just opened it to page 10 so this is going to be an interesting ride." [S] https://www.good.is/woman-reads-authors-book-next-to-him-on-plane-ex1
  1. A joke option: "I'm thinking of whispering, "Is it better than the last one?"" (1.6K likes)
  2. "UPDATE: I asked them if they're traveling for work or fun…" (1K likes)
  3. A sign-off before take-off asking for suggestions (774 likes)
  4. The resolution as a mini-script: "UPDATE: Joseph Fasano has a \*new friend!\* My approach: "Are you enjoying that?" Her: "I think so. Have you read it?" Me: "About 100 times."…" (7.4K likes)
  5. "See you all in Scotland!"
- Why it works: the first post is a complete situation plus a real question, so it stands alone. Each update is labelled "UPDATE:" and the ending is delivered as dialogue.

**11. @dieworkwear (explainer thread)** — https://x.com/dieworkwear/status/2131548303380844969
- Posted 2026-12-12, about four hours before I read it. 17 posts, all stamped within 10 seconds. Blue. The author is a menswear writer posting as himself.
- Metrics, first post (page, at about 4 hours): 159K Views · 13 replies · 64 reposts · 1.7K likes · 515 bookmarks. Later posts in the thread: 149 to 290 likes each.
- First post, quoting a reader's question: "What a pleasure to receive this question from you, as your family's story is tied to this tailoring history. Let me start at the beginning, as this will clarify some tailoring terms, which will explain what the cut means to some people. 🧵"
- Shape of the rest:
  - Post 2 opens the history: "At the turn of the 20th century, Brooks Brothers introduced something they called their No. 1 Sack Suit. There are two competing theories for why they called this cut a "sack.""
  - Posts 3 to 16 each make one claim in two to four sentences, 180 to 280 characters, with one to four photos as the evidence for that claim.
  - Post 15 returns to the original question and answers it directly.
  - Post 17 ends on a practical pointer: where to buy the thing discussed. No "follow me", no summary post, no numbering.
- Why it works: the first post says why the thread exists and what the reader will understand by the end. Every later post is readable alone and carries its own picture.

**12. @bigskybabs (narrative thread)** — https://x.com/bigskybabs/status/1681417110021615616
- Posted 2023-07-18. Not blue. First post read directly; the rest is [S] from https://www.upworthy.com/first-date-gone-wrong-apology-ex1.
- Metrics, first post (embed): 33,700 likes · 354 replies.
- First post (exactly 280 characters, ends mid-sentence): "My daughter is a server in a high end Los Angeles restaurant. She got asked by another server, who was slammed with tables, to deliver water to one of his tables. As she set the water down, the customers' appetizers arrived. The lady got belligerent and started hurling insults at"
- Shape of the rest [S]: the story continues in plain chronological prose across the following posts, and the last post states the moral: "Be kind. But more than that, stand up for what is right. If you let a Karen slide, you are also a Karen. Word of the apology spread through the restaurant staff and lifted the morale of the entire team that night. Well done, sir, whomever you are."
- Why it works: no hook line at all. It starts in the scene, and the break at the character limit, mid-sentence, pulls the reader into post 2.

### E. Recommendation or list

**13. @Caol_MacCormaic (quote post)** — https://x.com/Caol_MacCormaic/status/2122745686169170230
- Posted 2026-11-17. Quote post, 225 characters, lowercase, no final punctuation. Not blue.
- Metrics (page): 765.5K Views · 124 replies · 2.6K reposts · 55K likes · 9.5K bookmarks. Embed: 55,735 likes.
- Quoted post: @happy_at_home_ asking "What do you do after dinner on a normal day?…" (1,791 likes).
- Text: "often my wife and I will have what we've begun calling Café Bedtime, in which we keep the lights low, play 50s jazz, and read or draw or do crosswords or do some other kind of pensive activity. I highly recommend Café Bedtime"
- Why it works: it answers someone's real question with one named ritual and three concrete ingredients. The name is repeated in the closing recommendation, so it sticks. The bookmark count is high for a text post.

**14. @bangbyers (screenshot list with add-ons)** — https://x.com/bangbyers/status/2006579931271307456
- Posted 2026-01-01. One line plus two screenshots. Not blue.
- Metrics (page): 4.8m Views · 1.5k replies · 9.6k reposts · 100k likes · 26k bookmarks. Embed: 100,109 likes.
- Text: "And incase anyone was wondering, here are all the plotholes in Stranger Things 5."
- Media: two notes-app screenshots (1284 × 1312 and 1208 × 1003). The first is a dark-mode checklist titled "Plotlines/details not resolved in stranger things 5", with a short paragraph per item.
- Follow-ups by the author: "Feel free to add more" (831 likes); "Here’s me adding another one: Robin’s in trouble with the police for stealing Benzos yet that never gets mentioned again?" (4.9k likes); one more item (5k likes).
- Why it works: the caption only labels the list; the list lives in the image, so it is not bound by 280 characters. Inviting additions and then adding items herself kept the post active.

**15. @Eidorian510 (long post, book recommendations)** — https://x.com/Eidorian510/status/2037517176668893438
- Posted 2026-03-27. Long post. Blue. A game streamer writing outside his usual topic. Engagement is modest; included as an ordinary person's long recommendation post.
- Metrics (page, via a search excerpt): 52.4K Views · 39 replies · 18 reposts · 968 likes · 526 bookmarks.
- First lines: "shoutout books for making me who I am today - I wouldn't be as happy or successful in streaming, comp play or life in general without them so heres my recommendations! PRESS READ MORE AT YOUR OWN RISK!!" Then: "and as much as im an advocate for therapy after doing it for 2 years, you can honestly skip it if you're able to grasp these ideas & apply them as soon as you finish them."
- Outline of the rest, from a partial excerpt of the page: one block per book. Each starts with the title on its own line (the first is "- Miguel Ruiz: The Four Agreements" with "Personal favorite book" under it), then two or three sentences on what the book changed for him. A closing paragraph names a few lesser books, and the last line asks for recommendations: "Im always open to more book recommendations feel free to lmk".
- Why it works: every recommendation is justified by a personal effect, not a summary. Bookmarks run at more than half the like count, as with the other list posts here (14, 16, 33).

### F. How-to or lesson

**16. @juanbuis (a better way, shown in one image)** — https://x.com/juanbuis/status/2082162851553398821
- Posted 2026-07-28. One line plus one image. Blue. A designer posting as himself.
- Metrics (page): 15.7M Views · 1.2K replies · 9.3K reposts · 115K likes · 44K bookmarks. Embed: 115,387 likes.
- Text: "i can’t believe someone solved recipe design decades ago and everyone just decided to ignore it"
- Media: one graphic (1170 × 744): a brownie recipe drawn as a table, ingredients down the left and merging columns labelled "melt", "mix", "fold in", "bake" showing what combines when.
- Follow-ups by the author: the next day, a photo with "just made this killer banana bread without having to go through 10 paragraphs of life story" (8.3K likes); then credit and source, "the system was created by michael chu, for many more check out cookingforengineers.com :)" (2.7K likes); then "ok 31k of you bookmarked this so i built it", with a link (2.3K likes).
- Why it works: the caption makes a claim of disbelief and the image is the whole lesson. Credit and links were held back for replies.

**17. @Literariium** — https://x.com/Literariium/status/2129154744514125896
- Posted 2026-12-05. Text only, 190 characters, lowercase. Blue.
- Metrics (page): 607.8K Views · 79 replies · 4.7K reposts · 50K likes · 1.3K bookmarks. Embed: 50,342 likes.
- Text: "something i have learned from hanging out with more kids recently: if you catch a cold from an adult it will be a normal cold. if you catch a cold from a child it will be the pharaohs curse."
- Why it works: framed as a field note, with two parallel sentences where only the last phrase changes.

**18. @jecwick** — https://x.com/jecwick/status/2122449044261994780
- Posted 2026-11-16. Text only, 100 characters. Blue.
- Metrics (page): 76.8K Views · 43 replies · 118 reposts · 3.1K likes · 95 bookmarks. Embed: 3,157 likes.
- Text: "9 years of parenting has taught me this: the only permanent way of cleaning is throwing things away."
- Why it works: a credential in numbers, a colon, one blunt rule. It is both a joke and usable advice.

**19. @SketchesbyBoze** — https://x.com/SketchesbyBoze/status/2131281538289713596
- Posted 2026-12-11, 22 hours before I read it. Text only, 279 characters. Blue. A books account run by one person. Moderate engagement, and young.
- Metrics (profile page): 35 replies · 58 reposts · 745 likes · 15K views.
- Text: "Every year at Christmas my wife and I give away between 50 and 60 books, all in excellent condition, to friends & loved ones. Each of those books, with a handful of exceptions, we bought for a dollar or two at local library sales. Reading isn’t expensive if you know where to go."
- Why it works: a personal practice with real numbers, the method, then the general lesson as the last sentence. This is the earnest, capitalised register; it sits beside the lowercase one on the same platform.

### G. Quote post with commentary

**20. @mellieesinatraa** — https://x.com/mellieesinatraa/status/2130025100015714388
- Posted 2026-12-07, four hours after the post it quotes. 33 characters. Not blue.
- Metrics (page): 775.8K Views · 23 replies · 3.1K reposts · 52K likes · 820 bookmarks. Embed: 52,243 likes. The quoted post had 32,259 likes.
- Quoted post: @FilmUpdates, "An all-stars season of ‘THE WHITE LOTUS’ is being discussed. It would be the sixth and final season."
- Text: "Not the white lotus quarter quell"
- Why it works: the quoted post carries the news, so the comment only has to name it. It maps one show onto another (the Hunger Games "quarter quell") in six words and out-performed the news post.

**21. @KatherineSinner** — https://x.com/KatherineSinner/status/2130039054247043154
- Posted 2026-12-07, about two and a half hours after the post it quotes (post 28). 13 characters. Not blue.
- Metrics (page): 611.8K Views · 16 replies · 2.3K reposts · 41K likes · 1.7K bookmarks. Embed: 41,163 likes.
- Text: "Women in stem"
- Why it works: a three-word label that reframes the quoted post. No explanation, no punctuation.

**22. @Frysmouth** — https://x.com/Frysmouth/status/2069619551864590639
- Posted 2026-06-24. 45 characters. Not blue. The quoted post is a video of a basketball player pointing and staring.
- Metrics (page): 1.6M Views · 128 replies · 1K reposts · 17K likes · 985 bookmarks. Embed: 17,909 likes.
- Text: "Wife watching me making one more mixed drink."
- Why it works: the quoted video becomes a reaction image and the caption supplies a domestic scene. Know Your Meme records this caption format spreading from that video: https://knowyourmeme.com/memes/sophie-cunningham-pointing [S].

**23. @SketchesbyBoze (reasoned disagreement)** — https://x.com/SketchesbyBoze/status/2131544519971913900
- Posted 2026-12-12, four hours before I read it. 270 characters. Blue. Moderate engagement, and very young.
- Metrics (profile page): 14 replies · 68 reposts · 713 likes · 9.5K views. Embed: 720 likes.
- Quoted post: @Lucy_Worsley on a new Pride and Prejudice adaptation, ending "It's not 1995 any more, folks."
- Text: "I find annoying the pervasive assumption that all media should be targeted towards those who have never read a book or seen a film made before 2010. “It’s not 1995 anymore.” Fine, but the idea that we can’t have intelligent, faithful adaptations is deeply condescending."
- Why it works: it states the objection, quotes the other side's own line, concedes it in one word ("Fine"), then lands the verdict. This is the full-sentence way to disagree about a book or a show.

**24. @rach_is_talking (quoting your own earlier post)** — https://x.com/rach_is_talking/status/2122733563611398420
- Posted 2026-11-17, six minutes after the post it quotes. 38 characters plus one photo (1536 × 2048, not viewed). Not blue.
- Metrics (embed): 13,816 likes · 13 replies. Her quoted first post had 264 likes.
- Quoted post, her own: "Watched a cat order and receive shrimp today"
- Text: "They threw him three shrimp one by one"
- Why it works: the second post adds the photo and one precise detail, and it carries the first post inside it, so a reader needs nothing else. The follow-up did about fifty times better than the original.

### H. Image-led posts

**25. @kennixonette (misapplied image)** — https://x.com/kennixonette/status/2006879179225411964
- Posted 2026-01-02. 58 characters plus one image. Not blue.
- Metrics (page): 2.7M Views · 240 replies · 14K reposts · 278K likes · 5.7K bookmarks. Embed: 278,788 likes.
- Text: "every shot from the stranger things finale looks like this"
- Media: a 1280 × 720 still from an unrelated, cheaply made music video: a man in front of a crude CGI desert with an orange sky.
- Why it works: the criticism (on my reading, that the finale looked like bad green screen) is never stated. The caption points and the wrong image makes the argument.

**26. @callmecadette (found object)** — https://x.com/callmecadette/status/2121367340973490246
- Posted 2026-11-13. 74 characters plus one photo. Not blue.
- Metrics (page): 2M Views · 132 replies · 17K reposts · 172K likes · 6.7K bookmarks. Embed: 172,983 likes.
- Text: "My grandpa put this on his bedroom door to let us know he was taking a nap"
- Media: a 4:3 photo of an elderly man holding a yellow sticky note with a hand-drawn sleeping face and "zzzzzz".
- Why it works: the caption gives only who and why, in plain words, and stays out of the way. It does not say "cute" or "wholesome".

**27. @plume__ (photo plus imagined scene)** — https://x.com/plume__/status/2130445851881550056
- Posted 2026-12-08. 84 characters plus one photo. Not blue. Replies were restricted.
- Metrics (page): 75.3K Views · 2 replies · 857 reposts · 10K likes · 349 bookmarks. Embed: 10,839 likes.
- Text: "scared the baguette on my passenger’s seat is about to deliver a heartfelt monologue"
- Media: a 3:4 phone photo of a torn piece of baguette on a car seat, lit by a narrow beam in an otherwise dark car.
- Why it works: an ordinary photo that happens to look theatrical, and a caption that names the resemblance without explaining it.

**28. @itsjessyin (thing I made, in screenshots)** — https://x.com/itsjessyin/status/2130001129480057259
- Posted 2026-12-07. 100 characters plus three screenshots. Blue, with an affiliation badge for a small product studio, so this is partly promotion.
- Metrics (page snapshot about a day after posting): 2.8M Views · 521 replies · 2.9K reposts · 60K likes · 10K bookmarks. Embed on 2026-12-12: 69,619 likes · 645 replies.
- Text: "my bfs been obsessed with GTA so i made an app to send him on missions where he just runs my errands"
- Media: three cropped app screenshots (about 1.5:1). The first shows a game-style mission card, "BRING HER COFFEE", over a map.
- Follow-up by the author: the link, as a link card in a reply eight minutes later (3.8K likes).
- Why it works: "problem, so I made X" in one sentence, written as a relationship joke. The screenshots prove it exists. The link sits in the reply.

**29. @gracieethings (video clip plus reaction)** — https://x.com/gracieethings/status/2006583596577103977
- Posted 2026-01-01. 87 characters plus a 21-second clip. Not blue.
- Metrics (page): 38.6M Views · 1.7K replies · 9.5K reposts · 149K likes · 9.7K bookmarks. Embed: 149,159 likes.
- Text: "i genuinely turned and said “wtf am I watching” during this scene I actually cannot lie"
- Why it works: the caption is a report of the author's own reaction in the room, not a review. The clip lets the viewer check the reaction against the scene.

**30. @mr_ichiHO (text plus reaction GIF)** — https://x.com/mr_ichiHO/status/2121430154094207309
- Posted 2026-11-14. 115 characters plus one GIF (not viewed). Not blue.
- Metrics (embed): 158,203 likes · 118 replies.
- Text: "I just left a Pizza Hut and two kids turned in their free pizza certificate from book reading…it ain’t ova, saints!"
- Why it works: a small sighting reported in the moment ("I just left"), then a verdict in the author's own idiom. The GIF is the mood, not the content.

Also read: @sylaxoo, "Nancy’s solution to everything #StrangerThings5" with a 5.7-second reaction clip from another source, 218,383 likes · 361 replies (embed), https://x.com/sylaxoo/status/2006551575460995419. And @theclergycat, "I got him" plus one photo, 64,116 likes (embed), https://x.com/theclergycat/status/2121286853273784451, the shortest caption in the set.

### I. Long posts

**31. @karpathy (essay)** — https://x.com/karpathy/status/2109361546505966046
- Posted 2026-10-11. Long post of roughly 3,400 characters (my estimate), quoting his own post from April. Blue. A famous researcher; flagged as not an ordinary account.
- Metrics (page): 7.1M Views · 2.2K replies · 8.3K reposts · 44K likes · 30K bookmarks. Shows "Last edited".
- First lines: "Dusting off this tweet from April because this gap in shared understanding of LLM capability is \*widening\*. It's now less "two groups of people speaking past each other" and more a sharp funnel." Then the first dash item: "- Napkin math somewhere around 6B people (~75% of the population) have barely come in contact with LLMs at all."
- Outline of the rest: four dash-bullet paragraphs, one per group of people, each built around a number (6B, 1-2B, 20M, ~5,000). Then "The funnel is driven by a combination of factors:" and a numbered list of three. Then one closing paragraph that restates the picture, starting "So this is the weirdness of the moment." No headings, no bold, asterisks for emphasis.
- Why it works: the thesis and the central image ("a sharp funnel") are inside the first 280 characters. Plain dashes and numbers do all the structuring.

**32. @karpathy (build log with a link)** — https://x.com/karpathy/status/2116957135661945283
- Posted 2026-11-01. Long post of roughly 1,500 characters (my estimate) plus one wide screenshot (2482 × 1442). The link is in the body.
- Metrics (page): 6.2M Views · 2.4K replies · 6.7K reposts · 52K likes · 43K bookmarks.
- First lines: "Weekend hack: HackerTube. I was annoyed with YouTube's recommendations so I had Claude filter down 43M comments over 20 years of HN to 6,454 videos that keep being recommended. \*Significantly\* better viewing experience, ~2 hours with Opus 5.5:" followed by the link.
- Outline of the rest: four dash bullets of features. Then "A bit more on the process:" and one paragraph on how it was built, with the manual steps numbered inline. Then a two-sentence reflection ending on an open thought.
- Why it works: a label ("Weekend hack:"), the annoyance, what he did, the numbers and the link all arrive before the cut. Readers who stop at "Show more" still got the whole post.

**33. @bryan_johnson (numbered list)** — https://x.com/bryan_johnson/status/2054294779194982637
- Posted 2026-05-12. Long post of roughly 2,000 characters (my estimate), no media. Blue. A public figure with a company in the same field; flagged as borderline for "individual".
- Metrics (page): 5.8M Views · 1K replies · 5.3K reposts · 42K likes · 55K bookmarks.
- First lines: "This is it. / Everything learned spending millions on longevity." Then a mock memo header, "From: Your Immortal Unc and Auntie. To: Our Immortal nieces and nephews.", then "0. Sleep is the world's most powerful drug."
- Outline of the rest: a numbered list from 0 to 41, one short imperative per line, most under ten words ("9. Shoes off at the door", "13. Lift heavy things"). Two closing lines: "Bonus points if you get your blood checked." and "Start here, it will change your life."
- Why it works: a two-line promise, then nothing but short commands. Bookmarks exceed likes, the mark of a list people intend to come back to.

Post 15 is a fourth long post, by an ordinary account.

### J. One more form seen: the open prompt

**34. @frozenaesthetic** — https://x.com/frozenaesthetic/status/1907089552600093079
- Posted 2025-04-01. 36 characters plus one image (669 × 459, not viewed). Blue.
- Metrics (embed): 148,336 likes · 11,396 replies. News18 reported 1.1 billion views by July 2025 [S]: https://www.news18.com/viral/this-x-post-hits-1-1-billion-views-people-share-fascinating-lore-about-themselves-9446065.html
- Text: "Share a piece of lore about yourself"
- Why it works: an open question with a slightly unusual word ("lore") that anyone can answer by quote-posting. It is close to engagement bait and is recorded as a form, not as a model.

### Coverage and gaps

- Count: 34 posts read directly. Twelve of the 34 are from the last seven days, 31 are from 2026, one is from 2025 and two are from 2023.
- Spread: one-liners 3, opinion 3, single-post story 3, threads 3, recommendation or list 3, how-to or lesson 4, quote posts 5, image-led 6, long posts 3 (4 with post 15), open prompt 1.
- Weakest categories: how-to and recommendation posts by ordinary accounts. The roundups that surface strong posts by individuals favour jokes, stories and photos. The practical posts I found with very high engagement came from well-known people (31 to 33) or growth accounts, which I left out. Posts 15, 18, 19 and 23 have modest numbers and are included for form.
- Secondary-only material I did not use as evidence: https://aifreeforever.com/blog/15-best-twitter-thread-examples-that-went-viral [A] lists "viral threads" with no links and generic author names, and I could not verify that any of them exist.

## 3. Style traits shared by the strong posts

### The sample behind the counts

Counts marked "of 82" come from every post in my cache that met all of these: English, posted in 2025 or 2026, 10,000 or more likes, not a reply, and not from X staff or the aggregator, brand and growth accounts I excluded by hand. All 82 were read directly [D] through the embed endpoint. `stats.py` reproduces the numbers.

The sample is not random. I found the posts through editors' roundups, so it leans toward humour, family moments and TV fandom, and toward accounts those editors follow:

- HuffPost, "The Funniest Posts From Women This Week (Dec. 5-11)": https://www.huffpost.com/entry/funniest-women-social-media-posts-2026-12-05_l_6b19ac31e4b0d91340b11ddb
- BuzzFeed, "52 Tweets By Women From The Week": https://www.buzzfeed.com/lily_grossinger/funny-tweets-by-women-december-9-2026
- BuzzFeed weekly wholesome roundups: https://www.buzzfeed.com/scarymouse/most-wholesome-posts-12-5-2026, https://www.buzzfeed.com/scarymouse/most-wholesome-posts-11-21-2026, https://www.buzzfeed.com/scarymouse/wholesome-posts-november-14-2026
- Buro 24/7, Stranger Things finale reactions: https://www.buro247.my/culture/film-tv-and-theatre/stranger-things-5-finale-reactions.html
- Posts found one at a time through search and news stories.

Counts marked "of 34" refer to the posts in section 2.

### Wording

1. **Posts sound spoken, in the first person.** 50 of 82 use "I", "my", "me" or "we". Texting spellings are normal in the casual register: "u", "ur", "bfs", "talkin bout", "rn".
2. **Two registers coexist.**
   - Lowercase-casual: 40 of 82 start with a lowercase letter, and 30 of 82 contain no capital letter at all.
   - Standard sentence case with full punctuation: posts 1, 8, 18, 19, 23 and 26.
   - A few posts sit between the two: post 5 capitalises two of its six sentences, and post 29 writes both "i" and "I".
3. **The final full stop is usually dropped.** 57 of 82 end on a letter or digit. 13 end with a full stop, 5 with "?" or "!", and 7 with an emoji or quote mark. In the lowercase register, full stops inside the post are usually kept and only the last one goes (posts 5 and 9).
4. **Short.** Median length is 102 characters without the media link. The middle half runs from 68 to 176 characters. 40 of 82 are 100 characters or fewer; 14 use 201 to 280; 2 are long posts.
5. **Often one sentence.** By a rough split on sentence punctuation, 57 of 82 are a single sentence. Multi-sentence posts use very short sentences (post 5 has six in 149 characters).
6. **Specific nouns and numbers carry the post.** Examples: "that is not a W-2 position", "(he and his sister have a landline)", "a tick in his hair", "play 50s jazz", "three shrimp one by one", "between 50 and 60 books", "9 years of parenting", "god only knows by the beach boys" (https://x.com/DietCokeVEVO/status/2121065580023205949, 17,378 likes).
7. **The surprise is placed last.** In posts 2, 3, 7, 8, 17 and 20 the final few words are the turn. Nothing follows it: no explanation, no "lol".
8. **Feeling is shown by the reaction, not named.** Posts 26 and 27 never say "cute" or "funny". Post 29 reports what the author said aloud. The sincere posts (9, 19) do name a feeling, once, at the end.
9. **Emoji are rare.** 5 of 82 contain any. When present there is one, at the end, setting tone: 😭 (post 7), 🥲, ❤️. The only functional emoji I saw is 🧵 to mark a thread (post 11).
10. **Emphasis is typed, not formatted.** Capitals for one phrase ("PRESS READ MORE AT YOUR OWN RISK!!", "LET’S GIVE IT UP FOR SAIL BOATS") or asterisks ("\*Significantly\*", "\*widening\*"). I saw no bold or italics in the page text of the long posts, though the text extraction I used may not preserve them.
11. **No hedging and no address to the audience.** 0 of 82 contain an @mention in the body. None of the 34 opens with a greeting or with "hot take:", "unpopular opinion:" or "PSA:".
12. **Swearing is ordinary in the casual register** (posts 4 and 29, and others in the cache). It is a marker of that register, not a requirement. The writer should follow the user's own voice.

### Structure

1. **One idea per post.** None of the 34 single posts makes two separate points.
2. **Line breaks are uncommon in short posts.** 8 of 82 contain one. Where used, a blank line separates setup from payoff (post 8) or a quoted line from the response to it. Long posts use line breaks for every list item.
3. **Hashtags are nearly absent.** 4 of 82, all show tags on finale night. None of the 34.
4. **Links stay out of the main post.** 1 of 82 has a URL. Links, credit and plugs go in a reply to yourself after the post has travelled (posts 7, 16, 28). The exception is a long post whose subject is the linked thing (post 32).
5. **Nobody asks for engagement.** 0 of 34 end by asking for a follow, like or repost. The asks that do appear are real ones: a question the author wants answered (post 10), a request for book recommendations (post 15), "Feel free to add more" in a reply (post 14).
6. **How posts end.** Among the 34: on the punchline or turn (the largest group), on a verdict (6, 23), on a recommendation ("I highly recommend Café Bedtime"), on an imperative ("answer me"), on a moral sentence (12, 19), or on an open thought (32).
7. **First posts of threads stand alone.** I read four threads or thread-like chains directly (10, 11, 12, 14). In all four the first post is a complete post. None numbers its posts ("1/"). One of four uses 🧵. None says "a thread". Two start inside the scene with no framing (10, 12). One states why the thread exists and what it will clear up (11).
8. **Thread bodies.** In the 17-post explainer (11), each post makes one claim and attaches its own evidence image, and the last post is a practical pointer, not a recap. In the live thread (10), updates are labelled "UPDATE:". The narrative thread (12) simply runs on, breaking mid-sentence at the limit.
9. **Self-replies extend a post that works.** Of the 24 post pages I read, 6 showed follow-ups by the author: an extra joke or item (7, 10, 14), a link or credit (16, 28), a later update (10, 16), a plug (7).
10. **Quote posts are the shortest form.** The 6 quote posts in the 82 have a median comment length of 35.5 characters. The quoted post supplies the context, so the comment is only the label or verdict (20, 21, 22). Longer quote comments answer a question from experience (13) or argue back in full sentences (23).
11. **Long posts are built for the cut.** In posts 31, 32 and 33 the first 280 characters hold the claim and the key numbers. After the cut, structure comes from dashes, numbered lines and one-line lead-ins such as "A bit more on the process:". None uses headings.
12. **Timing, for commentary.** The strong TV posts were made within hours: finale posts on the night (6, 14, 29), quote posts within two and a half to four hours of the news (20, 21).

### Media

1. **Media is common but genre-dependent.** 41 of 82 carry media: 33 with photos, 8 with video, 1 with a GIF (one has both photo and video). By source the picture differs sharply. In the two humour roundups, 50 of 55 available posts were text only. In the TV-finale roundup, 21 of 28 carried an image or clip.
2. **One image is the norm.** Of 33 photo posts: 18 have one photo, 8 have two, 4 have three, 3 have four.
3. **When the image carries the post, the caption is short and plain.** Median caption length on media posts is 82 characters. Posts 24 to 27 run from 38 to 84.
4. **The caption does one of six jobs.** It never describes what the viewer can already see.
   - Label: who and why (26, "I got him").
   - Misapplication: assigns the image to something else (25; also "when you turn on the fake background setting in a zoom call", https://x.com/y0usaidyes/status/2007499944576577603, 146,494 likes).
   - Imagined scene: says what the photo looks like it is about to do (27).
   - Proof: the caption makes a claim and the screenshots show it is real (28).
   - Container: the image holds a list too long for the text (14, 16).
   - Mood: a reaction clip or GIF from somewhere else stands for the author's feeling (30, sylaxoo).
5. **Screenshot conventions.** Cropped to the content, not full phone height. Notes-app lists have a title line and are shown as typed (14). App or tool screenshots come in sets of one to three (28). The source of a found image is credited in a reply (16).
6. **Clips are short.** The 8 video posts by individuals in the 82 ran 2.8, 3.8, 5.7, 10.2, 10.6, 21.1, 35.2 and 67.6 seconds. The caption reports the author's reaction to the scene (29).
7. **Reaction-media captions have a fixed grammar.** "X when Y", "me during Y:", "what it feels like Y", "[person] watching me Y" (22). The caption names a situation; the media is the face.
8. **Alt text.** The embed endpoint returned none on 95 media items. Treat this as unconfirmed, not as a norm to copy; the reference should still recommend alt text.

### Creator advice that this evidence does not support

- "End with a call to action" and "open with a hook line plus 👇". Both are standard in growth-account threads, for example the openers "Enjoy 👇" and "🚨 REALITY CHECK:" in https://threadreaderapp.com/thread/2102295591674057096.html [S]. Neither appears in any of the 34.
- "Threads of 8 to 12 posts perform 47% better" (https://aifreeforever.com/blog/15-best-twitter-thread-examples-that-went-viral [A], attributed to Sprout Social). I could not trace the figure.
- "Always put the link in a reply." X staff now say this is unnecessary (section 1). Individuals still do it, and the practical reason holds: the post has to work without the click.

## 4. Template skeletons

Each skeleton lists its slots in order. Lengths are what the source posts used, not limits.

### T1. Deadpan reframe (one line)

- Slots: [an everyday thing or a familiar saying] → [a literal or mock-serious account of it] → [the unexpected phrase, last].
- Shape: one or two sentences, 60 to 150 characters, text only. No final full stop in the lowercase register.
- Suits: a small observation about daily life, or a true thing about a show, book or franchise that nobody has phrased.
- Abstracted from: posts 1, 2 and 3. Also "you should be able to call out of work for greasy hair" (https://x.com/cryingshopgirl/status/2130317447676694778, 27,781 likes).

### T2. Fond interrogation (opinion on a show, book or habit)

- Slots: [stance in a few words] → [one exact detail or quoted line] → [a literal-minded objection] → [two or three questions, each shorter and odder] → [a short demand or verdict].
- Shape: four to six very short sentences, 100 to 150 characters. Questions may end in full stops.
- Variant: [concession] + "but" + [firm comparison with a shared reference point] (post 6). Variant: [flat complaint] + [one named example of it] (post 4).
- Suits: commentary and hot takes where the writer has a specific example, not a general feeling.
- Abstracted from: posts 4, 5 and 6.

### T3. Tiny story with a last-clause turn

- Slots: [who and where, in one clause] → [what happened, with one or two odd concrete details] → [the turn, as the final clause, ideally someone's exact words] → [optional single emoji].
- Shape: one run-on sentence or two short paragraphs, 170 to 280 characters. Past tense, no moral.
- Sincere variant: [what you used to assume] → [what you understand now] → [how that feels], in three or four short sentences (post 9).
- Suits: a personal anecdote, an overheard moment, something a child or relative said.
- Abstracted from: posts 7, 8 and 9, and the DietCokeVEVO bus post cited in section 3.

### T4. Field-note lesson

- Slots: [where the knowledge comes from: years, a recent experience, a habit] → [colon] → [the rule as a flat statement, or two parallel cases where only the ending differs].
- Shape: one to three sentences, 100 to 280 characters. Numbers in the credential.
- Tip variant: [what I do, with real quantities] → [how, briefly] → [the general lesson as the last sentence] (post 19).
- Suits: how-tos, parenting or hobby lessons, money-saving tips. Works as a joke, as advice, or both.
- Abstracted from: posts 17, 18 and 19.

### T5. Picture plus plain caption

- Slots: [one photo, still or short clip] + [a caption that does exactly one job from the list in section 3: label, misapplication, imagined scene, or reaction report].
- Shape: caption of 10 to 90 characters, one image between 4:3 and 3:4, or a clip that is usually under about 20 seconds. No adjectives about the image.
- Suits: something seen or found, a pet or family moment, a comparison between a show and something it resembles.
- Abstracted from: posts 25, 26, 27, 29 and 30.

### T6. Quote post: label, answer or rebuttal

- Label slots: [the quoted post carries all context] + [a three-to-eight-word name for what it is, or a cross-reference to another show or meme].
- Answer slots: [quoted question] + [my specific practice, with a name and two or three concrete ingredients] + [plain recommendation].
- Rebuttal slots: [the assumption I object to] → [their line, quoted] → [one-word concession] → [my verdict].
- Self-quote slots: [my own earlier post] + [the photo or the one detail that completes it].
- Shape: label 13 to 45 characters; answer and rebuttal 220 to 270.
- Suits: reacting to news about a show or book, answering a question someone asked the timeline, disagreeing with a take.
- Abstracted from: posts 20, 21, 22 (label), 13 (answer), 23 (rebuttal), 24 (self-quote).

### T7. Claim plus image, then self-replies

- Slots, main post: [one line that claims or labels: "here are all the…", "i can't believe…", "so i made…"] + [one to three images that hold the list, the method or the proof].
- Slots, replies to yourself, added as the post travels: [an extra item or joke] → [credit and source link] → [an update: "ok … so i built it", "UPDATE:"] → [optional plug, last and late].
- Shape: main line of 80 to 100 characters. The images do the long work.
- Suits: recommendations and lists, a better way of doing something, a thing you made, a situation still unfolding.
- Abstracted from: posts 14, 16 and 28, with the update pattern from posts 10 and 7.

### T8. Explainer: thread or long post

- Thread slots: [post 1: why I am writing this, often as a quote of the question, plus what the reader will understand by the end, plus 🧵] → [posts 2 to n: one claim each, two to four sentences, with its own evidence image] → [a post that answers the opening question directly] → [last post: a practical pointer].
- Long-post slots: [first 280 characters: a label or thesis, what I did or think, and the key numbers, complete in itself] → [dash or numbered items, one line or one short paragraph each] → [a one-line lead-in to the second part, such as "A bit more on the process:"] → [a closing reflection or a single sign-off line].
- Shape: the thread ran to 17 posts written in advance and posted together. Long posts ran from about 1,500 to 3,400 characters. No headings, no bold, no numbering of thread posts, no recap, no request to follow.
- Choosing between them: a thread needs no subscription and gives each step its own image. A long post needs a paid account and keeps one set of counters.
- Suits: how-tos with steps, history or background behind an opinion, a ranked list with reasons, a build log.
- Abstracted from: post 11 (thread); posts 31, 32, 33 and 15 (long posts).

## Not verified

**Format facts I could not confirm**

- The maximum number of posts in a thread.
- How X crops two, three or four images, and how a post with five to twenty items looks in the timeline. X publishes no geometry and I could not load the timeline.
- Whether the 20-item media limit applies to free accounts. Only secondary reports say so.
- The video length a free account gets today. The help centre says 140 seconds; the API documentation says 20 minutes and says it matches the app. I could not test an upload.
- The exact "Show more" rule. The 280-character cut is supported by a 2023 official post and by what I observed, but no current help page states it, and I did not test whether many line breaks cause an earlier cut.
- A length limit for Articles, and the cover image size.
- GIF size limits in the apps (5 MB mobile, 15 MB web). They sit in a collapsed FAQ on the help page that I could not open; two secondary sites report them.
- Whether a poll can carry media.
- X's card documentation for link preview images. I read only a secondary summary.
- Whether link posts are down-ranked in practice. X staff say no, with statements from April 2025 to July 2026. Third-party data from 2025 says link posts performed far worse; 2026 data says they do not. I read the Musk and Bier posts of 28 and 29 July 2026 only through PPC Land, and the Musk post of 17 October 2025 only as a paraphrase.
- I did not check business.x.com for separate hashtag or creative guidance.

**Access limits**

- `agent-browser` received HTTP 403 from x.com, so I have no screenshots and never saw posts as they render in a feed. Everything about display comes from help pages or from page text.
- For 7 of the 34 posts (3, 6, 9, 12, 24, 30, 34) I have only likes and reply counts, because the embed endpoint does not return views, reposts or bookmarks. For posts 19 and 23 I have no bookmark count, and post 15's counters come from a search excerpt of its page.
- The logged-out page shows the author's follow-ups and a handful of top replies only. I could not read full reply sections, so "the author added nothing further" is not established for any post.
- Some page reads may be cached snapshots. Post 28's page counters were lower than the embed endpoint's on the same day.
- I viewed only six images, through an image-description tool (posts 14, 16, 25, 26, 27, 28). Other media is described by type and dimensions only, and marked "not viewed".
- 8 of the 198 post IDs I requested came back as unavailable or deleted.
- BuzzFeed and HuffPost blocked some roundup pages, so several weekly roundups I located were not scanned.

**Limits of the evidence**

- The sample is editor-selected and skews to humour, family and fandom. It under-represents how-to, hobby and recommendation posts by ordinary accounts, which is exactly the area where I found the fewest strong examples. Counts in section 3 describe this sample, not X as a whole.
- Blue status: 20 of 82 strong posts were from paying accounts, so most were written under the 280-character, no-edit conditions. I did not measure whether paying changes reach.
- The alt-text finding (none on 95 items) may reflect the endpoint, not the authors.
- Posts 31 to 33 are by famous accounts with millions of followers. Their numbers say little about what the same text would do for an ordinary account.
- Posts 11, 19 and 23 were less than a day old when read; their counters were still rising.
- I studied English-language posts only. A few Portuguese, Spanish, Arabic and Japanese posts appeared in the roundups and are not analysed.
- Long-post and thread conventions rest on few examples: four long posts and four threads.
