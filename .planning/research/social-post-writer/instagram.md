# Instagram research notes for social-post-writer

Researched on 2026-12-12. Every "read directly" item was read that day without signing in. Official pages were read either through a full page fetch (the hashtag, image-resolution and Reel-size help pages, the Meta One links page, both Meta Ads Guide pages) or as the page's own text returned by a web search tool (the other help pages, the creators FAQ, the 2021 search blog post, the developer reference and error codes). Public Instagram post pages (`instagram.com/p/<code>/` and `/reel/<code>/`) were opened in a logged-out browser. Logged-out post pages show the full caption, the like count, the comment count, the date, every carousel slide and the Reel video. They do not show views, saves, shares or reposts.

Evidence labels used in this file:

- **[direct]** read directly on the platform or on the official page named.
- **[secondary: URL]** quoted by a secondary source.
- **[advice]** general creator advice, not evidence.

## 1. Format facts

"Hard" means the product refuses or crops. "Rec" means a recommendation. "Official" means help.instagram.com, creators.instagram.com, about.instagram.com, developers.facebook.com, facebook.com/business (Meta Ads Guide), meta.com/help, or a statement by Adam Mosseri or @creators.

### Caption

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Maximum length | 2,200 characters | Hard | [direct] IG User Media reference, `caption` parameter: "Maximum 2200 characters, 30 hashtags, and 20 @ tags." https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media. Error code 2207010 on https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/error-codes repeats it. | Yes |
| The limit seen on a real post | A 13-slide recommendation carousel by @alex_delany has a caption of exactly 2,200 characters that stops in the middle of a sentence ("Of course it's gonna at"). | Observation | [direct] https://www.instagram.com/p/Deujr--IFki/ | n/a |
| Characters shown before "more" in feed | **Not confirmed.** No official page states a number. The widely repeated "125 characters" matches the Meta Ads Guide recommendation "Primary Text: 125 characters" for Instagram feed image ads, which is an ad-copy recommendation and not a statement about truncation of organic captions. | Rec (ads only) | [direct] https://www.facebook.com/business/ads-guide/update/image/instagram-feed | Yes, but about ads |
| One caption per slide | When sharing a carousel in the app you can choose "Single caption" or "Multiple captions to add a caption for each photo or video". | Feature | [direct] https://help.instagram.com/269314186824048 (Android app instructions) | Yes |
| Per-slide captions on real posts | Seen on 2 carousels in the sample (@haleypham "26 to 16", @cafemaddy recipe card). On the logged-out web page the per-slide captions are listed under the main caption. A third (@alex_delany) writes one paragraph per slide; I could not tell whether those are separate slide captions or one caption. | Observation | [direct] post pages in section 2 | n/a |
| Line breaks | Kept as typed. Blank lines between paragraphs appear in most long captions in the sample. A line holding only "." or "-" as a spacer appears on 3 posts read directly (@muciestudio, two by @houseplantjournal). | Observation | [direct] | n/a |
| Editing | The caption, location, tagged accounts and alt text can be edited after posting. Carousel slides can be reordered or removed after posting, but none can be added. | Hard | [direct] https://help.instagram.com/269314186824048 | Yes |

