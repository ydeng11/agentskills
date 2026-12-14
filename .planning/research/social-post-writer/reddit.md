# Reddit: research notes for the social-post-writer reference

Observed on 2026-12-12 from an orb, without signing in to Reddit.

## How to read these notes

Every item carries one of three access labels.

- **[D] read directly on Reddit.** A `www.reddit.com` HTML page (a subreddit's top-of-year listing or a single post page) fetched in the logged-out view with a page-reading tool on 2026-12-12. The tool may serve a copy cached up to a few days earlier. Scores and comment counts marked [D] are the rounded figures Reddit displayed (for example "34K").
- **[A] read through the Arctic Shift archive** (`https://arctic-shift.photon-reddit.com/api/`). Arctic Shift stores each post when it is created and refreshes it once, one to ten days later. Its scores and comment counts are therefore early snapshots and are lower than what Reddit shows today. Its body text is the first capture, so later "Edit:" lines are missing.
- **[S] quoted by a secondary source.** The URL of that source is given.

What was blocked from this machine: `curl` to `www.reddit.com/*.json` and `old.reddit.com` returned HTTP 403 in two separate orbs, and a headless browser got "You've been blocked by network security. To continue, log in". I did not sign in or work around either. The page-reading tool worked on some Reddit pages and failed on others (noted per item).

Verbatim quotes keep the poster's spelling and grammar. Nothing in quotation marks is a paraphrase.

## 1. Format facts

"Kind" is one of: **hard** (site-wide limit or behaviour enforced by Reddit), **subreddit** (set by each community's moderators), **convention** (habit or etiquette, not enforced by software).

### Titles

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Maximum length | 300 characters | hard | `POST /api/submit` parameter `title`: "title of the submission. up to 300 characters long", https://www.reddit.com/dev/api/ | Yes (API docs). The Help Center articles I read do not state the number. |
| Editing | The title cannot be changed after posting. "you can only edit a post's content and not its title" | hard | https://support.reddithelp.com/hc/en-us/articles/205191195-Can-I-edit-my-posts-and-comments (updated 2026-10-05) | Yes |
| Per-community title rules | Moderators can set a minimum and maximum title length, strings a title must contain, and strings it must not contain (`title_text_min_length`, `title_text_max_length`, `title_required_strings`, `title_blacklisted_strings`) | subreddit | `GET /api/v1/{subreddit}/post_requirements`, https://www.reddit.com/dev/api/ | Yes |
| Required prefixes seen | r/tifu "All titles must start with TIFU"; r/changemyview titles must "include "CMV:" at the beginning"; r/explainlikeimfive "Posts must begin with "ELI5:""; r/LifeProTips "Posts must begin with "LPT" or "LPT Request”" | subreddit | tifu, changemyview, explainlikeimfive sidebars [D]; LifeProTips rules [A], captured 2025-01-23 | Subreddit rules |
| Question-only titles | r/AskReddit: "All questions must be clear, written in English, and conclude with a question mark"; r/explainlikeimfive: "Questions must be clear from the post title. If you need to explain it in the text body, you probably need to rephrase." | subreddit | AskReddit rules [A], captured 2025-01-20; explainlikeimfive sidebar [D] | Subreddit rules |
| Auto-tagging from the title | A title containing "spoiler" or "spoilers" is tagged as a spoiler automatically; "no spoiler(s)" is not. The article says the NSFW tag behaves the same way. | hard | https://support.reddithelp.com/hc/en-us/articles/360043035132-What-are-spoiler-tags | Yes |
| Title etiquette | "Keep your submission titles factual and opinion free", do not "Write titles in ALL CAPS", do not "Editorialize or sensationalize your submission title", do not hint at asking for votes | convention | Reddiquette, https://support.reddithelp.com/hc/en-us/articles/205926439-Reddiquette (updated 2026-10-05). It describes itself as "an informal expression of the values of many Reddit users, as written by users themselves". | Hosted by Reddit, not enforced |

### Body

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Maximum length | 40,000 characters; 80,000 for Reddit Premium members: "80,000 characters in post body (up from 40,000 for non-premium users)" | hard | Changelog of 2025-11-04, https://support.reddithelp.com/hc/en-us/articles/42961314311700-Changelog-November-4-2025 (read as a search excerpt, not the full page) | Yes |
| Is a body allowed or required? | Per community: `body_restriction_policy` is "required", "notAllowed" or "none". r/AskReddit: "No text in the text box". r/tifu: "at least 750 characters in the body". r/changemyview: "500+ human-generated characters required". | subreddit | https://www.reddit.com/dev/api/ ; AskReddit rules [A]; tifu and changemyview sidebars [D] | Yes / subreddit rules |
| Body text on media and link posts | Since March 2025 the desktop post flow lets posters "add text to image, video, and link posts". 10 of the 11 media posts in section 2 carry body text. | hard (feature) | https://support.reddithelp.com/hc/en-us/articles/35947498837012-Changelog-March-25-2025 | Yes |
| Comment length | 10,000 characters | reported | https://postinstantly.com/limits/reddit-limits (cites Reddit's archived open-source code) [S] | No. Not confirmed from a current Reddit page. |

### Markdown and formatting

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Syntax supported | Reddit-flavoured Markdown: `*italic*`, `**bold**`, `~~strikethrough~~`, `>!spoiler!<`, `^superscript`, `` `code` ``, fenced or indented code blocks, `[text](url)`, `#` headings (six levels), `-`/`*` and `1.` lists, `>` blockquotes, pipe tables, `---` rules. `r/name` and `u/name` and bare URLs link automatically. | hard | Formatting Guide, https://support.reddithelp.com/hc/en-us/articles/360043033952-Formatting-Guide | Yes |
| Paragraphs | A paragraph break needs a blank line. A single line break is not displayed. A hard line break is two trailing spaces (or a backslash, new Reddit only). Extra blank lines add no space. | hard | Same guide | Yes |
| Where Markdown works | "Markdown is only available on reddit.com and old.reddit.com." The mobile app is moving "entirely to our rich text composer"; there "standard markdown syntax will no longer automatically convert". "Markdown will remain as is on desktop". | hard | https://support.reddithelp.com/hc/en-us/articles/205191185-How-do-I-format-my-comment-or-post (updated 2026-05-20) | Yes |
| Rich text editor | Offers "bold, italics, strikethrough, heading, spoiler, and hyperlink". The 2025-11-04 changelog brought bold, italics, links, strikethrough and headings to posts on iOS, Android and mobile web. | hard | Same article; Changelog of 2025-11-04 | Yes |
| Old Reddit compatibility | Use `1.` not `1)` for numbered lists, two spaces for line breaks, indented code blocks, quotes for link titles | convention | Formatting Guide, "Reddit Markdown compatibility recommendations" | Yes |
| Markdown characters count toward the limit | Reported: the length check runs on the raw Markdown | reported | https://postinstantly.com/limits/reddit-limits [S] | No |

Consequence for a writing agent: deliver the body as plain paragraphs separated by blank lines. Markdown syntax pasted into the mobile app will show as literal symbols. In the sample in section 2, formatting was almost never used anyway (see section 3).

### Post types, galleries, video, polls

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Post types | Text, Image, Video, Link, Poll, AMA. "Not all communities allow all options". An older version of the same article names the web choices "Post", "Images & Video", "Link", "Poll" and says a greyed-out icon "means the community doesn’t allow that type of post". | hard, gated per subreddit | https://support.reddithelp.com/hc/en-us/articles/360060422572-How-do-I-post-and-comment-on-Reddit (updated 2026-10-05) | Yes |
| Communities that refuse a type | r/books: "No memes, image-macros, image-only, or video-only posts. You may make a self-post and include with it an image or video". r/movies: "No Image Posts & Memes ... Make a text post". r/CasualConversation, r/tifu, r/changemyview, r/LifeProTips samples were all text posts. | subreddit | books and movies rules [A], captured 2025-01 | Subreddit rules |
| Gallery size | "up to 20 images or gifs in a single post"; each can have "an optional caption (up to 180 characters) or URL"; "Image Galleries must be turned on by community moderators" | hard, gated per subreddit | https://redditinc.com/news/introducing-reddit-image-galleries (2020-07-15) | Yes, but from 2020. I found no current Help Center page restating the numbers. |
| Galleries in practice | The 6 gallery posts in section 2 have 2, 2, 3, 3, 4 and 7 images. None of the 6 used per-image captions; the explanation went into the body text. | observation | Arctic Shift `gallery_data` [A] | n/a |
| Video length | 15 minutes; 30 minutes with Premium ("Video upload length of 30 minutes (up from 15 for non-premium users)") | hard | Changelog of 2025-11-04 | Yes |
| Video and image file size | 1 GB video, 20 MB image | reported | https://postinstantly.com/limits/reddit-limits [S] | No |
| Polls | Poll creation was "temporarily" removed on desktop in March 2025 while iOS and Android were unaffected. The current posting article lists Poll only in its iOS/Android list. Option count and duration limits: not confirmed. | hard (feature) | Changelog of 2025-03-25; posting article above | Yes for the pause; limits unconfirmed |

### Flair and tags

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Post flair | A label chosen from the community's list when posting. Moderators can make it mandatory (`is_flair_required`: "If True, flair must be set at submission time"). Flair text is at most 64 characters. | subreddit | https://www.reddit.com/dev/api/ (post_requirements, flairtemplate_v2) | Yes |
| Flair in practice | 23 of the 31 posts in section 2 had flair in the archive capture. Flair can also be set by moderators or bots after posting (r/changemyview "Delta(s) from OP"; r/NoStupidQuestions "Removed: Megathread"). r/tifu uses "S", "M", "L"; that these mean short, medium, long is my inference from post lengths, not something I read in a rule. | observation | [A], [D] | n/a |
| Spoiler tag | Set by the poster or moderators. The post is labelled SPOILER, "Its thumbnail is blurred", "Its preview is hidden and requires a click to reveal". Inline spoilers use `>!text!<`. | hard | Spoiler tags article above; Formatting Guide | Yes |
| NSFW tag | For "mature content that’s only for people over 18" | hard; several subs also require it by rule (tifu 1D, knitting 5, Pottery, LifeProTips) | Posting article above; subreddit rules | Yes |
| AI Info tag | A poster can disclose that an image or video was made or edited with AI; Reddit can also add the tag itself. "The initial experience covers images and videos. It doesn’t identify AI use in the text of a post or comment." | hard (feature) | https://support.reddithelp.com/hc/en-us/articles/54521110412692-What-is-the-AI-Info-label (updated 2026-11-17) | Yes |
| Content-warning flair | r/TrueOffMyChest flairs such as "CONTENT WARNING: GRIEF"; r/knitting asks for "trigger warnings in post title or comment when discussing loss and trauma" | subreddit | TrueOffMyChest posts [A]; knitting sidebar [D] | Subreddit rules |

### Links

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Link rules per community | Moderators can whitelist or blacklist domains (`domain_whitelist`, `domain_blacklist`) | subreddit | https://www.reddit.com/dev/api/ | Yes |
| Examples | r/knitting: "All posts and comments with short links or Amazon affiliate links are blocked. You may not link directly to your own Instagram, website, etc." r/Pottery: no "watermarks on photos, & linking to photos or videos on your social media. Upload your photos directly to Reddit." r/woodworking: "Links to your own social media (tiktok, instagram, youtube etc) are not permitted within threads." r/BuyItForLife has a rule titled "Affiliate links or free/discounted product". | subreddit | knitting sidebar [D]; Pottery, woodworking, BuyItForLife rules [A], captured 2025-01 | Subreddit rules |
| Link etiquette | Do not "Use link shorteners"; "Look for the original source of content, and submit that" | convention | Reddiquette | Hosted by Reddit |

### Editing

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| What can be edited | Body text of text posts and comments. Never the title. | hard | Can-I-edit article above | Yes |
| Edit marker | "an asterisk will appear next to it" (Help Center). Reddiquette says the marker appears "after three minutes". | hard | Can-I-edit article; Reddiquette | Yes / hosted |
| Body of an image post | Observed to be editable: the live body of an r/BuyItForLife image post has an "EDIT:" line and a link that the first archive capture lacks. The Help Center article itself only says "text posts and comments". | observation | Post 21 in section 2, [D] versus [A] | Not stated officially |
| Edit etiquette | "State your reason for any editing of posts ... a simple "Edit: spelling" will help explain." | convention | Reddiquette | Hosted by Reddit |

### Crossposting

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Name | The Help Center now calls it "reposting (fka crossposting)" | hard | https://support.reddithelp.com/hc/en-us/articles/4835584113684-What-is-Crossposting | Yes |
| Behaviour | The repost shows "a preview of the original post or comment, along with the username, community, and upvote score". The title can be edited and flair added. | hard | Same | Yes |
| Limits | "Not all communities allow sharing content that's been previously posted in a different community"; such communities are greyed out. "Reposting content randomly in various, unrelated communities can be seen as spammy behavior". | subreddit / convention | Same | Yes |

### Karma, account age and other gates

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Gates | A community can block posting by account age, karma, or lack of a verified email. "Specific karma and account age thresholds used by communities aren’t disclosed at this time to deter potential misuse." | subreddit | https://support.reddithelp.com/hc/en-us/articles/35317229808660-Post-Check-Poster-Eligibility-Guide | Yes |
| How a user finds out | The "Poster Eligibility Guide" appears on "Create a post" and lists which criteria the account meets. "Post Check" flags likely community-rule conflicts in a draft but "won’t prohibit a user from posting". | hard (feature) | Same | Yes |
| Throwaway accounts | r/changemyview: "Posts by throwaway accounts must be approved through modmail." | subreddit | changemyview sidebar [D] | Subreddit rule |
| Human verification | An account showing automated activity may be asked to verify with a passkey; unverified accounts are "labeled as an app and may be restricted from posting and commenting" | hard | https://support.reddithelp.com/hc/en-us/articles/50051922501268-How-to-verify-you-re-human-when-asked-by-Reddit (updated 2026-06-29) | Yes |

### Self-promotion

Your expectation is confirmed: it is restricted at both levels, and more tightly by subreddits than by the site.

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Site-wide spam rule | "Do not use Reddit for repeated or unsolicited mass engagement." To avoid being labelled a spammer: "Post authentic content into communities where you have a personal interest." If contributions "consist primarily of links to a business that you run, own, or otherwise benefit from, please be thoughtful about the frequency of posting". | hard | https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam (updated 2026-10-30) | Yes |
| Site guidance | "It's perfectly fine to be a redditor with a website, it's not okay to be a website with a reddit account." Rule of thumb: "10% or less of your posting and conversation should link to your own content". | convention | https://www.reddit.com/wiki/selfpromotion | Reddit-hosted wiki; I could not confirm when it was last revised |
| Reddiquette | "Feel free to post links to your own content (within reason)"; "A widely used rule of thumb is the 9:1 ratio" | convention | Reddiquette | Hosted by Reddit |
| Subreddit rules | Of the 16 subreddits whose rules I read, 13 have a rule that names promotion, advertising, solicitation or spam (CasualConversation, tifu, changemyview, knitting, AskReddit, books, movies, BuyItForLife, Pottery, woodworking, personalfinance, LifeProTips, NoStupidQuestions). I found no such wording for explainlikeimfive and television; TrueOffMyChest's only match is "No financial transactions". | subreddit | Sidebars [D] for the first four; Arctic Shift rules [A], captured 2025-01 to 2025-02, for the rest | Subreddit rules |
| How far it reaches | r/tifu: "Even if not mentioned within the text of the post, alluding to links on your profile is not allowed." r/personalfinance: no "Promotion of web content, products, services, companies, or anything else owned by you ... even if not monetized". r/LifeProTips: "Do not post tips that are advertisements or recommendations of products or services." r/knitting: "We're a community, not a bulletin board or marketplace." r/woodworking: people with videos or shops "must engage with this community beyond your posts". | subreddit | Same | Subreddit rules |
| A claim I could not confirm | r/movies' rule text says "The site-wide definition of spam is when a user has more than 20% of their submissions coming from one source." I did not find a 20% figure in any current Reddit policy page. | subreddit claim | movies rules [A], captured 2025-01-21 | No |

### AI-written posts

| Fact | Value | Kind | Source | Official? |
|---|---|---|---|---|
| Site-wide policy | "Content created or modified using generative AI technologies is generally allowed on Reddit – subject to each community's specific rules and the Reddit Rules." The policy prohibits AI content "that deliberately misleads others about real-life events or the actions of real-life individuals, or that presents itself as human-generated", and asks posters to "be transparent and include a tag (or other form of indication)". | hard | https://support.reddithelp.com/hc/en-us/articles/41180423371156-Manipulated-Content-and-Misleading-Behavior (updated 2026-10-30; read as a search excerpt) | Yes |
| Spam policy | Lists "Using tools (e.g., bots, generative AI tools) that may break Reddit or facilitate the proliferation of spam" | hard | Spam article above | Yes |
| Subreddit rules read directly | r/CasualConversation rule 8: "Be Real: No AI and no solicitations like ads, fundraisers, promos, spam, surveys. etc." r/changemyview: "500+ human-generated characters required", comments "must contain human-generated content", and a separate rule titled "AI-Generated Content" (its text was cut off in my read). r/explainlikeimfive rule 3 for comments: "No Bots/AI." | subreddit | Sidebars [D] | Subreddit rules |
| Subreddit rules from the archive | r/AskReddit "No spam, machine generated content or karma farming"; r/movies "AI Generated Garbage: If you're using AI and trying to pretend it's a real user - you'll be banned."; r/NoStupidQuestions top-level comments "must contain a genuine human-written attempt at an answer"; r/woodworking lists "AI content (instant ban)" among unwanted posts; r/personalfinance lists "Bots or AI-generated content" under unhelpful content | subreddit | Arctic Shift rules [A], captured 2025-01 | Subreddit rules, almost two years old |
| How common | 132 of the 250 most popular subreddits (52.8%) had a written rule prohibiting AI posts or comments on 2026-09-24; 9 required disclosure. The same source quotes r/travel as banning text that AI "rewrote or proofread" and r/LifeProTips as removing posts that "appear to be generated or altered by AI". | reported | https://www.redditapis.com/blogs/subreddit-ai-rule-index-2026 [S] | No (a vendor's count of rule texts) |
| How common, second count | 90 of 562 subreddits restricted AI content and 52 banned AI-written text, in rules archived January to February 2025. The article cites a CHI 2025 study (arXiv 2410.11698) finding such rules "more than doubled" in a year; I did not read the paper. | reported | https://www.growreddit.com/blog/subreddits-that-ban-ai-generated-posts [S] | No |

Consequence for this skill: a post drafted or polished by the agent is "AI-assisted" under the wording several large communities use. The reference should make the agent check the target subreddit's AI rule and tell the author what it says before drafting, because the author, not the agent, carries the ban risk.

### How to read a subreddit before posting

1. **Rules.** `GET /r/{subreddit}/about/rules` is a documented endpoint (https://www.reddit.com/dev/api/). `https://www.reddit.com/r/<subreddit>/about/rules.json` without authentication returned HTTP 403 from both orbs I ran in, so I could not confirm that it works unauthenticated. On the site the rules are "on the right-hand sidebar"; in the app under "See more" then the "About" tab (posting article above).
2. **Posting requirements.** `GET /api/v1/{subreddit}/post_requirements` returns the machine-enforced ones: flair required, title length, required and banned title strings, body policy, domain lists. It needs the OAuth `submit` scope; I could not call it.
3. **Submit text, sidebar, wiki.** `GET /r/{subreddit}/api/submit_text`, `GET /r/{subreddit}/sidebar`, `GET /r/{subreddit}/wiki/{page}`. Sidebar rules are character-limited summaries. r/explainlikeimfive says so itself: "Here is a link to the detailed rules which are not character constrained. The above rules are a summary." r/changemyview, r/tifu, r/books and r/movies also point to wiki pages for the full rule.
4. **What worked without an account from this machine.** Reading `https://www.reddit.com/r/<subreddit>/top/?t=year` as a web page returned the sidebar rules for 5 of 7 subreddits tried (CasualConversation, tifu, changemyview, knitting, explainlikeimfive; LifeProTips returned a "Prove your humanity" page and BuyItForLife an empty page). Arctic Shift `GET /api/subreddits/rules?subreddits=a,b,c` returned rules for all 14 subreddits asked, but every capture was dated 2025-01-20 to 2025-02-03.
5. **Rules drift, so read the live ones.** r/changemyview Rule E said "within 3 hours" in the January 2025 capture [A] and "within 2 hours" on the live sidebar [D]. r/knitting's January 2025 rule required "a follow-up comment" with yarn and pattern details [A]; the live rule accepts them "in the post or in the comments" [D].
6. **Then read the top posts.** Rules give the floor; the top-of-year listing shows the form that the community rewards (title shape, typical length, whether a body exists at all, flair in use, what the poster does in the comments). Section 3 lists what to look for.

## 2. Real posts

31 posts from 16 subreddits, posted between 2025-06-16 and 2026-12-11, all observed on 2026-12-12.

- **15 read directly on Reddit, at least in part** (posts 1 to 6, 8, 9, 11, 21, 25 to 28, 31). For each I say which parts were read directly.
- **16 read only through Arctic Shift** (posts 7, 10, 12 to 20, 22 to 24, 29, 30).
- **0 taken from secondary sources.**

Conventions used below:

- "Reddit showed" means the rounded figure on the Reddit page [D]. "Archive" means the Arctic Shift snapshot [A] with its capture date; it understates the final score. Where both exist, the gap shows how much: post 1 is 24,426 in the archive and 34K on Reddit.
- Post dates are UTC, from the archive's `created_utc`.
- Body lengths are characters of the archived body. Opening sentences are verbatim, typos included.
- Archive record for any post: `https://arctic-shift.photon-reddit.com/api/posts/ids?ids=<id>`, where `<id>` is the code after `/comments/` in the URL.
- No post was marked removed in the archive. For the 16 archive-only posts I could not confirm that they are still up today.
- Images were fetched from Reddit's own image hosts (`i.redd.it`, `preview.redd.it`) using the URLs in the archive record. For galleries I looked at the first image only.
- I cannot tell which posts are true stories or which were written with AI help. Scores show what the community rewarded, not that a post is authentic.

### Personal story

**1. r/CasualConversation, dad's text**
- URL: https://www.reddit.com/r/CasualConversation/comments/1w7oflj/my_dad_sent_the_worst_text_ever_and_weve_been/
- Posted 2026-09-05. Text post. Flair: "Life Stories".
- Access: [D] title, flair, full body, score in the subreddit's top-of-year listing. [A] for date and lengths.
- Score: Reddit showed 34K upvotes, 749 comments. Archive 24,426 / 525 on 2026-09-06.
- Title: "My dad sent the worst text ever and we've been absolutely crying laughing over it"
- Opening: "So my mom had to get her hip replaced and she has the surgery yesterday. I live very far so my dad was updating me throughout."
- Rest: 745 characters in 5 short paragraphs. Setup, the two-word text ("she passed."), the brother's clarifying text quoted in full, a one-line reaction, then the poster's own joke as the last line. No TL;DR, no question, no edit line. One typo was silently fixed after posting.
- Media: none.
- Rule that shaped it: rule 5 "Stay Positive" and rule 3 "Stay Casual: Relationship, medical, and legal help/drama is too serious". A hospital story is acceptable here only because it is told as a joke with a happy outcome.
- Why it works: the title promises a laugh without giving the joke away, and the body gets to the punchline in about 150 words using the family's actual texts.

**2. r/CasualConversation, coffee for my wife**
- URL: https://www.reddit.com/r/CasualConversation/comments/1qv47ay/i_made_my_wife_cry_yesterday/
- Posted 2026-02-03. Text post. Flair: "Life Stories".
- Access: [D] title, flair, full body with edit, score. [A] for date and lengths.
- Score: Reddit showed 26K / 490. Archive 18,921 / 341 on 2026-02-05.
- Title: "I made my wife cry yesterday..."
- Opening: "I was sitting around and randomly thought "ya know I should send my wife flowers" while she's at work. Apparently I have not purchased flowers in a long time, as that shit was EXSPENSIVE."
- Rest: 1,904 characters in 6 paragraphs, chronological. Ends with "TLDR:" in one sentence. The live post adds an "Edit -" paragraph thanking readers after the post took off.
- Media: none.
- Rule that shaped it: rule 5 "Stay Positive". The title sounds negative; the body reverses it within the first paragraph.
- Why it works: a misleading-but-honest title creates the reason to click, and small specifics (the delivery photo, the daughter's name on the cup, 50 donut holes) make it believable.

**3. r/CasualConversation, day trip to the Grand Canyon**
- URL: https://www.reddit.com/r/CasualConversation/comments/1qddr0i/my_british_friend_thought_he_could_do_a_day_trip/
- Posted 2026-01-15. Text post. No flair in the archive or the listing.
- Access: [D] title, full body with edit, score. [A] for date and lengths.
- Score: Reddit showed 20K / 2.9K. Archive 17,158 / 2,463 on 2026-01-16.
- Title: "My British friend thought he could do a "day trip" to the Grand Canyon from LA, and his reaction to the map was priceless."
- Opening: "So, I have a buddy flying in from the UK next month. He’s never been to the States before, so he’s super excited."
- Rest: 932 characters in 7 one-to-three-sentence paragraphs with quoted dialogue. The last paragraph is labelled "Question:" and asks readers for their own version of the story. The live post adds an "Edit:" reporting the friend's reaction to the thread.
- Media: none.
- Rule that shaped it: rule 2 "Encourage Conversation: No simple questions with specific answers". The closing question is open-ended and anyone can answer it from experience.
- Why it works: the anecdote is a prompt. It drew about 14 comments per 100 upvotes, against 1 to 2 for posts 1 and 2, which do not ask anything.

**4. r/tifu, Natalie Portman**
- URL: https://www.reddit.com/r/tifu/comments/1ssj777/tifu_by_saying_to_natalie_portman_that_she_looks/
- Posted 2026-04-22. Text post. Flair: "S".
- Access: [D] title, flair, opening and TL;DR in the top-of-year listing. [A] for full body and score.
- Score: archive 23,365 / 1,990 on 2026-04-23.
- Title: "TIFU by saying to Natalie Portman that she looks a lot like Natalie Portman"
- Opening: "I am now at the Van Gogh Museum in Amsterdam and Ijust looked at a woman with a young daughter dressed in dark gray."
- Rest: 781 characters in 4 paragraphs, written minutes after the event by a non-native English speaker and left unpolished. Ends: "TL;DR:  I wanted to say something nice to a stranger and I managed to distress a famous woman enjoying peacefully her day with her daughter."
- Media: none.
- Rule that shaped it: rule 1, "All titles must start with TIFU", "at least 750 characters in the body", "a TL;DR at the end". The body clears the 750 floor by 31 characters.
- Why it works: the title is the whole joke, and the body only has to confirm it. The poster replied once in the comments to own a word-choice mistake ("Sorry yes feeble! I am Italian") [A].

**5. r/tifu, the nap**
- URL: https://www.reddit.com/r/tifu/comments/1vu4oua/tifu_by_taking_a_nap_so_hard_i_showed_up_to_work/
- Posted 2026-08-21. Text post. Flair: "S".
- Access: [D] title, flair, opening. [A] for full body and score.
- Score: archive 10,224 / 621 on 2026-08-22.
- Title: "TIFU by taking a nap so hard I showed up to work 9½ hours early"
- Opening: "Y’all, gonna get a kick out of this,  I just had the most disorienting nap of my LIFE. 😭😂"
- Rest: 1,540 characters in 13 very short paragraphs, most of one or two sentences, with emoji at the ends of lines and capitals for stress. TL;DR retells the whole story in one long sentence.
- Media: none.
- Rule that shaped it: rule 1 (prefix, 750 characters, TL;DR) and rule 5 "Must be actual fuckups".
- Why it works: harmless, universally recognisable, and the number in the title (9½ hours) makes the mistake concrete. This is the only post of the 31 that uses emoji heavily.

**6. r/tifu, AI wallpaper**
- URL: https://www.reddit.com/r/tifu/comments/1wnf1c6/tifu_by_getting_ai_generated_wallpaper_installed/
- Posted 2026-09-22. Text post. Flair: "S".
- Access: [D] title, flair, opening. [A] for full body and score.
- Score: archive 4,702 / 265 on 2026-09-24.
- Title: "TIFU by getting AI generated wallpaper installed in my bedroom"
- Opening: "I bought mural wallpaper from Etsy (~$500USD). Didn’t notice anything suspicious in the product photos."
- Rest: 972 characters in 6 paragraphs. Costs are given in figures. Ends on resignation, then "TL;DR Paid $750 to have AI slop permanently glued to my wall".
- Media: none (r/tifu posts in the sample are text only).
- Rule that shaped it: rule 1 and rule 3 "Must be your fault". The poster says the contractor is not to blame.
- Why it works: a dry, eleven-word TL;DR that is funnier than the story, and a topic (AI slop) the audience already has feelings about.

**7. r/TrueOffMyChest, sister-in-law**
- URL: https://www.reddit.com/r/TrueOffMyChest/comments/1qdkby7/i_hate_my_sil_with_all_my_being_and_now_she_went/
- Posted 2026-01-15. Text post. No flair.
- Access: [A] only.
- Score: archive 4,536 / 745 on 2026-01-17.
- Title: "I hate my SIL with all my being and now she went and saved my son"
- Opening: "My SIL who is married to my brother is one of the most obnoxious people I have ever met. She is haughty, arrogant and totally full of herself."
- Rest: 1,211 characters in 2 dense paragraphs: the grievance, then the rescue. Last line: "I am ashamed of my feelings towards her." No TL;DR, no question, no request for advice.
- Media: none.
- Rule that shaped it: "Posts must be personal and in "off my chest" style ... no soapboxing or hot takes/unpopular opinions" [A, captured 2025-02-03].
- Why it works: an unflattering admission with a reversal already in the title. The same story would break r/CasualConversation's "Stay Positive" and "Stay Calm" rules.

### Opinion or discussion starter

**8. r/changemyview, hidden post history**
- URL: https://www.reddit.com/r/changemyview/comments/1upujvl/cmv_allowing_redditors_to_hide_their_post_and/
- Posted 2026-07-07. Text post. Flair: "Delta(s) from OP" (applied after the poster awarded a delta).
- Access: [D] title, flair, score in the top-of-year listing. [A] for body.
- Score: Reddit showed 3.3K / 1.3K. Archive 2,675 / 1,181 on 2026-07-09.
- Title: "CMV: Allowing Redditors to hide their post and comment history degrades the quality of the platform."
- Opening: "Pretty straight forward. By allowing Redditors to make their comment history private, it further erodes trust and good-faith on the platform."
- Rest: 878 characters in 3 paragraphs: the claim and its reason, a rebuttal of the obvious counter-argument (anonymity), then a conceded caveat about what moderators can see. No sign-off. The poster wrote 13 replies in the thread [A].
- Media: none.
- Rule that shaped it: Rule A (500+ characters of reasoning), Rule C (title "must adequately sum up your view and include "CMV:" at the beginning"), Rule E (reply within 2 hours or the post is removed).
- Why it works: one falsifiable claim, non-partisan, about something every reader has first-hand experience of. Most other top CMV posts of the year were US politics.

**9. r/books, Atlas Shrugged**
- URL: https://www.reddit.com/r/books/comments/1xuuk72/i_just_finished_atlas_shrugged_and_i_hated_it/
- Posted 2026-11-13. Text post. No flair.
- Access: [D] title and body in the subreddit listing. [A] for score.
- Score: archive 4,201 / 1,592 on 2026-11-20.
- Title: "I just finished Atlas Shrugged. And I hated it."
- Opening: "I'm a book slogger. I'll battle through something I start till I finish it."
- Rest: 1,267 characters in 4 paragraphs: who I am as a reader, the complaint, the fairest defence of the book, why that defence fails. Ends on a general statement about good literature. No question. The poster commented 3 times [A].
- Media: none.
- Rule that shaped it: rule 1 "Discussion is the Goal" and the ban on image-only posts.
- Why it works: a nine-word title with a clear verdict on a book most of the audience has an opinion about, and a body that argues against itself before concluding. 38 comments per 100 upvotes.

**10. r/books, The Giver**
- URL: https://www.reddit.com/r/books/comments/1ldq7s4/so_i_was_never_assigned_the_giver_in_school_so_i/
- Posted 2025-06-17. Text post, spoiler-tagged. No flair.
- Access: [A] only.
- Score: archive 6,844 / 514 on 2025-06-19.
- Title: "So I was never assigned The Giver in school, so I just read it as an adult... an adult with a newborn and a toddler. NO ONE WARNED ME."
- Opening: "The title is a bit dramatic because of course no one could have warned me.  But this is the SADDEST thing I have ever read, at least at this point in my life."
- Rest: 1,058 characters in 2 paragraphs. Plot details are wrapped in inline spoiler syntax (`>!...!<`). Ends inside a spoiler block on the scene that upset the poster most. No question.
- Media: none.
- Rule that shaped it: "Unmarked spoilers".
- Why it works: it is a reaction tied to the poster's own life (new parent), which gives others a reason to share when and how they read the same book. The first sentence walks back the title's exaggeration.

**11. r/books, Matthew Perry memoir**
- URL: https://www.reddit.com/r/books/comments/1y0cz3f/matthew_perry_memoir_a_hateread_by_a_selfish_jerk/
- Posted 2026-11-19. Text post. No flair.
- Access: [D] title and most of the body in the subreddit listing (the tool elided parts). [A] for full body and score.
- Score: archive 3,452 / 1,429 on 2026-11-26.
- Title: "Matthew Perry Memoir: a hate-read by a selfish jerk"
- Opening: "I watched the documentary on Netflix about Matthew Perry and suffice to say, I had very mixed feelings about it. Some commented under my post and said to read his memoir, so I did."
- Rest: 4,289 characters in 17 paragraphs, the longest body in the sample. Complaints about the writing, then the content, then a verdict. Capitals for stress. Ends with three parallel "If you're..." sentences telling different readers what to expect.
- Media: none.
- Rule that shaped it: "Discussion is the Goal"; "Low Quality Book List" and the recommendation-request ban push posters toward single-book write-ups like this.
- Why it works: a strong, personal verdict on a well-known book, with a closing that tells each kind of reader whether to bother. 41 comments per 100 upvotes.

**12. r/television, The Sopranos**
- URL: https://www.reddit.com/r/television/comments/1xutruv/the_sopranos_figured_out_something_about_tv/
- Posted 2026-11-13. Text post. No flair.
- Access: [A] only.
- Score: archive 3,219 / 450 on 2026-11-14.
- Title: "The Sopranos figured out something about TV nobody else has topped: the bad guy never gets a redemption arc, he just gets tired"
- Opening: "Tony goes to therapy, he talks about the ducks, he tries to be a better father. None of it changes anything."
- Rest: 395 characters, one paragraph, no first person. Last sentence is a question asking which other show managed the same thing.
- Media: none.
- Rule that shaped it: "No bad titles" (titles "should indicate what a user can expect to see or read") and "No threads to ask for a recommendation". The closing question asks for comparison, not for something to watch.
- Why it works: the thesis is complete in the title, the body is three beats of evidence, and the question gives every reader an easy answer to post. Most top r/television posts are news links; in the archive sample the best text opinions there scored 2K to 4K against 13K to 21K for the top news links.

**13. r/movies, Now You See Me**
- URL: https://www.reddit.com/r/movies/comments/1xt4rh0/now_you_see_me_is_the_most_stupid_and_insane_big/
- Posted 2026-11-11. Text post. Flair: "Discussion".
- Access: [A] only.
- Score: archive 5,484 / 955 on 2026-11-18.
- Title: "Now You See Me is the most stupid and insane big budget movie I’ve ever seen"
- Opening: "This movie was sold to me as a heist movie with magicians. From that alone, I was hooked and very interested."
- Rest: 675 characters, one paragraph, profane, with three rhetorical questions. Ends: "I am appalled genuinely". The poster commented 5 times [A].
- Media: none.
- Rule that shaped it: "No Image Posts & Memes" (so it is a text post) and "No Complaints of a Movie OP has Not Completed" (the poster says they finished it).
- Why it works: an immediate, unfiltered reaction to an old, widely seen film. It reads like something said out loud after the credits.

### Question

**14. r/explainlikeimfive, explorers' drinking water**
- URL: https://www.reddit.com/r/explainlikeimfive/comments/1p63ha4/eli5_how_did_the_explorers_from_hundreds_of_years/
- Posted 2025-11-25. Text post with empty body. Flair: "Other".
- Access: [A] only.
- Score: archive 6,437 / 948 on 2025-11-26.
- Title: "ELI5: How did the explorers from hundreds of years ago provide drinking water to their crew for months on end?"
- Body: none.
- Rule that shaped it: rule 10, "Posts must begin with "ELI5:"" and "Questions must be clear from the post title. If you need to explain it in the text body, you probably need to rephrase." Rule 2 limits questions to objective explanations of concepts.
- Why it works: one concrete, answerable "how" that most people have never thought about. The whole post is the title.

**15. r/NoStupidQuestions, dental records**
- URL: https://www.reddit.com/r/NoStupidQuestions/comments/1n8qgtj/if_someone_dies_and_the_only_way_to_identify_is/
- Posted 2025-09-05. Text post with empty body. No flair.
- Access: [A] only.
- Score: archive 6,199 / 280 on 2025-09-06.
- Title: "If someone dies and the only way to identify is dental records, how the fuck do they know what dentist to go to"
- Body: none.
- Rule that shaped it: the subreddit requires no prefix; its rules bar "trolling or joke questions" and "disguised rants, agenda posts or potstirring". A plain, sincere question fits.
- Why it works: it spots a hole in something everyone has heard on TV, and it is phrased the way a person would actually ask it, swearing and missing question mark included.

**16. r/AskReddit, the job market**
- URL: https://www.reddit.com/r/AskReddit/comments/1vsntmt/unemployed_people_of_reddit_how_hard_is_the_job/
- Posted 2026-08-19. Text post with empty body. No flair.
- Access: [A] only.
- Score: archive 6,709 / 2,770 on 2026-08-21.
- Title: "Unemployed people of reddit, how hard is the job market?"
- Body: none.
- Rule that shaped it: rule 1, "Questions must be clear and direct and may not use the body textbox" and must "conclude with a question mark"; rule 3 "Open ended questions only".
- Why it works: the "[group] of reddit, ...?" form names who should answer and asks for first-hand experience. 41 comments per 100 upvotes.

**17. r/movies, movie night with a crush**
- URL: https://www.reddit.com/r/movies/comments/1lcm75u/my_crush_is_coming_over_i_need_a_movie_that_says/
- Posted 2025-06-16. Text post. Flair: "Recommendation".
- Access: [A] only.
- Score: archive 5,536 / 4,034 on 2025-06-17.
- Title: "My crush is coming over… I need a movie that says “I have great taste” but also “I won’t mind if we end up making out halfway through”"
- Opening: "Hey r/movies, I need some help."
- Rest: 489 characters in 4 short paragraphs. Restates the situation, gives the constraints ("Nothing too intense or super emotional"), then asks: "Drop your best recommendations". This is the only body of the 27 that opens with a greeting.
- Media: none.
- Rule that shaped it: "No Low Effort Posts": "if you have a very specific question, feel free to ask it here." By contrast r/books and r/television do not allow recommendation threads at all.
- Why it works: the request is specific, low-stakes and funny, so answering it is easy and enjoyable. It has the highest comment rate in the sample: 73 comments per 100 upvotes.

### How-to, tip or warning

**18. r/LifeProTips, chronic lateness**
- URL: https://www.reddit.com/r/LifeProTips/comments/1s2a5y4/lpt_stop_rewarding_chronic_lateness_set_a_start/
- Posted 2026-03-24. Text post. Flair: "Social".
- Access: [A] only (the Reddit page returned a block page).
- Score: archive 15,314 / 1,300 on 2026-03-25.
- Title: "LPT: Stop rewarding chronic lateness. Set a start time, then start without them."
- Opening: "If someone is always late, do not argue. Do not lecture. Just stop building the whole plan around them."
- Rest: 336 characters in 5 tiny paragraphs: what not to do, what to do, the word "Example:", one sample sentence to say, one line on why it works. Second person, imperative, no "I".
- Media: none.
- Rule that shaped it: "Posts must begin with "LPT" or "LPT Request” and be flaired. Titles should be descriptive. The tip and the problem it solves must be explained thoroughly." [A, captured 2025-01-23]
- Why it works: the title is the complete tip, and the body adds the one thing a title cannot hold, a script the reader can use tonight.

**19. r/LifeProTips, moving abroad**
- URL: https://www.reddit.com/r/LifeProTips/comments/1tgll3k/lpt_when_you_move_abroad_the_first_question_to/
- Posted 2026-05-18. Text post. Flair: "Arts & Culture".
- Access: [A] only.
- Score: archive 11,268 / 1,203 on 2026-05-20.
- Title: "LPT: When you move abroad, the first question to ask locals isn't where to live or what to eat. It's "What do foreigners always get wrong here?""
- Opening: "I’m Italian, lived in two different countries that weren't Italy. spent the first months in each one asking the standard newcomer questions: where should I live, where should I eat, what should I see."
- Rest: 1,452 characters in 4 paragraphs: credentials, how the poster found the tip, five concrete things they had been doing wrong, why the question works, and a closing run of short imperatives. The poster replied 8 times [A].
- Media: none.
- Rule that shaped it: the same title rule, plus "Do not post tips that could be considered common sense" and no product recommendations.
- Why it works: the tip is earned by a first-person story and proved with specifics (the doorbell after 22:00, tipping over 10%).

**20. r/personalfinance, the $20k raise**
- URL: https://www.reddit.com/r/personalfinance/comments/1n96stx/20k_raise_but_only_100_more_per_paycheck/
- Posted 2025-09-05. Text post. Flair: "Employment".
- Access: [A] only.
- Score: archive 7,587 / 563 on 2025-09-07.
- Title: "$20k raise, but only $100 more per paycheck"
- Opening: "This is more of a warning than anything else. Make sure to check the fine print of your benefits summaries beforehand."
- Rest: 901 characters in 7 paragraphs of one or two sentences. The lesson comes first, then the story in order, with the figures. Ends: "Not complaining, as I should have caught this in the fine print, just a forewarning to others."
- Media: none.
- Rule that shaped it: "Posts must be a personal finance question or discussion with a descriptive title" and no "Success stories or thanks"; self-promotion is banned "even if not monetized".
- Why it works: two numbers in an eight-word title create the puzzle, and the poster takes the blame instead of ranting, which keeps the thread on the lesson.

### Recommendation or review

**21. r/BuyItForLife, the 15-year-old GPS**
- URL: https://www.reddit.com/r/BuyItForLife/comments/1vhzuje/i_bought_a_gps_with_free_lifetime_map_updates_15/
- Posted 2026-08-07. Single-image post with body text. Flair: "Discussion".
- Access: [D] title and full live body on the post page; image from i.redd.it. [A] for score, flair and the poster's comments.
- Score: archive 38,716 / 820 on 2026-08-09 (the highest in the sample).
- Title: "I bought a GPS with free lifetime map updates 15 years ago. Despite being made obsolete due to smartphones, Garmin continues to release regular map updates, with the most recent map update being released just 2 weeks ago." (221 characters, the longest title in the sample)
- Opening: "Garmin Nuvi 1390LMT for those wondering."
- Rest: 366 characters when archived, 2 paragraphs: the model name, then what still works. The live post adds a link to Garmin's own update page and "EDIT: Turns out the traffic antenna still works as well".
- Media: one plain photo of the device lying on a bare surface, its screen showing map copyright lines dated 2026. No overlay text, no staging. The photo is the proof.
- Rule that shaped it: "BIFL product posts must include the Brand, years owned or Date of purchase" [A, captured 2025-01-21]. Brand and years are both in the title; the model is the first line of the body.
- Why it works: the title is the whole claim, and it is a claim about a company keeping a promise, which is what the subreddit cares about. The poster answered questions 12 times [A]; a reply giving the storage size scored 1,210.

**22. r/BuyItForLife, Le Creuset warning**
- URL: https://www.reddit.com/r/BuyItForLife/comments/1te21ue/buyer_beware_le_creuset/
- Posted 2026-05-15. Gallery of 3 images with body text. Flair: "Warranty".
- Access: [A] for text and score; first image from preview.redd.it.
- Score: archive 5,634 / 751 on 2026-05-17.
- Title: "Buyer Beware: Le Creuset 😔" (the only title in the sample with an emoji)
- Opening: "I splurged on a gorgeous 6.5qt Le Creuset Dutch oven this spring after my lodge Dutch oven bit the dust (totally my fault, melted a knife in it 🤦🏻‍♀️). After only 2 weeks of light use, developed a crack in the enamel."
- Rest: 684 characters, one paragraph: what happened, what customer service said, what they offered, why the poster is still unhappy. Ends: "Should’ve gotten another cheap lodge ☹️".
- Media: first image is a close-up of a hairline crack in white enamel. No captions on any image.
- Rule that shaped it: the same brand rule, and "No Advertising" / "Affiliate links or free/discounted product". A negative experience report is in scope; the "Warranty" flair exists for it.
- Why it works: it pre-empts the two questions readers would ask ("It was not been dropped. No thermal shock.") and reports the company's partial remedy instead of hiding it.

### Update post

**23. r/BuyItForLife, mattress warranty update**
- URL: https://www.reddit.com/r/BuyItForLife/comments/1yhy5iv/update_tempurpedic_is_now_warning_me_about_a/
- Posted 2026-12-11. Single-image post with body text. Flair: "Warranty".
- Access: [A] for text and score; image from i.redd.it.
- Score: archive 1,335 / 320 on 2026-12-12, one day after posting, so this is an early figure.
- Title: "UPDATE: Tempur-Pedic is now warning me about a cease-and-desist notice for continuing to dispute my warranty denial."
- Opening: "Never in a million years did I think purchasing a nearly $3,500 mattress would lead to this."
- Rest: 2,388 characters in 14 short paragraphs. The second sentence links the original post. Then: the one question the poster keeps asking the company, what changed since last time, the poster's situation, a request for others with the same experience to get in touch, and a closing rhetorical question. One phrase is in bold capitals, the only bold in the sample.
- Media: a screenshot of the company's email with the poster's name blacked out.
- Rule that shaped it: none specific to updates in r/BuyItForLife that I found. The "UPDATE:" title prefix and the link back are convention.
- Why it works: it stands alone for a reader who missed the first post, shows the evidence, and says what is new in the title.

**24. r/BuyItForLife, second-hand couch update**
- URL: https://www.reddit.com/r/BuyItForLife/comments/1raexro/update_bifl_2nd_hand_vanguard_leather_couch/
- Posted 2026-02-21. Gallery of 4 images with body text. Flair: "Repair".
- Access: [A] only. I did not view the images.
- Score: archive 738 / 40 on 2026-02-22. This is the weakest score in the sample; it is included as the clearest example of a hobbyist-style update.
- Title: "[Update] BIFL 2nd hand Vanguard leather couch"
- Opening: "People wanted an update with pics from my original post about buying a used Vanguard Furniture leather couch (https://www.reddit.com/r/BuyItForLife/s/09YbOuT7Ig) I’ll also try and answer all the questions that were asked on the first thread here."
- Rest: 2,145 characters in 6 paragraphs: a key to the photos ("1st pic is the couch after clean and conditioning, 2nd pic is the before pic"), what was done to it, what the poster tried, where it was bought, how it feels in use, a verdict. One embedded question asks for product suggestions. The poster later added a top-level comment with one more photo [A].
- Media: 4 photos, described by the poster as after, before, and two close-ups of wear. No captions; the key is in the body.
- Rule that shaped it: the brand rule (brand in the title) and "No Low-Effort Posts".
- Why it works: it answers the previous thread's questions in one place and tells readers what each photo is.

### Show your work (image or video is the post)

**25. r/knitting, the knitted dress**
- URL: https://www.reddit.com/r/knitting/comments/1wz557n/finished_my_magnum_opus/
- Posted 2026-10-06. Gallery of 2 images with body text. Flair: "Finished Object".
- Access: [D] title, flair, full body and the poster's comments on the post page; first image from preview.redd.it. [A] for score.
- Score: archive 10,331 / 406 on 2026-10-16.
- Title: "Finished my magnum opus!!"
- Opening: "I once tried knitting the Novita Tanssien pleated skirt pattern but hated how heavy it was getting in the recommended yarn. I also could not stop thinking about a whole knit dress with a pleated skirt."
- Rest: 913 characters in 3 paragraphs: why this project, how it was drafted, how long it took and what went wrong ("nearly gave me carpal tunnel syndrome 😅"). Names the yarn, the quantity (20 balls) and the pattern it borrowed from. Ends by floating the idea of writing it up as a pattern.
- Media: first image shows the poster wearing the dress outdoors in daylight, full length, face visible, no text or watermark.
- Poster's first comment: one top-level comment with a close-up photo, "For all those curious about the fabric/gauge!". The archive holds 71 comments by the poster in this thread, nearly all replies to individual commenters [A].
- Rule that shaped it: rule 3 "Include yarn and pattern details ... in the post or in the comments. OP must also check back to answer questions. Don't post and disappear!" [D]
- Why it works: the photo earns the click, and the body gives makers what they want next: yarn, method, time, difficulty.

**26. r/knitting, the halibut sweater**
- URL: https://www.reddit.com/r/knitting/comments/1xu11fk/made_my_boyfriend_the_halibut_sweater_now_i_dont/
- Posted 2026-11-12. Gallery of 2 images with body text. Flair: "Finished Object".
- Access: [D] title, flair, score in the top-of-year listing; first image from preview.redd.it. [A] for body and the poster's comments.
- Score: Reddit showed 18K / 280. Archive 7,800 / 182 on 2026-11-13.
- Title: "Made my boyfriend the halibut sweater, now I don't have a boyfriend"
- Body, complete: "because he's now my fiance! A few days after I finished the sweater, he proposed :)"
- Media: first image shows a person on a rocky beach in the sweater, full length, with a fish emoji placed over the face.
- Poster's first comment: a top-level comment with the pattern link on Ravelry and the modification made ("Modified with a shorter neckline") [A]. A later reply, "Sorry I was just fishing for upvotes ;)", scored 1,333 against 188 for the details comment.
- Rule that shaped it: rule 3 (pattern details, here supplied in the comment) and the ban on linking your own shop or social accounts; a link to the pattern's Ravelry page is the accepted form.
- Why it works: the title plays on a superstition knitters know (a sweater for a boyfriend ends the relationship) and the body is the second half of the joke.

**27. r/knitting, a lifetime of socks**
- URL: https://www.reddit.com/r/knitting/comments/1w9nq3u/my_wife_tried_to_knit_enough_socks_to_last_me_the/
- Posted 2026-09-07. Single-image post, no body. Flair: "Finished Object".
- Access: [D] title, flair, score in the top-of-year listing. [A] for date. I did not view the image or the comments.
- Score: Reddit showed 33K / 269. Archive 14,997 / 192 on 2026-09-08.
- Title: "My wife tried to knit enough socks to last me the rest of my life before she died."
- Body: none. This is the only media post of the 11 without body text.
- Rule that shaped it: rule 3 (details in post or comments; I could not check whether the poster supplied them) and rule 5's request for trigger warnings on loss, which this title does not carry.
- Why it works: the sentence carries the whole story. It was the subreddit's top post of the year.

**28. r/knitting, my wife's otter sweater**
- URL: https://www.reddit.com/r/knitting/comments/1we87b1/my_wife_doesnt_use_reddit_but_i_wanted_to_share/
- Posted 2026-09-12. Gallery of 3 images with body text. Flair: "Finished Object".
- Access: [D] title, flair, score in the top-of-year listing. [A] for body. I did not view the images.
- Score: Reddit showed 22K / 360. Archive 14,281 / 297 on 2026-09-13.
- Title: "My wife doesn't use Reddit but I wanted to share her newest piece"
- Body, complete: "She wanted to have an otter sweater, so we used the halibut sweater pattern she recently did as a template and I plotted out an otter on graph paper using the matching dimensions. Thought others would appreciate her work!"
- Rule that shaped it: rule 3 (the pattern used as a base is named in the body).
- Why it works: it is honest about who made it and says in one sentence how the design was done.

**29. r/woodworking, curved kumiko panel**
- URL: https://www.reddit.com/r/woodworking/comments/1t85kgf/i_had_an_ambitious_idea_7_months_ago/
- Posted 2026-05-09. Video post (20 seconds, vertical, with sound) with body text. Flair: "General Discussion".
- Access: [A] for text and score; thumbnail from Reddit's preview host. I did not watch the video.
- Score: archive 27,893 / 217 on 2026-05-11.
- Title: "I had an ambitious idea 7 months ago..."
- Opening: "And I think I've managed to make it work. This is a kumiko panel (asa no-ha) but it follows the shape of what I have since learned is a hyperbolic paraboloid."
- Rest: 914 characters in 4 paragraphs: what it is, why it is unusual and how long it took, why it is not posted as a finished project yet, and an offer: "I'm more than happy to share my process". The body's first sentence completes the title's sentence.
- Media: thumbnail shows two hands holding the lattice panel close to the camera. No text or logo.
- Poster's comments: 14, all replies; none top-level [A].
- Rule that shaped it: "Original content only" ("Project posts must be your own original work") and the rule that people with videos or shops "must engage with this community beyond your posts" with no links to their own social media [A, captured 2025-01-25].
- Why it works: the claim of novelty is hedged ("From what I can find nobody has done this before") and backed by the time spent, and the poster explains their choice of flair.

**30. r/woodworking, walnut bowl**
- URL: https://www.reddit.com/r/woodworking/comments/1unl95u/i_carved_this_bowl_from_walnut/
- Posted 2026-07-04. Gallery of 7 images with body text. Flair: "General Discussion".
- Access: [A] for text and score; first image from preview.redd.it.
- Score: archive 16,265 / 261 on 2026-07-06.
- Title: "I carved this bowl from walnut"
- Body, complete: "Started with a 9x3” round. I used a grinder to hollow it out, and a dremel to carve the rim. Sanding was tedious; it would’ve been easier if I‘d made the ripples smaller"
- Media: first image shows the bowl with a rippled rim held up in one hand outdoors, lawn behind, daylight. No text or watermark. No captions on the 7 images.
- Poster's comments: 15, all replies (the first: "Thanks, I'd estimate 20 hours at least — I work slow") [A].
- Rule that shaped it: "Original content only".
- Why it works: six-word title, three sentences answering the questions a woodworker would ask first (stock size, tools, what was hard), including what the maker would do differently.

**31. r/Pottery, purple glaze**
- URL: https://www.reddit.com/r/Pottery/comments/1uyhdl2/my_newest_glaze_combo_ultra_violet/
- Posted 2026-07-16. Single-image post with body text. Flair: "Glazing Techniques".
- Access: [D] title, flair, body and comments on the post page (the page showed "Locked post. New comments cannot be posted."); image from i.redd.it. [A] for score.
- Score: archive 11,253 / 212 on 2026-07-18.
- Title: "My newest glaze combo Ultra Violet"
- Body, complete: "Cone 10 oxidation glaze. It’s been such a pain to get purples to work at high fire. The deep blue underglaze really makes it pop"
- Media: nine purple mugs in three stacks against white brick on a wooden surface, evenly lit, no people, no text, no watermark or logo.
- Poster's comments: replies only. Asked for the recipe, the poster declined and said why: "Unfortunately the base that I started with isn’t mine to give out freely." Short thank-you replies to compliments [D].
- Rule that shaped it: "No Promotion": no "businesses, blogs, surveys, pages, or social media. This includes watermarks on photos ... Upload your photos directly to Reddit." [A, captured 2025-01-24]. The poster is a known maker whose account name is the studio's name (commenters say they recognise the work), and the post itself carries no shop name, link or watermark.
- Why it works: the caption gives the three technical facts potters want (firing cone, atmosphere, what is underneath) and admits it was hard.

## 3. Style traits

All counts are over the 31 posts in section 2 (27 of them have body text) and use the archived first-capture text. The sample is the top of each subreddit, chosen to cover post kinds, so the counts describe what succeeded, not what is typical of everything posted. Where a count rests on my reading and not on a pattern match, I say so.

### 3a. Traits that hold across most subreddits

**Wording**

1. **First person, about the poster's own experience.** 24 of 27 bodies use "I", "my" or "me"; 19 of 31 titles do. The three bodies without it are a tip written as instructions (post 18), a TV thesis (post 12) and a three-sentence glaze caption (post 31).
2. **The title says the thing.** By my reading 27 of 31 titles state the event, claim or question outright ("TIFU by taking a nap so hard I showed up to work 9½ hours early"). Only 4 hold something back (posts 1, 2, 25, 29), and two of those end in an ellipsis. Since titles cannot be edited and are all a reader sees in a feed, the title carries the post.
3. **Titles are sentence-length and plain.** Median 67 characters (14 words); 22 of 31 are 100 characters or fewer, 8 are 101 to 150, one is 221. Against the 300 limit, nobody came close. 8 end with a full stop, 4 contain an ellipsis, 1 has an exclamation mark, 1 has an emoji, 1 uses capitals for emphasis, 0 have hashtags.
4. **Conversational register, left a little rough.** Typos and non-native phrasing stay in top posts ("EXSPENSIVE", "Ijust", "It was not been dropped"). 6 of 31 posts swear in the title or body. 2 bodies open with "So". Only 1 opens with a greeting.
5. **Specifics over adjectives.** 17 of 27 bodies contain figures (prices, sizes, durations, dates); 7 quote someone's exact words. Hobby and product posts name the yarn, the tool, the model number, the firing temperature.
6. **Owning fault and hedging big claims.** Examples: "The title is a bit dramatic because of course no one could have warned me." (10); "Not complaining, as I should have caught this in the fine print" (20); "totally my fault" (22); "From what I can find nobody has done this before" (29); "Sanding was tedious; it would’ve been easier if I‘d made the ripples smaller" (30).
7. **No promotional language and no calls to action.** 0 of 27 bodies contain "upvote", "follow me", "check out my", "link in bio", "let me know", "thoughts?" or "what do you think". No hashtags anywhere.

**Structure**

8. **Short.** Median body 901 characters (about 150 words). 22 of 27 bodies are 1,500 characters or fewer, 26 of 27 are under 2,500, the longest is 4,289. That is about 2% of the 40,000 limit at the median.
9. **Plain paragraphs, no formatting.** 0 of 27 use headings, 0 use bullet or numbered lists, 1 uses bold (one phrase), 3 use emoji, 2 use an em dash. 7 bodies are a single paragraph; the rest are short paragraphs separated by blank lines.
10. **They stop when the story stops.** 2 of 27 bodies end on a question. By my reading 5 contain an explicit request to readers (posts 3, 12, 17, 23, 24) and 1 an offer (29). The other 21 end on the punchline, the verdict or the last fact.
11. **Edits are appended and labelled.** Of the 7 posts whose full live body I read, 3 had an "Edit" line added after posting: a thank-you (2), a follow-up to the story (3), a new fact plus a link (21). A fourth fixed a typo silently (1).
12. **Almost no outbound links.** 2 of 27 archived bodies contain a URL, and both point to the poster's own earlier Reddit post (23, 24). One later edit links a manufacturer's support page (21). None links to the poster's own site, shop or social account.

**Media and comments**

13. **The poster stays in the thread, mostly as replies.** I could retrieve the poster's comments for 13 posts [A]: 71, 15, 14, 13, 12, 8, 6, 5, 4, 4, 3, 1 and 0 (the zero is a one-day-old post). Only 3 of the 13 posted a top-level comment on their own post, and all three added material: a close-up photo (25), the pattern link and modification (26), a later photo (24).
14. **When an image is the post, it is a plain photo and the words explain the making.** Of the 7 images I viewed, none had overlay text, a watermark, a logo or a collage layout. 10 of 11 media posts carry body text, from 84 to 2,388 characters. None of the 6 galleries used per-image captions.
15. **Accusations of fakery and AI are part of the environment.** One r/tifu poster added to a live post "ALSO3: I’m not a bot. I promise. lol" (https://www.reddit.com/r/tifu/comments/1tbhdbc/, [D]). r/CasualConversation's moderators tell readers to "Take each story posted with a grain of salt" [D].

### 3b. Traits that vary by subreddit

| Dimension | One end | Other end |
|---|---|---|
| Title form | Mandatory prefix: "TIFU by ...", "CMV: ...", "ELI5: ...", "LPT: ..." (posts 4 to 6, 8, 14, 18, 19; 7 of 31). Leaving it off gets the post removed. | Free-form sentence in r/CasualConversation, r/books, r/knitting, r/woodworking. |
| Is the title the whole post? | r/AskReddit forbids body text; r/explainlikeimfive tells posters to rephrase if the body is needed; the r/NoStupidQuestions example has none (posts 14 to 16). | r/tifu requires 750+ characters and r/changemyview 500+ (posts 4 to 6 run 781 to 1,540; post 8 is 878). |
| Body length in practice | Captions: r/Pottery 128, r/woodworking 170, r/knitting 84 and 221 characters. | Reviews and updates: r/books 1,058 to 4,289; r/BuyItForLife updates 2,145 and 2,388. |
| TL;DR | 3 of 3 r/tifu posts end with one, as the rule demands. | 1 of the other 24 bodies has one (post 2). Not a general Reddit habit in this sample. |
| Emotional register | r/CasualConversation bans venting, sadness and controversy by rule ("Stay Positive", "Stay Calm"). | r/TrueOffMyChest exists for the opposite: "I hate my SIL with all my being". r/movies and r/books reward blunt verdicts ("And I hated it."). |
| Voice | Confessional and comic in r/tifu; imperative and second person in r/LifeProTips ("do not argue. Do not lecture."). | Argued and qualified in r/changemyview, where the poster must show they are "open to it changing". |
| Opinion in the title | r/television says "For news, a title should be neutral"; Reddiquette asks for "factual and opinion free" titles. | r/changemyview requires the title to state the view; r/books and r/movies top text posts lead with the verdict. |
| Naming products | r/BuyItForLife requires it: "must include the Brand, years owned or Date of purchase". r/knitting requires yarn and pattern. | r/LifeProTips forbids it: no "advertisements or recommendations of products or services". |
| Asking for recommendations | Welcome in r/movies with the "Recommendation" flair (post 17, 4,034 comments). | Not allowed as a thread in r/books (which points to its weekly thread and to r/suggestmeabook) or in r/television ("No threads to ask for a recommendation"). |
| Post type | Every top post I saw in r/CasualConversation, r/tifu, r/changemyview, r/LifeProTips and r/AskReddit was a text post; r/books and r/movies ban image-only posts by rule. | Image or gallery is the norm in r/knitting, r/woodworking, r/Pottery, and common in r/BuyItForLife. |
| Poster's first comment | r/knitting expects project details in the post or a comment (posts 25, 26). | No top-level poster comment in the r/woodworking, r/Pottery, r/changemyview, r/books, r/LifeProTips or r/BuyItForLife (non-update) threads I checked. |
| Replying | r/changemyview removes the post if the poster has not replied within 2 hours; r/knitting says "Don't post and disappear!" | I found no reply requirement in the r/AskReddit, r/explainlikeimfive or r/NoStupidQuestions rules. |
| Flair | Length code (r/tifu "S"/"M"/"L"), topic (r/LifeProTips "Social", r/personalfinance "Employment"), kind (r/knitting "Finished Object", r/movies "Discussion"), status set by others (r/changemyview "Delta(s) from OP"). | None on the r/books, r/television, r/NoStupidQuestions, r/AskReddit and r/TrueOffMyChest posts. 23 of 31 had flair. |
| What the audience does | Talks back: 38 to 73 comments per 100 upvotes on verdict posts and open questions (9, 11, 16, 17; 44 on the CMV). | Applauds: 1 to 4 comments per 100 upvotes on every show-your-work post (25 to 31). Stories without a question sit at about 2 (posts 1, 2). |
| Spoilers | r/books: spoiler tag plus inline `>!...!<` (post 10). r/television and r/changemyview bar spoilers in titles. | Not relevant elsewhere. |
| Updates | r/TrueOffMyChest regulates them: "minimum 3 days apart", at most 2 per confession, and has an "Update" flair. | r/BuyItForLife has no update rule I found; posters use "UPDATE:" or "[Update]" and link back. |
| Tags in titles | "[Update]" (24) and "UPDATE:" (23). r/AskReddit has a "[Serious]" tag (rule 6). r/LifeProTips has "LPT Request". | "[OC]" appeared once in the r/woodworking sample, on a post the archive marks as filtered by AutoModerator, so it is not in section 2. I found no rule asking for it in the subreddits read. |
| AI and self-promotion rules | Explicit bans read in r/CasualConversation, r/changemyview, r/movies, r/AskReddit, r/woodworking, r/personalfinance; r/knitting and r/Pottery ban links to your own shop or social account. | No AI wording found in the r/knitting, r/books, r/television, r/BuyItForLife, r/Pottery or r/TrueOffMyChest rules read (several of those captures are from January 2025). |

High scores do not protect a post from removal. In the archive, two r/woodworking posts with scores of 25,863 and 11,297 are marked `automod_filtered`, and an r/TrueOffMyChest update with 2,335 is marked removed by Reddit [A]. I left all three out of section 2. I do not know why they were removed or whether they were later restored.

### 3c. What to look for when reading a subreddit

Read the rules, then the top 10 to 20 posts of the year, and note:

1. Is a title prefix or tag required, and what exact form does it take?
2. Do top posts have a body? Is there a minimum, or a ban on body text?
3. Which post types appear (text, image, gallery, video, link)? Is one banned?
4. Which flairs do top posts carry, and is flair required?
5. How long are the bodies, and do they use a TL;DR?
6. What is the emotional range: jokes only, confessions, arguments, blunt verdicts?
7. Are brands and products named, required, or forbidden?
8. Do posters add a first comment, and what goes in it?
9. Is the poster required or expected to reply, and how fast?
10. What do the rules say about self-promotion, links and AI-written or AI-assisted text?
11. Are questions and recommendation requests allowed as posts, or sent to a weekly thread?

## 4. Template skeletons

Each skeleton lists slots in order. Length figures are the ranges seen in the source posts, not limits. Every skeleton assumes plain paragraphs separated by blank lines, no headings, no lists, no hashtags, and no link to anything the author owns. Check the target subreddit's live rules first; they override the skeleton.

### T1. Small true story

- **From:** posts 1, 2, 3, 7.
- **Fits:** conversational and confessional subreddits (r/CasualConversation, r/TrueOffMyChest and similar). The mood must match the subreddit: light there, raw here.
- **Title:** [who] + [what happened], as one plain sentence in first person, 31 to 122 characters. It may withhold the punchline (1, 2) or contain the reversal (7).
- **Flair:** the subreddit's story flair if one exists ("Life Stories"); otherwise none.
- **Body (745 to 1,904 characters):**
  1. One or two sentences of setup: who, where, when.
  2. The events in order, in short paragraphs, with the actual words people said or texted.
  3. The turn or punchline on its own line.
  4. Stop. Optional, only where conversation is the point: one open question readers can answer from their own lives (3).
  5. Optional one-sentence TL;DR for the longer version (2).
- **First comment:** none.
- **After posting:** reply in the thread; add a labelled "Edit:" only for a real follow-up.

### T2. TIFU confession with TL;DR

- **From:** posts 4, 5, 6.
- **Fits:** r/tifu, and other subreddits that prescribe a story format by rule.
- **Title:** "TIFU by " + [the mistake, stated completely, with a number or name if there is one], 62 to 75 characters. The title is the joke.
- **Flair:** required length flair ("S", "M" or "L").
- **Body (781 to 1,540 characters; the rule's floor is 750):**
  1. Where and when, in one sentence. Present tense is fine if it just happened.
  2. What I did, step by step, including what I was thinking.
  3. The moment I realised.
  4. The consequence, with costs or times in figures.
  5. "TL;DR:" + one sentence. A dry restatement lands better than a summary (6).
- **First comment:** none.
- **Constraints:** it must be the author's own mistake, with a real consequence, and no hint of promotion.

### T3. Defended view

- **From:** post 8.
- **Fits:** r/changemyview and other debate subreddits.
- **Title:** "CMV: " + [one specific, arguable claim], about 100 characters.
- **Flair:** none chosen by the poster (status flair is added later).
- **Body (878 characters in the source; 500+ required):**
  1. The claim restated in a sentence, and the main reason.
  2. The strongest objection, and why it does not change the author's mind.
  3. A caveat or concession the author already accepts.
  4. Optional: what kind of argument or evidence would change the view.
- **First comment:** none.
- **After posting:** the author must reply to challengers within the subreddit's window (2 hours on the live rule) and must actually hold the view.

### T4. Just finished it, here is my verdict

- **From:** posts 9, 10, 11, 12, 13.
- **Fits:** discussion subreddits for books, films and TV that accept text opinion posts (r/books, r/movies, r/television). This is the template for commentary on a show or book.
- **Title:** [work's name] + [the verdict or thesis], 47 to 134 characters. Either "I just finished X. And I hated it." (first person) or "X is / did [claim]" (thesis). No spoilers in the title.
- **Flair:** "Discussion" where the subreddit has it (r/movies); none in r/books or r/television.
- **Spoiler handling:** spoiler tag on the post and `>!...!<` around plot details when the ending is discussed (10).
- **Body (395 to 1,267 characters for four of the five; 4,289 for a full review):**
  1. One or two sentences on how the author came to the work or what kind of reader or viewer they are.
  2. The reaction, stated plainly.
  3. Two or three specific things from the work that caused it.
  4. Optional: the fairest counter-argument and why it does not hold (9).
  5. End on the verdict, or on one comparative question ("Which show actually stuck the landing...?") where the subreddit bars recommendation requests (12).
- **First comment:** none.
- **Constraint:** the author must have finished the work (r/movies has a rule against complaints about a film the poster did not complete).

### T5. Title-only question, and its "request with constraints" variant

- **From:** posts 14, 15, 16 (title only); post 17 (variant).
- **Fits:** question subreddits (r/AskReddit, r/explainlikeimfive, r/NoStupidQuestions); the variant fits subreddits that accept specific requests (r/movies "Recommendation").
- **Title-only form:**
  - **Title:** the entire question, self-contained, 56 to 111 characters. r/explainlikeimfive: "ELI5: How/Why ...?" asking for an explanation of a concept. r/AskReddit: "[Group] of Reddit, ...?", open-ended, ending in a question mark. r/NoStupidQuestions: the question as you would say it aloud.
  - **Flair:** topic flair in r/explainlikeimfive; none in the other two.
  - **Body:** none.
- **Variant:**
  - **Title:** [situation] + [what is needed], with the constraints inside the title (134 characters in the source).
  - **Flair:** the subreddit's request flair.
  - **Body (489 characters):** the situation in two sentences; what to include; what to avoid; one direct ask.
- **First comment:** none.
- **Constraint:** search first. r/explainlikeimfive and r/NoStupidQuestions both tell posters to check for earlier versions of the question.

### T6. Tip with one worked example

- **From:** posts 18, 19, 20.
- **Fits:** advice subreddits (r/LifeProTips, r/personalfinance) and "PSA"-style posts in hobby subreddits.
- **Title:** r/LifeProTips: "LPT: " + [the complete tip as an instruction], 80 to 144 characters. r/personalfinance: [the surprising fact, with figures] ("$20k raise, but only $100 more per paycheck"), no prefix.
- **Flair:** required topic flair.
- **Body (336 to 1,452 characters):**
  1. The problem the tip solves, or "This is more of a warning than anything else."
  2. How the author learned it, in first person (19, 20), or the bare instruction (18).
  3. One concrete example: a script to say (18), a list of real cases written as sentences (19), or the actual numbers (20).
  4. One line on why it works, or who it is for.
- **First comment:** none.
- **Constraints:** no product or service recommendations in r/LifeProTips; no links to anything the author owns in r/personalfinance; the tip must not be common sense.

### T7. Show your work

- **From:** posts 25, 26, 28, 29, 30, 31, with 27 as the no-body extreme.
- **Fits:** craft and hobby subreddits (r/knitting, r/woodworking, r/Pottery).
- **Media:** one photo, a gallery (2 to 7 images in the sources), or a short video (20 seconds), uploaded to Reddit directly. The first image is the finished object in plain daylight, worn, held or on a plain surface. No overlay text, watermark or logo.
- **Title:** [what it is] or [what I did], 25 to 67 characters, in the maker's voice ("I carved this bowl from walnut"). A joke or a personal stake is welcome (26, 27).
- **Flair:** the subreddit's kind flair ("Finished Object", "Project Submission" or "General Discussion", technique flair).
- **Body (84 to 914 characters):**
  1. What it is and what it is made from: materials, pattern or plan, sizes, firing or finish.
  2. How it was made, in two or three sentences, naming tools.
  3. What was hard, how long it took, or what the maker would change.
  4. Optional: what comes next, or an offer to explain the process.
- **First comment (where the subreddit asks for details):** pattern name and where to find it, materials, and any modification (26); or a detail photo people will ask for (25).
- **After posting:** answer questions individually. The five makers whose comments I could retrieve wrote 4 to 71 comments each.
- **Constraints:** it must be the poster's own work (or say whose it is, as in 28); no shop, social or affiliate links; hide children's faces in r/knitting.

### T8. Owned-it report and update

- **From:** posts 21, 22 (report); posts 23, 24 (update).
- **Fits:** product-durability and consumer subreddits (r/BuyItForLife). The update form also fits any subreddit where an earlier post drew questions.
- **Report form:**
  - **Media:** one plain photo of the actual item, or a short gallery showing the evidence (the crack, the screen).
  - **Title:** [brand] + [how long owned or when bought] + [what happened], as a full statement. Long is acceptable: 26 to 221 characters.
  - **Flair:** the subreddit's kind flair ("Discussion", "Warranty", "Repair", "Vintage").
  - **Body (366 to 684 characters):** exact model first; what still works or what failed, with dates; for a complaint, rule out misuse, say what the company answered and what it offered; one line of verdict.
- **Update form:**
  - **Title:** "UPDATE: " or "[Update] " + [what is new], 45 to 116 characters.
  - **Body (2,145 to 2,388 characters):** a link to the original post in the first two sentences; a one-paragraph recap for new readers; what happened since, in order; a key to the photos ("1st pic is ...") or the document shown; answers to questions from the first thread; where things stand now; optionally one specific request to readers.
  - **First comment:** optional, for a later photo (24).
- **Constraints:** no affiliate links, nothing received free or discounted, nothing the author made or sells. Check for an update-frequency rule (r/TrueOffMyChest has one).

## Not verified

**Access**

- I could not reach Reddit's JSON endpoints (`/top.json`, `/about/rules.json`) or old.reddit.com: HTTP 403 from two orbs. A headless browser was told to log in. So I did not confirm that `about/rules.json` works without authentication, and I never called `post_requirements`, `submit_text` or the wiki endpoints.
- 16 of the 31 posts were read only through Arctic Shift. I could not confirm they are still live, see their current scores, or see edits made after the first capture.
- Arctic Shift scores are snapshots taken 1 to 10 days after posting. For the 7 posts with both figures, Reddit's displayed score was about 1.2 to 2.3 times the archived one.
- Subreddit rules for r/LifeProTips, r/AskReddit, r/books (rule text), r/television, r/movies, r/BuyItForLife, r/Pottery, r/woodworking, r/personalfinance, r/NoStupidQuestions and r/TrueOffMyChest come from Arctic Shift captures dated 2025-01-20 to 2025-02-03 and may have changed. Two rules I could compare had changed (section 1). Only r/CasualConversation, r/tifu, r/changemyview, r/knitting and r/explainlikeimfive rules, and the r/books rule titles, were read on the live site.
- The text of r/changemyview's "AI-Generated Content" rule was cut off in my read.
- I did not read any subreddit wiki page, including the "detailed rules" several sidebars point to.

**Format facts**

- The 40,000 and 80,000 body limits and the 15 and 30 minute video limits come from a Reddit changelog read as a search excerpt, not as the full page.
- The gallery numbers (20 images, 180-character captions) come from Reddit's 2020 announcement. I found no current Help Center page restating them.
- Comment length (10,000), image size (20 MB) and video size (1 GB) come from a third-party page, not from Reddit.
- Poll limits (number of options, duration) and whether polls are back on desktop: not confirmed.
- How emoji and non-Latin characters count against the 300-character title limit: not confirmed.
- Whether image-post body text is officially editable: observed once, not stated in the Help Center article.
- Karma and account-age thresholds are not published by Reddit; I have no figures for any subreddit.
- The "20% from one source" definition of spam quoted by r/movies: not found in any Reddit policy page.
- I did not read the Reddit Rules page (redditinc.com/policies/reddit-rules) itself, only the Help Center articles that explain it.
- The two counts of subreddits banning AI content are from vendors' blog posts, and I did not read the academic paper one of them cites.

**Posts and style**

- I cannot verify that any story is true or that any post was written without AI.
- That r/tifu's "S", "M", "L" flairs mean short, medium and long is my inference.
- Poster comments were retrieved for 13 of 31 posts; the archive timed out on the rest. Comment counts come from the archive and may be incomplete.
- I viewed 7 images and one video thumbnail. I did not watch the video, and I looked only at the first image of each gallery. Posts 24, 27 and 28 were not viewed at all.
- The sample has no link post, no poll, no crosspost and no NSFW post, so I have no evidence on how those are written.
- Style counts come from 31 top posts picked to cover post kinds. They are not a random sample and say nothing about posts that failed.
- Two of the "update" examples have much lower scores (1,335 after one day, and 738) than the rest of the sample; the highest-scoring update I found had been removed.