### Hashtags

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Limit in the app | "You can use up to 5 tags on a post. If you include more than 5 tags on a single photo/video, your comment won't post." | Hard | [direct] https://help.instagram.com/351460621611097 | Yes |
| When it changed | A Meta email to creators, reposted verbatim: "Starting this week, you'll be able to add up to 5 hashtags in the caption of a Reel or post (vs. the previous 30.)", "Rolling out globally starting today, over the coming weeks". Posted 2025-12-18. | Hard | [secondary: https://www.instagram.com/p/DSa6poZDkzb/] (an Instagram post by @yoursocialteam quoting the email) | Quote of Meta, not hosted by Meta |
| API reference | Still says 30 hashtags per caption. The Meta Ads Guide for feed image ads also lists "Maximum Number of Hashtags: 30". | Hard (API and ads) | [direct] developer reference and Ads Guide URLs above | Yes |
| Where they go | "You can add hashtags in the caption or comments of your post." For search: "put keywords and hashtags in the caption, not the comments." | Rec | [direct] help page above; [direct] Mosseri, "Breaking Down How Instagram Search Works", 2021-08-25, https://about.instagram.com/blog/announcements/break-down-how-instagram-search-works | Yes |
| What they do | Mosseri, podcast interview published 2025-04-03: hashtags "don't significantly increase your reach on Instagram. Contrary to popular belief." The Meta email above says generic tags "like # reels or # explore" do not help and "could, in fact, hurt your content's performance". The creators FAQ says relevant trending hashtags "can help you reach more people, who are interested in those topics". | Rec | [secondary: https://pod.wave.co/podcast/build-your-tribe-grow-your-business-with-social-media/adam-mosseri-answers-all-instagram-secrets-revealed-828-5cf63ffd] (transcript); [direct] https://creators.instagram.com/faq | Statement by Mosseri; FAQ is official |
| Allowed characters | Numbers are allowed. Spaces and special characters such as $ or % do not work. | Hard | [direct] https://help.instagram.com/351460621611097 | Yes |
| Seen in the sample | See section 3. No post dated 2026 has more than 5. One post dated 2025-12-12, six days before the cap, has 14. | Observation | [direct] | n/a |

### Mentions, tags and collab posts

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| @mentions in a caption | 20 "@ tags" per caption through the API (error 2207040: "exceeded the maximum number (20) of @ tags"). | Hard (API) | [direct] developer reference and error codes above | Yes |
| In-app mention limit | **Not confirmed.** A Reel caption by @justine_doiron read on 2026-12-12 contains 22 @mentions, so the app limit is either higher than 20 or counted differently. | Observation | [direct] https://www.instagram.com/reel/DgnEFU3h7ai/ | n/a |
| Tagging people on media | You can tag people in a photo, Reel or carousel before or after sharing, per slide in a carousel. The help page gives no maximum. | Feature | [direct] https://help.instagram.com/174635396025538 | Yes |
| Collab posts | "You can add up to 5 collaborators to your post." The post is shared to each collaborator's followers and shows on their profile. Only the original creator can delete it. Stories cannot have collaborators. | Hard | [direct] https://help.instagram.com/5861247717337470 | Yes |
| Collab limit through the API | "A list of up to 3 instagram usernames as collaborators". | Hard (API) | [direct] developer reference above | Yes |
| Seen in the sample | 2 collab posts: a Reel by @jackbenedwards with his book-club account, and a tutorial carousel by @muzenik_ with a second tutorials account. | Observation | [direct] | n/a |

### Carousel

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Item count | "up to 20 photos and videos as a single post" | Hard | [direct] https://help.instagram.com/269314186824048 | Yes |
| One ratio for all items | "the orientation you choose (square, portrait or landscape) affects all of the photos or videos in your post. You can't select a different orientation for each photo or video." | Hard | [direct] same page | Yes |
| Videos inside a carousel | "videos in carousels are not considered reels and will not show up in the Reels tab or have reels features." | Hard | [direct] same page | Yes |
| What shows in feed and grid | The first photo or video, with dots below it in feed and a carousel icon on the profile grid. | Hard | [direct] same page | Yes |
| Music | A photo carousel can have music. "Music cannot be added to carousels with videos." | Hard | [direct] https://help.instagram.com/1223433768344104 | Yes |
| Slide counts seen | 2 to 18 slides in the sample; see section 3. | Observation | [direct] | n/a |

### Feed image ratio and the profile grid

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Supported photo ratios | A photo keeps its shape "as long as the photo's aspect ratio is between 1.91:1 and 3:4 (a width of 1080 pixels with a height between 566 and 1440 pixels). If the aspect ratio of your photo isn't supported, it will be cropped to fit a supported ratio." | Hard (cropped outside the range) | [direct] https://help.instagram.com/1631821640426723 | Yes |
| Width | Stored at up to 1080 pixels wide; smaller than 320 is enlarged. | Hard | [direct] same page | Yes |
| When 3:4 arrived | Mosseri on Threads in 2025, as reported by The Verge: Instagram now supports 3:4 photos, a photo in that ratio will "appear just exactly as you shot it", and "almost every phone camera defaults to" that format. | Feature | [secondary: https://www.theverge.com/news/676549/instagram-3-4-aspect-ratio-photos-phones-square-rectangle], which links the Threads post https://threads.com/@mosseri/post/DKOIbJkRNIb | Statement by Mosseri, read through The Verge |
| API range | "Aspect ratio: Must be within a 4:5 to 1.91:1 range", maximum width 1440. The Ads Guide recommends 4:5 at 1440 x 1800 for feed image ads. | Hard (API), Rec (ads) | [direct] developer reference and Ads Guide above | Yes |
| So: 4:5 or 3:4? | Both are accepted in the app. 3:4 (1080 x 1440) is the tallest and is what a phone camera produces. 4:5 (1080 x 1350) is the tallest the API and ads accept. Section 3 counts what the sample used. | Summary | from the rows above | n/a |
| Profile grid | Mosseri, 2025-01-19: "We launched a new tall grid on profile this week", because "most photos and videos that are uploaded to Instagram at this point are vertical", and Instagram is improving "the ability to customize those thumbnails". He does not state the thumbnail ratio in that caption. | Feature | [direct] https://www.instagram.com/p/DFBmKBBy24A/ | Yes |
| Grid thumbnail ratio | **Not confirmed from an official page.** The Verge reported the change as rectangles replacing squares. Third-party guides say 3:4; I did not find the figure on an official page. A 3:4 post fills the tall thumbnail; a 4:5 or square post is cropped at the sides or needs the thumbnail adjusted. | Unconfirmed | [secondary: https://www.theverge.com/2025/1/17/24346304/instagram-profile-grids-rectangles-squares] | No |

### Reels

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Length | "You can record and edit videos up to 20 minutes with Instagram Reels." | Hard | [direct] https://help.instagram.com/270963803047681 | Yes |
| Recommendation cut-off | "Reels over 3 minutes won't be recommended to new audiences." The creators FAQ: "We recommend videos to unconnected audiences that are 3 minutes or less." | Hard for reach to non-followers | [direct] same help page; [direct] https://creators.instagram.com/faq | Yes |
| Conflicting official page | The Reels feature page still says "Create multi-clip videos up to 3 minutes". | n/a | [direct] https://about.instagram.com/features/reels | Yes |
| Ratio | "You can upload a reel with an aspect ratio between 1.91:1 and 9:16." | Hard | [direct] https://help.instagram.com/1038071743007909 | Yes |
| Quality | "minimum frame rate of 30 FPS" and "minimum resolution of 720 pixels" | Rec | [direct] same page | Yes |
| Cover | "The recommended size for cover photos is 420px by 654px (or 1:1.55 ratio). Right now, you can't edit your cover photo after you've uploaded it." On desktop the cover is picked from a frame or uploaded. | Rec | [direct] https://help.instagram.com/1038071743007909 and https://help.instagram.com/270963803047681 | Yes |
| Cover as shown on the grid | **Not confirmed.** The help page's 1:1.55 figure does not match either 9:16 or the tall grid. The common advice to design a 9:16 cover with the title inside the centre 3:4 area is [advice]. | Unconfirmed | n/a | No |
| Safe zones | For 9:16 Reels ads: "Consider leaving at least 14% of the top, 35% of the bottom, and 6% on each side of your asset free from text, logos, or other important creative elements", so they are not "covered by the profile icon or call-to-action". Meta publishes this for ads. I found no equivalent page for organic Reels, but the interface that covers the frame is the same kind (caption, username and buttons at the bottom and right). | Rec (ads) | [direct] https://www.facebook.com/business/ads-guide/update/video/instagram-reels | Yes, for ads |
| First seconds | "Make sure the first 3 seconds of your reel are engaging, so that people don't move on." | Rec | [direct] https://creators.instagram.com/faq | Yes |
| Watermarks and reposts | A third-party watermark "may be impacting its reach"; unoriginal content gets less distribution. | Rec | [direct] same FAQ | Yes |
| Lengths seen | 28 s to 179 s across 8 Reels; none over 3 minutes. | Observation | [direct] section 2 | n/a |

### Alt text

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| What it is | Instagram writes automatic alt text with object recognition. "You can replace this text to provide a better description of a photo." It "will only be read if someone is using a screen reader". Set it under Accessibility (desktop) or More options, Write alt text (app), before or after posting. | Feature | [direct] https://help.instagram.com/503708446705527 | Yes |
| Length | "Alternative text, up to 1000 character, for an image." Image posts and carousel images only. "Reels and stories are not supported." | Hard (API) | [direct] developer reference above | Yes |
| In-app length | **Not confirmed.** The help page gives no limit. Third-party guides cite 100 characters for the app; I could not find that on an official page. | Unconfirmed | n/a | No |
| What logged-out visitors get | Automatic alt text such as "Photo by … on October 20, 2026. May be an image of butter, crumpet, pancakes, pancake, toast and text." No post in the sample showed custom alt text on the logged-out page, with one exception written like a search description (a photo dump labelled "AI content", seen as search-result text; group I in section 2). | Observation | [direct] | n/a |

### Links

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Paid clickable link | "Adding links to your posts and reels is only available to eligible public Instagram accounts with a Meta One subscription." A caption is required. Plans allow 4, 8 or 12 linked posts and the same number of linked Reels per month. | Hard | [direct] https://www.meta.com/help/subscriptions/1121274400471172 | Yes |
| URL typed into a caption | **No official statement found.** That a pasted URL stays plain text is stated by third-party help pages, and it is implied by the Meta One page selling a clickable link. | Unconfirmed officially | [secondary: https://help.kliken.com/en/articles/16415091-why-aren-t-the-links-in-my-instagram-posts-clickable] | No |
| What creators do instead | "Link in bio" wording, or "comment WORD and I'll DM the link". Counts in section 3. | Observation | [direct] | n/a |
| Links between Reels | @creators, 2025-08-21: "you can now link reels on Instagram" to connect related Reels. Comments under that post say it was not available to everyone, and one says it was discontinued. Mosseri, 2026-02-04, describes "clickable links to mention other accounts or link back to previous Reels" in the Edits app. | Feature, availability unclear | [direct] https://www.instagram.com/p/DNn3ulMxmP4/ and https://www.instagram.com/reel/DUWYYiTkRt1/ (both read as search-result excerpts of the post pages) | Yes |

### Music

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| Photo posts and carousels | Music can be added to a photo carousel in the app (Add music, pick the segment). Not to a carousel that contains video. | Hard | [direct] https://help.instagram.com/1223433768344104 | Yes |
| Reels | A Reel can use music from the library or "your own original audio". | Feature | [direct] https://help.instagram.com/270963803047681 | Yes |
| Trends | "Using trending audio can also impact distribution." | Rec | [direct] https://creators.instagram.com/faq | Yes |
| Seen in the sample | 7 of 8 Reels are labelled "Original audio" (the creator talking). 1 lays a voiceover on a licensed song. One photo carousel has a song attached. | Observation | [direct] | n/a |

### Search and keywords

| Fact | Value | Kind | Source | Official |
| --- | --- | --- | --- | --- |
| What search matches | "The text you enter in the search bar is by far the most important signal for Search. We try to match what you type with relevant usernames, bios, captions, hashtags and places." | Feature | [direct] Mosseri, 2021-08-25, https://about.instagram.com/blog/announcements/break-down-how-instagram-search-works | Yes, but from 2021 |
| Advice for posts | "Use relevant keywords and hashtags in captions. For a post to be found in Search, put keywords and hashtags in the caption, not the comments." | Rec | [direct] same post | Yes |
| Keyword search | "You can search on Instagram using keywords to find photos and videos, hashtags, accounts, audio, tags, and places." | Feature | [direct] https://help.instagram.com/1482378711987121 | Yes |
| Search engines | Google and Bing may index public posts and Reels posted from 2020-01-01 onwards by public professional accounts whose holder is over 18. It can be turned off in privacy settings. | Feature | [direct] https://help.instagram.com/147542625391305 | Yes |
| Newer claims | A 2026 article says Mosseri described search as also reading comments and the image or video itself through embedding models. I did not find the original statement. | Unconfirmed | [secondary: https://www.kontentino.com/q-and-a/instagram-search-seo] | No |
| Caption stuffing | A list of search phrases at the end of the caption, in brackets or after a "\|", appears on 2 posts read directly (3.6K and 1.1K likes) and 1 read as search text (50 likes). It appears on none of the posts above 10K likes. | Observation | [direct] | n/a |

### Ranking statements that bear on writing

All [direct] from https://creators.instagram.com/faq (official):

- Reels are for reaching new people; the most important inputs are "engagement per viewer" such as "watch time, sharing, following, liking, commenting".
- "Make your content relatable. For example, humorous content that people can relate to typically results in more engagement and reshares."
- Content "users broadly tell us they dislike, including clickbait, engagement bait, or which promotes a contest or giveaway" may not be recommended.

## 2. Real posts

31 posts by individuals, all **[direct]**: each post page was opened logged out on 2026-12-12, the caption and counts were copied from the page by script, the image slides of each carousel were downloaded, and each Reel was sampled at 10 timestamps (0.1 s, 1 s, 2 s, 3.5 s, 5 s, then five evenly spaced frames). Reel audio was not listened to, so spoken words are known only from burned-in subtitles. "Not verified" lists which slide sets I viewed myself, which were described by an image-analysis tool, and which were not inspected.

Metrics are written as the page shows them: "likes / comments". No views, saves or shares are visible logged out. Dates without a year on the page are 2026. Follower counts come from the creator's profile page on the same day where I opened it.

The sample leans towards large accounts because their pinned and recent posts are what a logged-out visitor can find. I did not record follower counts for posts 10, 12, 14, 16, 17, 18 and 27, which were found through web search instead of a profile page.

### A. Personal reflection or opinion

**1. @elyse_myers, photo dump with a reflection** (3.9M followers)
- URL: https://www.instagram.com/p/DeFxXMHDVj4/
- Format: carousel, 18 photos, all 3:4. Posted 2026-10-04. Metrics: 11.8K / 70.
- First line: "There's so many wonderfully magical moments of my life that i'll never share online because I've chosen to keep my kids and my life at home private."
- Rest of caption: one unbroken paragraph, 927 characters. No emoji, no hashtags, no mentions, no call to action. Emphasis by asterisks and capitals ("when I *do* post", "be HERE while I'm here"). Admits envy and missed texts, then lands on a plain resolution in the last sentence.
- Media: plain phone photos with no text added. Cover is an overhead shot of a child colouring at a table full of markers, face not visible. Then feet on leaf-covered grass, a mirror selfie, two kids from behind on a kerb, a child's face covered by a heart sticker, a piano, a joke mug, soup, a friend with a film poster, a marker set, herself on a sofa, a plate of food, a snack in bed, and herself pointing at a laptop.
- Why it works (my reading): the photos are ordinary and unposed, and the caption says something the photos cannot, so each does one job. The caption is specific about an uncomfortable feeling and does not ask for anything.

**2. @jackbenedwards, milestone gratitude** (1.5M followers)
- URL: https://www.instagram.com/p/DdHTriqmwNq/
- Format: carousel, 4 slides, 4:5. Posted 2026-09-10. Metrics: 115.8K / 1.1K.
- First line: "what a TIME to be alive!!! wow wow @time thank you for this immense honour ❤️"
- Rest of caption: 778 characters, four short paragraphs separated by blank lines, lowercase with capitals for emphasis ("10 YEARS"), 4 emoji. Paragraph 2 is the origin story in one sentence ("silly little videos in my bedroom"). The last paragraph is a self-deprecating pun on the first line. Two credit lines close it: "📸: @…" and "👔: @…". No hashtags.
- Media: slide 1 a magazine-cover portrait, slide 2 a screenshot of the article about him, slide 3 a second portrait with a name card, slide 4 a grid of the other honourees.
- Why it works: the news is in the first five words and on the cover, and the caption then makes it personal with one concrete memory and a joke at his own expense.

**3. @mattxiv, opinion Reel** (about 2.5M followers)
- URL: https://www.instagram.com/reel/DgSxuEKhj4f/
- Format: Reel, 137 s, 9:16, original audio. Posted 2026-11-28. Metrics: 128.1K / 1.8K.
- Caption, complete: a one-line quotation credited to another creator with an @mention, 62 characters, lowercase, no hashtags.
- Media: close-up talking head with a podcast microphone, bookshelf behind. From the first frame a white news-headline card covers the lower third and stays for about 4 seconds, so the topic is readable before he finishes his first sentence. Later he cuts in a news photo above his head, a screenshot of a post he is answering, and at the end the post he quotes in the caption. Subtitles run along the bottom edge.
- Why it works: the evidence he is reacting to is shown on screen as screenshots, and the caption is the single sentence he wants repeated.

**4. @soheefit, opinion as a text-slide carousel** (668K followers)
- URL: https://www.instagram.com/p/DfVBY5hGacu/
- Format: carousel, 9 slides, 4:5 (1080 x 1350). Posted 2026-11-04. Metrics: 3.9K / 167.
- Caption, complete: three emoji, "🩵🌊😭". Nothing else.
- Media: slide 1 is a clear photo of her sitting on a red-rock overlook with white outlined text: "Health is political." and below it "(a timely reminder from a fitness coach who values science)". Slides 2 to 9 reuse the same photo faded to a pale wash with black centred text, 25 to 60 words a slide. Arc: a list of what policy affects; three examples, each with a figure and a one-line consequence ("You can't build a nourishing diet from an empty cupboard."); a widening point ("Not everyone gets to “just go for a hike.”"); a table with a PubMed ID as the source; a two-sentence close.
- Why it works: a three-word claim on the cover, her standing to make it stated in brackets, then one idea per slide with numbers. All the writing is on the slides, so the post survives being shared without its caption.

**5. @lizfosslien, opinion as one illustration** (collab with @lizandmollie, 513K followers)
- URL: https://www.instagram.com/p/DXE749tANg6/
- Format: single image, 1:1. Posted 2026-04-13. Metrics: 2.4K / 31.
- First line: "Spiraling at the idea of AI one day being able to create illustrations that look and sound exactly like mine 😵‍💫"
- Rest of caption: a blank line, then "#ai #mood #emotions". 134 characters in all.
- Media: a hand-drawn spiral titled "THE AI ADOPTION SPIRAL" with phrases running inward, from "WHAT IS IT?" to "OH WOW", "OH NO", "IT DOES WHAT I DO". Signed in the corner.
- Why it works: the image is the joke and the caption is the honest feeling behind it, in one sentence.

**6. @adamgrant, one idea as a text image, sources in the caption** (2.8M followers)
- URL: https://www.instagram.com/p/Dgflbx9EQOO/
- Format: single image, 1:1. Posted 2026-12-03. Metrics: 34.1K / 166.
- First line: "Love this @jaozolins illustration."
- Rest of caption: one paragraph, 276 characters. Names one book as "an overview of the evidence" and four more "for more on resilience", each with the author's @handle. No emoji or hashtags.
- Media: left half a simple drawing by another artist (a wavy line labelled "YOUR UPS & DOWNS" becomes a key that "WILL OPEN DOORS"). Right half his own three-sentence statement laid out like a screenshot of a text post, starting "Resilience is not about avoiding setbacks."
- Why it works: the claim is three sentences on the image, and the caption does credit and further reading only.

### B. Daily-life photo dump

**7. @haleypham, birthday dump counting backwards** (1.5M followers)
- URL: https://www.instagram.com/p/DgntYNLk9N2/
- Format: carousel, 14 photos, 3:4. Shown as "5 days ago" on 2026-12-12. Metrics: 127.9K / 382.
- First line: "26 to 16 🎈"
- Rest of caption: that is the whole main caption. Each later slide has its own caption, a bare number from "25" down to "16", and the last says "2026 again 🥸". 64 characters in total.
- Media: one birthday photo per age, newest first, so the viewer swipes back in time; then a photo with her partner and a close-up of the bouquet. Slide 1 is the current birthday, full length, holding flowers in the street. No text on any image.
- Why it works: the four-character premise explains the order, and the photos need no further words. The per-slide numbers reward swiping.

**8. @haleypham, trip dump**
- URL: https://www.instagram.com/p/DeKwExHGfB3/
- Format: carousel, 18 slides (17 photos read, one slide not readable logged out), 3:4. Location tag Stockholm, Sweden. Posted 2026-10-06. Metrics: 66.6K / 138.
- Caption, complete: "The summer of Princess cake and Fika!" (37 characters).
- Media: cover is her from behind in a red life vest facing a red wooden barn. Then a couple selfie, a steamboat, a dock, a cottage with a flag, dusk walks, a dinner table, a hotel front at night, friends, a camera-app screenshot left unedited, flowers, two meals, a horse, and a pastry plate last. Portrait and landscape originals are mixed; all are cropped to one 3:4 frame.
- Why it works: the caption names the trip by two small specifics (a cake and a coffee break) and the last slide pays that off.

**9. @mkbhd, news told as a dump** (5.2M followers)
- URL: https://www.instagram.com/p/DgQSOpsltN8/
- Format: carousel, 12 slides (10 photos, 2 videos of 14 to 15 s), 3:4. Posted 2026-11-27. Metrics: 231K / 2.5K.
- Caption, complete: "HQ secured 🤓 Secret is out! Full video is up on YouTube" (55 characters).
- Media: cover is a hand holding a key in front of an office building with a plain text sticker "HQ SECURED." Two consecutive photos are a before and after of one room with stickers "This room sure could use a table in it" and "Much better." The rest are unlabelled details: a stairwell, a dog, material swatches, a screen showing an internet speed test, a table joint, an insect on a hand, a group selfie.
- Why it works: the cover states the news in two words, and three short stickers turn a set of room photos into a small story.

**10. @ali.manno, weekly family dump**
- URL: https://www.instagram.com/p/DNWu_OEB6dP/
- Format: carousel, 18 slides (14 photos, 4 videos of 3 to 7 s), 3:4, with a song attached. Posted 2025-08-14. Metrics: 3.8K / 82.
- First line: "Our past week photo dump."
- Rest of caption: 232 characters in one paragraph. Ties the week to the attached song, points to the last slide ("especially fitting 🤪"), then a blank line and four hashtags (#photodump and three about the song).
- Media: cover is her and her son on a beach, fist in the air. Then sunset groups, fabric swatches, an outdoor film night, friends in matching shirts, kids, shoes from above, a plated dish. No text on images.
- Why it works: the caption gives the swiper a reason to reach the last slide.

**11. @emmachamberlain, lowercase fragment caption (paid partnership)** (13.8M followers)
- URL: https://www.instagram.com/p/DcbZSmmG1-p/
- Format: carousel, 8 studio photos, 4:5. Posted 2026-08-24. Metrics: 355.7K / 936.
- First line: "brunette"
- Rest of caption: three more lowercase lines, 86 characters in all: the product with an @mention, the release date, and "#jcrewpartner" as the disclosure.
- Media: professional studio portraits in three outfits. This is brand work, so it is not a model for media. It is here for the caption: one word about herself first, the commercial facts after, no adjectives.
- Why it works: the first line is about a personal change (hair colour), which is what followers comment on.

### C. Recommendation or review

**12. @alex_delany, slide-by-slide food roundup**
- URL: https://www.instagram.com/p/Deujr--IFki/
- Format: carousel, 13 photos, 3:4. Location tag New York. Posted 2026-10-20. Metrics: 3.4K / 51.
- First line: "These are some of the best things I've eaten in NYC recently, with some thoughts to go along with them. Businesses are tagged in slides and corresponding captions. S'go!"
- Rest of caption: exactly 2,200 characters, the limit, and it stops mid-sentence. After the intro there is one short paragraph per slide in slide order, each naming the dish and tagging the place (10 @mentions), with a blank line between. No emoji or hashtags. Verdicts are flat and specific: "Thin but not TOO thin. CRISPY EDGES." and "Solo at the bar, 5-6 hand rolls." He includes one mild criticism of a well-known restaurant and one home-cooked dish among the restaurants. The text runs out before the last slides because of the limit.
- Media: one close phone photo per dish, taken at the table, no text, nobody posing. Cover is the pancakes his first paragraph is about.
- Why it works: paragraph n matches slide n, so the caption reads as notes on what you are looking at. Opinions are stated as his own taste, with reasons. A comment on the post: "I live for these roundups".

**13. @jackbenedwards, recommendations as a Reel** (collab with @___inklings___)
- URL: https://www.instagram.com/reel/DU3aXH_jTyg/
- Format: Reel, 83 s, 9:16, original audio. Posted 2026-02-17. Metrics: 397.9K / 1.7K.
- First line: "I bought personalised book recommendations for each of the “Wuthering Heights” cast members I interviewed for my podcast — Jacob Elordi, Margot Robbie, and Alison Oliver."
- Rest of caption: 370 characters, two paragraphs. Paragraph 1 ends with an understated question ("I think they went down pretty well…?"). Paragraph 2 points to the full podcast episode. One emoji, no hashtags.
- Media: starts in the middle of the action, with a guest already laughing and reaching for a book, and a centred serif title for the first 3 seconds: "Buying books for the cast of “Wuthering Heights”". Then it alternates between him explaining a pick, with the book cover inset, and the reaction. No running subtitles in the sampled frames. Ends on a card: "Listen to the full interview:" with podcast app icons.
- Why it works: the premise fits in one title line, and each recommendation gets a visible reaction instead of a description.

**14. @marcereads, reading wrap-up**
- URL: https://www.instagram.com/p/DaLO73OiBY5/
- Format: carousel, 8 slides, 4:5 (1080 x 1350). Location tag Edinburgh. Posted 2026-06-29. Metrics: 1.1K / 66.
- First line: "mid year reading wrapped 📚✨"
- Rest of caption: 1,523 characters, all lowercase, blank line between every paragraph. Line 2 is a question ("have you read any of these?"). Then totals, an honest overall verdict ("very few of my reads have truly blown me away"), a dash list of six top books with a half-line reason on two of them, two paragraphs on habits, a closing ask ("tell me what's your favourite book of the year so far below!👇"), and a last line of one hashtag followed by three search phrases separated by "|".
- Media: cover is a photo of the book stacks with two chat-bubble stickers reading "mid year" and "reading wrap-up". Slide 2 "the STATS": 40 books, pages read, hours listened, genre bars, a mood pie. Slides 3 to 8 share one template, a banner title over a grid of covers: "2026 top reads so far", "honourable mentions", then everything read, by format.
- Why it works: best picks come first (slide 3) and the full list after, so a casual swiper gets the answer early. The caption gives opinions the cover grids cannot.

**15. @kenjilopezalt, one photo with a long practical caption** (900K followers)
- URL: https://www.instagram.com/p/DevGrUzBkAg/
- Format: single photo, close to square (2016 x 2128). Posted 2026-10-20. Metrics: 2K / 21.
- First line: "There is some absolutely gorgeous live uni at @uwajimaya right now, as well as Japanese citrus (sudachj and yuzu). They will clean the uni for you so all ya gotta do is season and eat it."
- Rest of caption: about 1,760 characters as displayed, five paragraphs with blank lines. Where to buy it now; how he cooked it, written as prose with quantities ("reduced a half cup of sake to just a tablespoon"); substitutions; why the technique is a current favourite and what he is testing next. No emoji, no hashtags, typos left in.
- Media: one photo of the dish. I did not inspect the image beyond its size.
- Why it works: a tip that is useful today (what is in the shop this week), then a recipe told the way a friend would tell it.

### D. How-to or tutorial carousel

**16. @zephy.fr, numbered drawing guide in two languages**
- URL: https://www.instagram.com/p/DZNZuUXgkfK/
- Format: carousel, 15 slides, 3:4 (2160 x 2880). Posted 2026-06-05. Metrics: 24.8K / 56.
- First line: "How I color my drawings 🌈"
- Rest of caption: 1,241 characters. Line 2 tells French readers to swipe on. One English paragraph (about 520 characters) says who it is for and admits "it's not my favorite part of drawing", so the method is the simplest she knows. The same paragraph in French. A last line of exactly 5 hashtags. 12 emoji, placed at sentence ends.
- Media: cover titled "GUIDE TO DRAWING COLORS" shows the flat drawing, an arrow, the finished drawing and the palette. Slides 2 to 7 are steps with a large circled number and a two-word title: "1 COLOR PALETTE", "2 GRADIENTS", "3 FLAT SHADOW", "4 SATURATION", "5 BASIC LIGHTS", "6 FINAL TOUCH". Every step slide shows the same hand drawing at that stage, with the previous stage small beside it and 2 to 4 handwritten labels of a few words. Slide 8 is a recap grid of all six stages. Slides 9 to 15 repeat the guide in French. Her handle is at the bottom of every slide, and each step has its own pastel background colour.
- Why it works: before and after on the cover, one step per slide, the same subject throughout so the only thing that changes is the step.

**17. @muzenik_, process breakdown** (collab with a second account, @muzenik_tutorials)
- URL: https://www.instagram.com/p/DRANnSVEkvG/
- Format: carousel, 6 slides, about 8:9 (1440 x 1627). Posted 2025-11-13. Metrics: 11.2K / 23.
- First line: "The complete PDF tutorial along with the source file is available on my Patreon."
- Rest of caption: 386 characters, one paragraph, all of it about the paid tutorial, ending with the link in bio. No emoji or hashtags. The caption has been edited; a search-engine copy of the page from earlier began "Swipe for step-by-steps ➡️".
- Media: cover puts a grey rough sketch labelled "10 minutes" next to the finished painting labelled "2 hrs 35 minutes", with the palette and a small arrow. Slide 2 shows stages 1 to 4 in a grid, slide 3 stages 5 and 6, numbered only. Slide 4 is the finished piece with "Step by step PDF tutorial". Slides 5 and 6 list the brushes and sell bundles.
- Why it works: the cover is a before and after with the time each took, which is a claim a viewer can check by swiping. The teaching is in the images; the caption is only an offer.

**18. @muciestudio, how I make my carousels**
- URL: https://www.instagram.com/p/DSKccS1Dwe8/
- Format: carousel, 7 slides, 4:5 (1080 x 1350). Posted 2025-12-12. Metrics: 3.6K / 18.
- First line: "How I edit my carousel photos ✨ swipe for my exact steps!"
- Rest of caption: 914 characters. Says the post answers DMs and comments, adds a "Tips:" paragraph with what is not on the slides (where the decorations come from), promises a Reel, invites questions in the comments. Then three lines holding only ".", 14 hashtags, and a bracketed list of five search phrases. Posted six days before the 5-hashtag cap.
- Media: scrapbook style. Cover: bubble letters "CAROUSEL edit guide!" over a photo collage. Steps appear as sticky notes and Notes-app screenshots: "1. Decide how many slides you want to make", "CALCULATE the width for your canvas" (1080 pixels times the number of slides, height 1350), "Add guides to your canvas", "Design your slides!", and export settings. No closing slide.
- Why it works: exact numbers a reader can copy, and the caption adds a tip instead of repeating the slides.

**19. @cafemaddy, illustrated recipe card** (1M followers)
- URL: https://www.instagram.com/p/DcGt_adjSF2/
- Format: carousel, 10 slides (6 photos, 4 videos of 17 to 36 s), 3:4. Posted 2026-08-16. Metrics: 11K / 69.
- First line: "Frozen tomato noodles 🍅 you guys loved this recipe so much so illustrated it into a recipe card! But maybe I should print it into a real card?"
- Rest of caption: a second paragraph on learning to draw this year and the illustrator who inspired the style, then "#illustration". Each later slide has its own caption of 1 to 8 words ("voila", "the process", "The original video:)"). 535 characters in total, 6 emoji.
- Media: cover is the whole recipe as one hand-drawn card: title, each ingredient drawn and labelled with its amount, the finished bowl, her handle. Then a video of the real dish, ingredients in her hand, the drawing without labels, the drawing in progress on a tablet in a garden and a park, and the original recipe video last.
- Why it works: slide 1 is complete on its own and worth saving. The rest is proof and process for people who keep swiping.

### E. Text-slide carousel

Post 4 above also belongs here.

**20. @sahilbloom, numbered list on plain slides** (1M followers; pinned)
- URL: https://www.instagram.com/p/DIGw23XgWkF/
- Format: carousel, 9 slides, 4:5. Posted 2025-04-06. Metrics: 452K / 1.2K.
- First line: "A powerful excerpt from my 7x NYT bestselling book. Comment BOOK for the link to order it now!"
- Rest of caption: 275 characters. Paragraph 2 repeats the cover text. Last line "#relationships #love #growth".
- Media: white slides, black serif text. Cover: "Over the last year, I asked couples who have been married 50+ years what advice they'd give to their younger selves." then "Here's the relationship advice everyone needs to hear:", one engraving-style drawing of a ring, and a small pill "Swipe for more>>". Slides 2 to 8 carry 25 numbered items, three or four a slide, one or two sentences each ("Never keep score in love."), each with a small drawing. Slide 9 is a photo of a hand holding the book. His handle and the book title sit in small type on every slide.
- Why it works: the cover says where the advice came from (people with 50 years of standing) before it says what it is. Items are short enough to screenshot. The sales line in the caption is his own choice and is not what the slides depend on.

**21. @morgandrinkscoffee, three-slide announcement** (1.3M followers)
- URL: https://www.instagram.com/p/DfVzLsDmgf8/
- Format: carousel, 3 slides, 4:5 (1080 x 1350). Location tag Portland, Oregon. Posted 2026-11-04. Metrics: 9.9K / 269.
- Caption, complete: "For once, I'm entirely speechless. Thank you so so so much." (59 characters).
- Media: slide 1 a portrait holding the book in a rose garden with the words "The New York Times BESTSELLER". Slide 2 a screenshot of the list entry on a white card over a photo. Slide 3 a second portrait with "THANK YOU FOR EVERYTHING."
- Why it works: headline, proof, thanks, one per slide, and a caption that only adds the feeling.

### F. Reels

Posts 3 and 13 above are also Reels.

**22. @elyse_myers, 28-second story to camera**
- URL: https://www.instagram.com/reel/Dd9pF20PPPL/
- Format: Reel, 28 s, 9:16, original audio. Posted 2026-10-01. Metrics: 53.5K / 1.3K.
- Caption, complete: "maybe the red sweater will distract from my rosacea" (51 characters, lowercase, no full stop).
- Media: one handheld take in a red cardigan. She is already moving and talking in the first frame. Small white subtitles sit in the middle of the frame, two to four words at a time: "one time I had someone", "tell me that", "I can't wear red", "my face gets red", later "I'm trying new things". Ends on a laugh. No title, no cover text, no end card.
- Why it works: the story starts on its first word, and the caption is a second joke instead of a summary.

**23. @cafemaddy, recipe Reel in a series**
- URL: https://www.instagram.com/reel/DgEOS91NDW9/
- Format: Reel, 76 s, 9:16, original audio. Posted 2026-11-22. Metrics: 13.1K / 28.
- First line: "(Part 3) Tteokonomiyaki is back :) see part 1 & 2 for DELICIOUS Napa cabbage recipes!"
- Rest of caption: one more paragraph saying who the series is for (people who find a whole cabbage daunting to finish alone). 229 characters, no emoji or hashtags. The recipe is not in the caption.
- Media: 0 to 2 s, her face behind a whole cabbage while large hand-lettered words appear one at a time ("here's", "an entire", "napa cabbage"). 3.5 s, the finished bite with the subtitle "when you live alone". 5 s, the dish name in lettering. Then overhead cooking shots with the full ingredient list on screen (7 lines, starting "3 cups shredded napa") and small subtitles in the lower third. Ends on a bite, her logo and "welcome to Cafe Maddy".
- Why it works: the problem and the finished food are both on screen inside 4 seconds, and the amounts are readable in the video so the caption can stay short.

**24. @blackforager, recipe and announcement to camera** (2.9M followers)
- URL: https://www.instagram.com/reel/DWURPDcEnnX/
- Format: Reel, 179 s (just under the 3-minute recommendation cut-off), 9:16, original audio. Posted 2026-03-25. Metrics: 56.4K / 1.1K.
- First line: "MY BOOK!! COLOR-CHANGING PINE COOKIES! SO MUCH EXCITEMENT IN ONE VIDEO! you can find a link to preorder my book RIGHT NOW in my bio, and it'll arrive on your doorstep on September 22nd!"
- Rest of caption: one more shouted sentence with two emoji, then the publisher handles on their own line. 290 characters, no hashtags.
- Media: she speaks to camera under a pine tree from frame 1. Serif subtitles in the upper third, a few words at a time, with the key word in coloured italics ("Let's make some *pine*", "that *change colors*"). Kitchen steps shot close, a taste test, and her sign-off "Don't die!" as the last subtitle.
- Why it works: the odd promise (cookies that change colour) is spoken and subtitled in the first 4 seconds, and the announcement rides along with a recipe people would watch anyway.

**25. @morgandrinkscoffee, reflective voiceover Reel**
- URL: https://www.instagram.com/reel/DfA3aTUSW_N/
- Format: Reel, 81 s, 9:16, original audio. Posted 2026-10-27. Metrics: 10.9K / 94.
- Caption, complete: "Coffee, for here." and on a second line "Out now wherever you regularly buy books." (60 characters).
- Media (frames described by an image-analysis pass, not by my own viewing): opens on a top-down latte with floral latte art and the subtitle "There is something beautiful", continued at 2 s with "about things that take time". Close shots of beans, espresso, her working at a counter, tasting. Ends on the cup resting on the book, with no text.
- Why it works: a slow essay over close process shots, with the caption kept to the title and where to buy.

**26. @justine_doiron, series finale with thanks** (1.3M followers)
- URL: https://www.instagram.com/reel/DgnEFU3h7ai/
- Format: Reel, 132 s, 9:16, licensed song under a voiceover. Shown as "5 days ago" on 2026-12-12. Metrics: 42.1K / 302.
- First line: "The finale of the 2026 Cookie Advent Calendars 🎄🎄✨"
- Rest of caption: 806 characters. Thanks to people who baked along, the charity result with an @mention, then 21 contributor handles one per line "tagged in order of their cookie appearance", a housekeeping line, and a one-line tease of what comes next. 4 emoji, no hashtags, 22 @mentions.
- Media: first frame is chocolate being poured over honeycomb, no text. At 1 s the subtitle starts: "welcome to part 3 and the final part" then "of the cookie advent calendars that I made this season". Fast kitchen clips with small white subtitles in the lower third, a handwritten day label, bagging the cookies, and a wide last shot with "but if we do it again next year that is up to you".
- Why it works: the best-looking shot comes before any explanation, and the caption does the crediting so the voiceover does not have to.

**27. @sleepy.tofu, screen-recorded tutorial Reel**
- URL: https://www.instagram.com/reel/DWlv-tlEnVQ/
- Format: Reel, 62 s, 9:16, original audio. Posted 2026-04-01. Metrics: 20.6K / 101.
- First line: "you guys have been asking for an in-depth tutorial for my seamless carousels and i am finally here to deliver 🙂‍↕️ i make mine all from scratch in @canva!"
- Rest of caption: 505 characters, all lowercase, one more paragraph (the dimensions used, that the reader can change them, a free template in the bio, "save this for later and let me know how it works for you 🥰"), a blank line, "#canvaai".
- Media: opens on a laptop with one large word of a question on screen. From 1 to 3.5 s a phone mock-up scrolls through her finished carousel on a green grid background with the subtitle "viral scrapbook carousels" then "using just canva?". At 5 s: "let me show you how". Then close screen recordings for each step, subtitles in the upper middle, large section words such as "add texture", and "good luck! :)" at the end.
- Why it works: the finished result is shown in the first 3 seconds as the reason to keep watching, and the caption holds the facts a viewer cannot pause for.

### G. Single photo

**28. @mkbhd, one photo and a four-word caption**
- URL: https://www.instagram.com/p/DdEr7daMzU5/
- Format: single photo, 3:4. Location tag Apple Park Cupertino. Posted 2026-09-09. Metrics: 129.5K / 701.
- Caption, complete: "Shot one OnePlus 15" (19 characters, as written).
- Media: a hand holding an Apple event badge in front of the Apple Park building, handheld phone framing.
- Why it works: the caption is a joke that only works with the photo (a rival phone at the Apple event). The location tag carries the context.

**29. @emmachamberlain, no caption**
- URL: https://www.instagram.com/p/DdWxZPsmhlK/
- Format: single photo, landscape (1527 x 1219). Posted 2026-09-16. Metrics: 534.3K / 797.
- Caption: none. The page shows comments directly under the photo.
- Media: Instagram's automatic description reads "May be an image of swimming and pool."
- Why it is here: the highest like count in the sample has no words at all. A caption is optional on Instagram, and for a pure mood photo silence is a normal choice.

**30. @nedratawwab, news with a personal memory** (1.8M followers; pinned)
- URL: https://www.instagram.com/p/DRh80pDD32S/
- Format: single photo, 3:4. Posted 2025-11-26. Metrics: 15.7K / 669.
- First line: "I'm on the latest episode of @oprahpodcast talking about estrangement."
- Rest of caption: 696 characters, four blocks with blank lines. A childhood memory tied to the news ("kept the last episode on my DVR"); two sentences on the topic and where to watch; the episode title on its own line; one hashtag, the title of her book. One emoji.
- Media: a posed photo of two women at the recording, one holding up her book.
- Why it works: the first sentence is complete news on its own, and the memory makes the reader glad for her before the plug.

**31. @haleypham, one prop carried through many places**
- URL: https://www.instagram.com/p/Df73WypGQXI/
- Format: carousel, 10 photos, 3:4. Location tag Newport, Rhode Island. Posted 2026-11-19. Metrics: 106.8K / 396.
- First line: "CINEMA BABY! out June 1, 2027 🍿"
- Rest of caption: 254 characters, four one-sentence paragraphs with blank lines: what she did ("took a final draft … to the settings it was inspired by"), what she hopes the reader gets, and "Link in my bio to pre-order!".
- Media: in every photo she holds the printed draft, title visible, at a different real location: autumn trees, a mansion front, a gilded room, a portrait gallery, a lighthouse. No text is added to the images; the title is readable because it is on the object.
- Why it works: the repeated prop makes ten photos read as one idea, and it puts the title in the picture without a graphic.

### H. Other posts read

These were read the same way on 2026-12-12 **[direct]** and count as evidence in section 3 only where named there. They are not template sources, because each is an announcement or a promotion more than an everyday post.

- @mosseri, "Profile roadmap 🗓️", 6 slides at 4:5 (slide 1 is a phone mock-up over one line of text, "We are simplifying the profile."), 1,371-character caption, 77.7K / 10.9K, 2025-01-19. https://www.instagram.com/p/DFBmKBBy24A/. Used as a format-fact source.
- @yung_pueblo, TIME100 thanks, 3 slides, about 1,760 characters in several paragraphs, 21.9K / 948, 2025-07-09. https://www.instagram.com/p/DL57ksUMNnp/
- @yung_pueblo with @sahilbloom, event notice, 3 slides at 3:4, "comment “tour”" keyword, 18.2K / 87, 2026-12-02. https://www.instagram.com/p/DgdyxQXmKiC/
- @halfbakedharvest, giveaway photo, 506 characters, "To enter, tag a friend (or friends!) in the comments below", 49.7K / 132.8K, 2026-11-29. https://www.instagram.com/p/DgWVhmbs_g0/. The comment count is the giveaway mechanic, not a response to the writing.
- @smittenkitchen, product news, 852 characters, a colour list one per line, "comment “braiser” and I'll DM the link to you", and a raw URL pasted as the last line, 3.2K / 160, 2025-09-03. https://www.instagram.com/p/DOJTG0oEZJB/
- @houseplantjournal, plant-care notes, 6 slides, 876 characters with a "-" on its own line between paragraphs and 3 hashtags at the end, 766 / 27, 2026-09-09. https://www.instagram.com/p/DdEX7QlEVCj/. A second post in the same form: 1.3K / 34, https://www.instagram.com/p/DeKAOsqEb2W/
- @nedratawwab, newsletter excerpt, 3 slides, 1.3K / 24, 2026-12-01. https://www.instagram.com/p/DgaVXh2FWBO/
- @cafemaddy, illustration post, 4 slides, "substack saw it first :)", 3 hashtags at the end, 11.5K / 46, 2026-03-23. https://www.instagram.com/p/DWPz5oqjVLj/
- @jackbenedwards, home library reveal, 10 photos at 4:5, a pun as line 1 ("glad I brought my library card because I'm checking YOU out"), 106.2K / 566, 2024-11-08. https://www.instagram.com/p/DCHlKcaIjp-/
- @bymariandrew, one portrait with a 162-character caption, 5.6K / 44, 2025-12-31. https://www.instagram.com/p/DS84P3BFW4B/

### I. Low-engagement posts seen only as search-result text

**[secondary: a web search tool returned the text of these public post pages; I did not open them myself.]** They are ordinary accounts' photo dumps and book round-ups, useful as a contrast, not as models. Counts are as the excerpt showed them.

- https://www.instagram.com/p/DblZq-SFNHf/ (@the.jessie.alexis, 2026-08-03): "Life lately through my camera roll:" then a dash list, one line per photo. 45 likes, 4 comments.
- https://www.instagram.com/p/DfDn6XEGWz9/ (@alex.peebles, 2026-10-28): "Recent photo dump !!" then one short line per photo with blank lines between. 43 likes, 1 comment.
- https://www.instagram.com/p/DeM5oQwCVFB/ (@unbox_the_zindagi, 2026-10-07): "Proof that I did have a life in September 😂📸", 5 hashtags, then a comma-separated keyword list. 50 likes, 9 comments.
- https://www.instagram.com/p/DNXqHUBsvzY/ (@anajelusic, 2025-08-15): "📸 dump before I disappear back into my offline bubble for a few months 🫧", then a line of places with flag emoji. 464 likes, 12 comments.
- https://www.instagram.com/p/DfkEIiQuRup/ (@justinsbooknook, 2026-11-10): "October Reading Wrap Up ft: Eight books. Two new favorites.", then one block per book headed "⭐ Title | BUY", "| BORROW" or "| PASS", five "•" spacer lines, 5 hashtags. 484 likes, 3 comments.
- https://www.instagram.com/p/DRvBJZJj5KV/ (@emmahernan, 2025-12-01): "It was about time for a little “Life Lately” dump!" The search snippet gave 68K likes and 1,739 comments. The page would not load for me, so this count is unverified.

What these share with the strong dumps: a first line that names the post as a dump, and one short line per photo. What they do that the strong posts mostly do not: keyword lists and spacer lines at the end.

## 3. Style traits

Counts are over the 31 posts in section 2, groups A to G, unless a line says otherwise. One of the 31 has no caption, so caption counts are out of 30. The sample is small and not random, so read each count as "in this sample".

### Wording

- **Register is a person talking to people who already know them.** Second-person plural and spoken forms are common: "you guys" (posts 19, 27), "y'all" (31), "all ya gotta do" (15), "S'go!" (12), "not gonna lie" (16), "wow wow" (2). Contractions everywhere. Three captions leave obvious typos in (12, 15, 28).
- **Standard sentence case is the majority; deliberate lowercase is a minority style.** 23 of 30 use normal capitals. 6 of 30 write in lowercase (2, 3, 11, 14, 22, 27). One is emoji only.
- **Capitals are used for stress on single words, in 6 of 30** ("HERE", "10 YEARS", "CRISPY EDGES", "DELICIOUS"). One creator writes mostly in capitals as her voice (24).
- **Emoji are sparse.** None in 14 of 30. One to four in 13. Five or more in 2 (both tutorial carousels). One caption is only emoji. Where used, they sit at the end of a line or sentence. 11 of 30 put one on the first line as a marker. None replaces a word, and none is used as a bullet in groups A to G.
- **Exclamation marks appear in about half (16 of 30)**, doubled or tripled in 6. The other half are dry and flat, including the three shortest jokes (11, 22, 28).
- **Sentences are short and plain.** Typical verdict lines: "Pure pleasure." (12), "Fantastic." (12), "Always." (12), "voila" (19). Long sentences appear mainly in the two reflective essays (1, 15).
- **How first lines are built** (30 captions):
  - 12 name the post, like a title: "26 to 16 🎈", "mid year reading wrapped 📚✨", "How I color my drawings 🌈", "Our past week photo dump.", "(Part 3) Tteokonomiyaki is back :)".
  - 5 state news in the creator's own voice: "HQ secured 🤓", "MY BOOK!!", "I'm on the latest episode of …".
  - 3 are a dry aside or fragment: "brunette", "maybe the red sweater will distract from my rosacea", "Shot one OnePlus 15".
  - 2 open on a feeling: "Spiraling at the idea of …", "There's so many wonderfully magical moments of my life that i'll never share online …".
  - 2 say what the creator did or was asked for: "I bought personalised book recommendations for …", "you guys have been asking for …".
  - 2 open with a quotation or a credit, 2 with an offer or sales line, 1 with a tip about what is in a shop now, 1 is emoji only.
- **No first line is a question, and none is a curiosity hook** of the "you won't believe" or "stop scrolling" kind. 0 of 30. Only 3 captions contain a question mark at all (13, 14, 19), and one of those asks on its second line (14).
- **First lines are short.** 21 of 30 open with a line or sentence of 80 characters or fewer, and 13 of those are under 40. Whatever the truncation point is, these fit before it.
- **Opinions are owned.** Recommendation captions say "in my opinion", "my favorite", "for yours truly" (12) and give a reason. Two include a criticism or an admission that most reads were not great (12, 14).

### Structure

- **Caption length follows how much the media already says.**
  - Under 100 characters: 10 of 30. 100 to 500: 9. 500 to 1,000: 7. Over 1,000: 4.
  - Photo dumps (7, 8, 9, 10, 11, 31): 37 to 254 characters, four of six under 90.
  - Photos with a reflection (1, 2): 927 and 778.
  - Reels (8): 51 to 806, median about 260. Three are a single line of about 60 characters.
  - Tutorial carousels (16 to 19): 386 to 1,241.
  - Text-slide carousels (4, 20, 21): 3 to 275. The words are on the slides.
  - Recommendation round-ups (12, 14, 15): 1,523 to 2,200. Here the caption is the content and the photos are plain.
- **Long captions are broken into short paragraphs with a blank line between.** 11 of the 13 captions over 300 characters do this. Two are one unbroken block (1, 17).
- **Lists inside captions are one item per line**, with a dash (14), a name and bracketed gloss (the colour list in group H), or an @handle (26). No caption in groups A to G uses emoji bullets.
- **Most captions end without asking for anything.** 18 of 30 have no request at all: they end on a statement, a joke, a thank-you or a credit. 7 end by pointing somewhere (link in bio 3, a full video or episode elsewhere 3, where to buy 1). 5 ask for a response: a question to answer in the comments (14, 19), an invitation to ask questions (18), "save this for later and let me know how it works" (27), and one comment-a-keyword-for-a-link (20). "Save this" appears once, "share" and "tag a friend" never in groups A to G.
- **Hashtags: most strong posts use none.** 20 of 30 captions have zero. Of the 10 that have any, 5 have one, 2 have three, 1 has four, 1 has five and 1 has fourteen (posted before the cap). All 10 put them on the last line of the main caption, usually after a blank line. None puts a hashtag inside a sentence. Of the 13 posts with 50K or more likes, 11 have none; the two exceptions are a paid-partnership disclosure tag and three topic tags.
- **The hashtags that are used name the topic or the series**: #readingwrapup, #illustration, #photodump, #arttutorial, #houseplantjournal, the creator's own book title. No #explore, #reels or #fyp in any post read.
- **@mentions do real work in 11 of 30**: tagging the place being recommended, crediting a photographer or illustrator, naming collaborators. They are written into the sentence or stacked one per line as credits.
- **Per-slide captions** are used as tiny labels on 2 carousels (7, 19): one to eight words each.
- **Links: nobody pastes a URL in groups A to G.** Link in bio wording appears in 4 (17, 24, 27, 31). One post in group H pastes a raw URL as its last line.

### Media

- **Portrait is the default.** Of 23 feed posts, 11 are 3:4, 7 are 4:5, 2 are square, and 3 are other shapes (one landscape). Phone-photo posts are 3:4 (the camera's shape). Designed slides are mostly 1080 x 1350, which is 4:5 (posts 4, 14, 18, 20, 21). All 8 Reels are 9:16.
- **Carousels are the main feed format: 17 of 23 feed posts.** Slide counts run from 3 to 18, median 10. Photo dumps are the longest (8 to 18, median 14). Tutorials run 6 to 15. Text-slide carousels 3 to 9. Nobody used all 20.
- **Three carousels mix short video clips in** (9, 10, 19), 3 to 36 seconds each.
- **What slide 1 does:**
  - Photo dumps: the creator in the place or occasion, full or three-quarter length, in 5 of 7 (7, 8, 10, 11, 31). The other two open on a hand or a child seen from above.
  - Tutorials: a title plus the finished result on all four. Two show before and after side by side (16, 17). One puts the whole recipe on the cover (19).
  - Text-slide carousels: the claim, or the question plus who it comes from, in under 35 words (4, 20, 21).
  - Round-ups: the best item (12) or a labelled photo of everything (14).
- **Text on images:**
  - Photo dumps carry no added text in 6 of 7. The exception uses three of the app's plain text stickers, eight words at most (9).
  - Tutorial slides: one step per slide, a large number and a two- or three-word step name at the top, the same subject repeated at each stage, two to four short labels. The creator's handle is on the slides in at least 2 of 4 (16, 19).
  - Text-slide carousels: one point per slide, text centred with wide margins, the same background on every slide. 25 to 60 words a slide in post 4; three or four numbered one-liners a slide in post 20.
  - Last slides: a recap grid (16), the thing being sold (17, 20), or simply the last point (4, 18, 21). None of the designed carousels ends with a "follow me" or "share this" slide.
- **What the first second of a Reel does** (8 Reels):
  - The action is already under way in frame 1 in all 8. No Reel starts with a logo, a title card alone or a greeting.
  - Text is on screen by the 1-second mark in all 8: a subtitle (5), a title line (1), a headline card (1), large lettered hook words (2, one of which also has subtitles).
  - First frame subject: the creator's face in 4, a guest's face in 1, a close-up of food or drink in 2, a laptop in 1.
  - The premise or the finished result is shown or said within 5 seconds in all 8 ("Let's make some pine … that change colors", "here's … an entire napa cabbage", the finished carousel scrolling on a phone).
- **Reel subtitles:** 7 of 8 have running burned-in subtitles, a few words at a time. Three place them in the middle or upper part of the frame (22, 24, 27) and four put small subtitles low (3, 23, 25, 26). One uses a coloured italic for the key word (24).
- **Reel length and sound:** 28 to 179 seconds, median about 82. All 8 have the creator's voice; 7 are labelled original audio and 1 lays the voice over a licensed song. None is a lip-sync or a silent clip set to trending audio.
- **Reel endings:** a spoken sign-off phrase in 3 ("Don't die!", "welcome to Cafe Maddy", "good luck! :)"), a pointer card in 1, a product shot in 1, and 3 simply stop on the punchline or last line.
- **Division of work between media and caption:**
  - Media carries it and the caption is a title or an aside: 10 posts (the under-100-character group).
  - Slides or video carry the content and the caption adds why it exists, a tip that is not on the slides, credits or an offer: 16, 17, 18, 19, 20, 23, 26, 27.
  - The caption carries the content and the photos are plain evidence: 1, 12, 15.
  - Only one caption repeats the text of its own cover (20).
- **Photos look like phone photos.** Leaving aside designed slides and illustrations, the brand shoot (11) and three posts built on professional portraits (2, 21, 30), the photos are handheld phone pictures, and one dump leaves a camera-app screenshot in (8).

## 4. Template skeletons

Seven skeletons. Each is abstracted from the numbered posts named under it and from nothing else. Slot sizes are the ranges seen in those posts, not rules. Bracketed slots are optional and say which source post had them.

### T1. Title-line photo dump

- **From:** posts 7, 8, 9, 10, 31. Shortest form: posts 28 and 29 (one photo; four words or none).
- **Suits:** everyday experiences. A week, a trip, a birthday, a move, a small piece of news.
- **Media:** 8 to 18 phone photos, all 3:4, no added text.
  1. Cover: you in the place or at the occasion, whole figure or back view, something readable at thumbnail size (7, 8, 10, 31). Or one object in a hand that states the news (9).
  2. Middle: alternate people, place, food and one odd detail. Keep one imperfect or funny frame (the unedited camera screenshot in 8, the insect in 9).
  3. [A before and after pair on neighbouring slides (9).]
  4. Last slide: the thing the caption named, or a quiet close-up (the pastry plate in 8, the bouquet in 7).
  5. [Up to three plain text stickers of eight words or fewer where a photo needs a line (9).]
  6. [Per-slide captions of one to three words (7).]
  7. [An ordering rule that the title explains: newest to oldest (7), or the same prop in every photo (31).]
- **Caption:** one line of 10 to 60 characters (7, 8, 9). Two of the five add two to four short sentences, 230 to 255 characters in all (10, 31).
  1. A title built from one or two specifics of the period, not the word "dump": "26 to 16 🎈", "The summer of Princess cake and Fika!", "HQ secured 🤓".
  2. [One sentence pointing at a particular slide (10) or to the full story elsewhere (9).]
  3. No hashtags (4 of 5). [One closing line of up to four topic tags (10).]

### T2. Photos with a reflection

- **From:** posts 1, 2, 30.
- **Suits:** personal reflection, a milestone, an opinion about your own life.
- **Media:** either ordinary unposed photos from the same weeks (1: 18 slides), or the milestone itself (2: cover image, proof screenshot, second portrait, the wider group; 30: one photo).
  1. Cover: the fact, if there is one (2, 30). If there is none, an everyday frame that is not a posed portrait (1).
  2. No text added to photos.
- **Caption:** about 700 to 950 characters.
  1. First sentence: the news in plain words (2, 30), or the uncomfortable thought stated straight (1).
  2. One concrete memory or detail from your own life, one or two sentences ("silly little videos in my bedroom", "kept the last episode on my DVR").
  3. The turn: what it means to you or what you have decided. Name the unflattering part (envy, FOMO, effort) if there is one (1).
  4. Last line small: a joke at your own expense (2) or a plain resolve (1).
  5. [Credit lines, one per line, emoji as the label (2).]
  6. Blank lines between paragraphs (2, 30) or one block (1). No hashtags (1, 2) or one (30). No request.

### T3. One-claim text carousel

- **From:** posts 4 and 20. One-image form: post 6. Three-slide form: post 21.
- **Suits:** opinions and commentary, a lesson, a list of advice gathered from somewhere.
- **Media:** 3 to 9 slides at 4:5 (1080 x 1350), one background throughout.
  1. Cover: the claim in six words or fewer over a clear photo of you (4), or the question plus where the answers come from (20). One extra line giving your standing to say it ("a timely reminder from a fitness coach who values science").
  2. Scope slide: what the claim covers, as a short list (4).
  3. Point slides, one idea each, 25 to 60 words, centred: an example with a number, then a one-line consequence (4). List form: three or four numbered one- or two-sentence items a slide (20).
  4. A slide that widens the point to the reader's own life (4).
  5. [Source slide: a table or citation (4).]
  6. Close: two sentences, the claim restated as a value (4). [Or a photo of the related thing (20).]
- **Caption:** short, because the slides hold the words.
  1. A few emoji and nothing else (4), or one line of feeling (21), or one or two lines of context (20).
  2. [Credits and further reading with @handles (6).]
  3. [One closing line of up to three topic tags (20).]

### T4. Numbered how-to carousel

- **From:** posts 16, 17, 18, 19.
- **Suits:** how-tos and hobbies. A drawing method, an editing workflow, a recipe.
- **Media:** 6 to 15 slides, one shape.
  1. Cover: a title ("Guide to …", "… edit guide!") plus the finished result. Before and after side by side if you have both (16, 17), with the time each took if that is the point (17).
  2. Step slides: one step per slide, a large number and a two- or three-word step name at the top, the same subject shown at that stage, two to four short labels (16). Screenshots with a one-line instruction work the same way (18). Give exact numbers (18: canvas width and height).
  3. [Recap slide: every stage in one grid (16).]
  4. [Tools slide (17).]
  5. Your handle small on the slides (16, 19).
  6. Card form: put the whole method on slide 1 as one illustrated card, then follow with the real result and the making-of (19).
- **Caption:** 380 to 1,250 characters.
  1. Line 1: the title again in your own voice plus one emoji: "How I color my drawings 🌈", "How I edit my carousel photos ✨ swipe for my exact steps!".
  2. Why this exists: people asked (18, 19), or who it is for and an honest admission (16: it is not her favourite part).
  3. One tip that is not on the slides (18).
  4. [An invitation to ask questions in the comments (18), or a real question to the reader (19).]
  5. Last line: one to five tags naming the topic (16, 19).

### T5. Slide-by-slide roundup

- **From:** posts 12 and 14. One-photo form: post 15.
- **Suits:** recommendations and reviews. Places to eat, books read, things bought.
- **Media:** 8 to 13 slides.
  1. Photo form (12): one close phone photo per item, 3:4, no text, in the order the caption discusses them. Cover is the item you feel strongest about.
  2. Designed form (14): cover is a labelled photo of everything; slide 2 the numbers; then "top picks" before "everything else", each a banner title over a grid.
- **Caption:** 1,500 to 2,200 characters. Watch the 2,200 limit (12 ran out mid-sentence).
  1. Line 1: what the list is and the period it covers ("some of the best things I've eaten in NYC recently", "mid year reading wrapped").
  2. [Line 2: a question to the reader (14).]
  3. One short paragraph per item, in slide order, blank line between: the name, the @handle of the place or person, your verdict as your own taste, one reason in concrete words. Two to five sentences.
  4. At least one caveat or disappointment somewhere (12, 14).
  5. [An item that breaks the pattern, such as something you made at home (12).]
  6. End on the last item (12) or ask for the reader's own pick (14).
  7. No hashtags (12) or one (14).
  8. One-photo form (15): what is good right now and where, how you used it with quantities in prose, substitutions, what you are trying next.

### T6. Talk-to-camera Reel

- **From:** posts 3, 13, 22, 24.
- **Suits:** opinions and commentary, a short personal story, recommendations with a reaction.
- **Reel beats:** 28 to 180 seconds, 9:16, your own voice.
  1. 0 to 1 s: already talking, face in frame. The topic is readable at once as a subtitle (22, 24), a one-line title (13) or a headline card (3). No greeting.
  2. 1 to 5 s: the premise or the odd promise in one sentence ("Let's make some pine cookies that change colors").
  3. Middle: the story or argument, cut tight. Show what you are reacting to as screenshots or inserts (3). For recommendations, show each pick and then the reaction to it (13).
  4. End: the punchline (22), a sign-off phrase you always use (24), or one card saying where the full version is (13). No recap.
  5. Subtitles a few words at a time, in the middle or upper part of the frame (22, 24).
- **Caption:**
  1. Short form: one line under 65 characters that is a second joke or the sentence you want remembered (22, 3).
  2. Longer form, 290 to 370 characters: what you did in one sentence, then where the rest is (13, 24).
  3. No hashtags (4 of 4).

### T7. Voiceover process Reel

- **From:** posts 23, 25, 26, 27.
- **Suits:** how-tos, recipes, crafts, a process you want to show.
- **Reel beats:** 60 to 135 seconds, 9:16, voiceover with subtitles.
  1. 0 to 1 s: the best-looking shot (26, 25) or the problem as an object in frame (23: a whole cabbage).
  2. 1 to 5 s: say what this is and show the finished result ("here's how to finish an entire napa cabbage"; the finished carousel scrolling on a phone with "using just canva? let me show you how").
  3. Steps: close overhead or screen shots, one per step, a subtitle line for each. Put amounts or settings on screen as a list (23) so the caption does not need them.
  4. [Large section words between steps (27).]
  5. End: the finished thing in use, then a short sign-off ("good luck! :)", "welcome to Cafe Maddy").
- **Caption:** 60 to 810 characters.
  1. Line 1: the name of the thing, and the part number if it is a series: "(Part 3) Tteokonomiyaki is back :)", "The finale of the 2026 Cookie Advent Calendars 🎄🎄✨".
  2. One paragraph: who it is for or why you made it (23, 27).
  3. Facts a viewer cannot pause for: dimensions, where the template is (27). Credits, one @handle per line (26).
  4. [A request to save and report back (27 only).]
  5. No hashtags (3 of 4) or one (27).

## Not verified

Format facts I could not confirm on an official page:

- How many caption characters show before "more" in feed. The only official "125" is an ad-copy recommendation.
- The profile grid thumbnail ratio, and how a 9:16 Reel cover or a 4:5 post is cropped on the grid. Mosseri's roadmap post confirms a tall grid and adjustable thumbnails but gives no ratio.
- Mosseri's statement that 3:4 photos are supported: read through The Verge, not on Threads. The help centre range "1.91:1 and 3:4" was read directly and agrees.
- The in-app alt text length. The API allows 1,000 characters.
- The in-app limit on @mentions in a caption. The API says 20; one caption read had 22.
- An official statement that a URL typed in a caption is not clickable.
- Whether the Reels linking feature announced by @creators in August 2025 still exists for ordinary accounts.
- Whether per-slide captions are available to every account.
- The Meta email on the 5-hashtag cap was read only as reposted by a third-party account. The help centre confirms the cap itself. I did not test what the app does with a sixth hashtag.
- Mosseri's remark that hashtags do not significantly increase reach was read in a podcast transcript on a third-party site, not heard.
- Safe-zone percentages come from the Meta Ads Guide and are published for ads. I found no official safe-zone page for organic Reels.

Limits of the post evidence:

- Logged-out pages show likes and comments only. Views, saves, shares, reposts and reach are unknown, so "strong engagement" here means a high visible like count. I did not compare likes with follower counts, and creators can hide like counts.
- The embed endpoint (`/embed/captioned/`) returned HTTP 429 or a login redirect from this machine, and profile pages returned 429 in the browser. Post pages loaded. Profile pages were read through a page-fetch tool instead.
- Reel audio was not listened to. Spoken content is known only from burned-in subtitles in 10 sampled frames per Reel, so the middle of each Reel is thinly covered.
- Slide descriptions for posts 5, 6, 8, 9, 10, 11, 17, 18, 25, 28, 30 and 31 come from an image-analysis tool run on the downloaded slides. I viewed the slides or frames myself for posts 1, 2, 3, 4, 7, 12, 13, 14, 16, 19, 20, 21, 22, 23, 24, 26 and 27. The images of posts 15 and 29 were not inspected. One slide of post 8 and the video slides of posts 9, 10 and 19 were not viewed.
- Two unrelated captions (post 15 and the @yung_pueblo post in group H) both measured 1,760 characters as displayed. That may be a coincidence or a display limit I did not identify, so treat those two lengths as approximate. Post 12's 2,200 is corroborated by a second copy of the page that ends on the same words.
- The sample is not random. It was built from creators I could name, their pinned and recent posts, and web-search hits. It is English-language, mostly US and UK, heavy on food and books, and mostly accounts with hundreds of thousands of followers or more. Many of the highest counts belong to people who are famous elsewhere. Section 3 counts describe these 31 posts and should not be read as platform-wide rates.
- Several strong posts promote the creator's own book or product (2, 13, 20, 21, 24, 25, 30, 31), and post 11 is paid brand work. I kept them for structure and wording and said so on each.
- The six posts in group I were read as search-result text only. The @emmahernan like and comment counts come from a search snippet and could not be checked.
- I found no real example of a few kinds the brief names: a plain product review by a non-famous individual with a high like count, and an opinion post about something outside the creator's own field. Post 3 is the nearest to the second.
- Stories were out of scope and were not looked at.
