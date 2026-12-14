# Pinterest: research notes for the social-post-writer reference

Observed on 2026-12-12 from an orb, without signing in to Pinterest.

## How to read these notes

Every item carries one of three labels.

- **[D] Read directly.** I read it on Pinterest itself or on a Pinterest-owned site: the public pin page `https://www.pinterest.com/pin/<id>/` and the data embedded in its HTML, Pinterest's public embed endpoint `widgets.pinterest.com/v3/pidgets/`, `help.pinterest.com`, `business.pinterest.com`, `create.pinterest.com`, `newsroom.pinterest.com`, `community.pinterest.biz`, and Pinterest's published API description on GitHub.
- **[S] Secondary.** A third party quoted or reported it. The URL of that source is given.
- **[A] General creator advice.** Marketing or tooling sites. Not evidence of how Pins are made.

Three access limits shape everything below.

- **Search pages are behind a login wall.** A logged-out search for "easy weeknight dinner" renders the first row of results and then covers the page with a sign-in dialog. I did not dismiss or get around it. I therefore have no evidence about which Pins rank at the top of search. Strong Pins were found another way: through boards that Pinterest's own editorial accounts curate, through Pins that Pinterest's creator guidance links to as examples, and through public boards of ordinary users found by web search.
- **Metrics come from the page data, not from rendered counters.** The rendered logged-out pin page was also covered by the sign-in dialog in my browser. The numbers below are the values in the pin page's embedded JSON and in the embed endpoint: `aggregated_stats.saves`, `repin_count`, `reaction_counts`, `comment_count`, `share_count`. They are exact integers as Pinterest returns them. Pinterest's own UI would round them (for example `7.7k Saves`).
- **Saves are counted across every copy of an image.** `saves` is an aggregate for the image, across all boards it was saved to. `repin_count` is for one copy only. Most Pins below were reached through someone's saved copy, so the board and date recorded are those of that copy unless the entry says "creator's own copy". The title and description are also those of the copy I opened; a saver can leave them empty.

Scratch scripts, the cached JSON for 65 Pins and the downloaded images are in `.amp/in/orb-backup/pin/` (`scripts/`, `data/rec/`, `data/det/`, `data/img/`, `data/sheets/`).

## 1. Format facts

"Official" means help.pinterest.com, business.pinterest.com, create.pinterest.com, newsroom.pinterest.com, policy.pinterest.com, developers.pinterest.com, Pinterest's `api-description` repository, or a Pinterest staff account on community.pinterest.biz.

### Title

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Title length | 100 characters max | Hard | https://help.pinterest.com/en/article/review-pin-specs [D]; API `PinCreate.title maxLength: 100` in https://raw.githubusercontent.com/pinterest/api-description/main/v5/openapi.yaml [D] | Yes |
| Title characters shown in the feed | "Depending on the device, the first 40 characters may show in people's feeds." | Behaviour, device-dependent | https://help.pinterest.com/en/business/article/pinterest-product-specs [D] | Yes |
| Same, second wording | "The first 40 are most likely to show for people on the platform." | Behaviour | https://business.pinterest.com/creative-best-practices/ [D] | Yes |
| Double-byte languages (Chinese, Japanese, Korean, Arabic and others) | Only the first 30 characters show in feeds | Behaviour | Product specs page above [D] | Yes |
| Is a title required | No. "If a title is not entered and no rich Pin title exists, nothing will show in its place in the home feed." | Behaviour | Product specs page above [D] | Yes |
| Where the title shows | In the home feed and the search feed, when entered | Behaviour | Product specs page above [D] | Yes |
| What a good title does | Leads with the main topic, uses search-relevant phrasing, is specific about the angle or benefit, is natural and easy to read, matches the content | Recommendation | https://create.pinterest.com/blog/pinterest-seo-tips/ (dated November 20, 2026) [D] | Yes |

Your list was right about 100 characters. The new fact is the 40-character feed cut-off (30 for double-byte scripts). It appears on the ad-spec pages; the specs say standard image and video ads "can be used in paid ad campaigns or to generate organic impressions", so I treat it as applying to ordinary Pins too, but the organic spec page itself does not repeat it.

### Description

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Description length | Up to 800 characters | Hard | https://help.pinterest.com/en/article/review-pin-specs [D]; API `maxLength: 800` [D] | Yes |
| Visibility | "Descriptions do not appear when viewing the Pin in the home feed or search feed." They show when the Pin is opened | Behaviour | Pin specs page [D] | Yes |
| What it is for | "Descriptions are used by our algorithm to determine relevance for delivery. We recommend entering a description to help get your Pin or ad in front of the right audience." | Recommendation | Pin specs page [D] | Yes |
| Keyword guidance | "It's not about adding as many keywords as possible. It's about choosing the ones that are most specific and descriptive of your content." Titles and descriptions should "spell out what the Pin is, who it's for and when to use it" | Recommendation | https://create.pinterest.com/blog/pinterest-seo-tips/ [D] | Yes |
| Keyword stuffing | "'stuffing' irrelevant keywords" is listed as a dishonest tactic | Policy | https://policy.pinterest.com/en/community-guidelines (last updated November 2026) [D] | Yes |
| Ingredients and instructions | "Add a title and description to your Pins, list ingredients or instructions, in addition to relevant topic tags." | Recommendation | https://create.pinterest.com/en-us/product-features/how-to-create-pins [D] | Yes |
| Save call to action | "Engage your audience by including a call to action for them to save and follow. The more your ideas are saved, the more you will show up across Pinterest." | Recommendation | Same page [D] | Yes |

Your list was right. Nothing to correct.

### Alt text

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Alt text length | 500 characters max | Hard | https://help.pinterest.com/en/business/article/add-alternative-text-to-your-pins [D]; API `alt_text maxLength: 500` [D] | Yes |
| Where it is entered | Under "More options" (web) or "Advanced Settings" (app) when creating or editing a Pin | Behaviour | Same help page [D] | Yes |
| Which Pins | "At this time, you can only add alternative text to standard Pins or video Pins." | Hard | Same help page [D] | Yes |
| Who sees it | "Alternative text descriptions will only be read to people using a screen reader." | Behaviour | Same help page [D] | Yes |
| What to write | "explain what people can see in the Pin" | Recommendation | Same help page [D] | Yes |
| Keywords in alt text | Pinterest's creator SEO guide says to work keywords into "titles, descriptions, image names and even your descriptive alt text", while keeping them "truly relevant" | Recommendation | https://create.pinterest.com/blog/seo-best-practices/ (dated July 16, 2025) [D] | Yes |

The 500 limit is now confirmed on the help centre, not only in the API. When a creator leaves alt text empty, Pinterest generates its own: the page data carries an `auto_alt_text` / `seoAltText` field with machine captions such as "a pan filled with cheese and spinach on top of a blue table next to bread" [D]. None of the Pins in section 2 had a creator-written `alt_text` in the data I could read.

### Image ratio, size and file

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Recommended image ratio and size | "We recommend a 2:3 aspect ratio (1000 x 1500 pixels) for images" | Recommendation | https://create.pinterest.com/en-us/product-features/how-to-create-pins [D]; https://create.pinterest.com/faq/ [D]; https://business.pinterest.com/creative-best-practices/ [D] | Yes |
| Taller than 2:3 | "Pins with an aspect ratio greater than 2:3 might get cut off in people's feeds." | Behaviour | https://help.pinterest.com/en/business/article/pinterest-product-specs [D] | Yes |
| Ratios offered by the in-app crop tool | 9:16, 2:3, 3:4, 4:5, 1:1 | Hard (tool options) | https://help.pinterest.com/en/article/design-a-pin [D]; how-to-create-pins page [D] | Yes |
| Ratios offered by the web canvas tool | 2:1, 16:9, 3:2, 4:3, 5:4 or 1:1, in landscape or portrait | Hard (tool options) | https://help.pinterest.com/en/article/design-a-pin [D] | Yes |
| Why vertical | "Fully vertical images and videos get more engagement." "Most of your Pinterest audience is on their mobile device" | Recommendation | how-to-create-pins page [D] | Yes |
| File types | BMP, JPEG, PNG, TIFF, WEBP | Hard | https://help.pinterest.com/en/article/review-pin-specs [D] | Yes |
| File size | 20 MB max on web. "1 GB recommended" on Android and iOS | Hard on web | Pin specs page [D] | Yes |
| Colour | Uploads are converted to 8-bit RGB JPEG. Custom colour profiles are not supported. Upload PNG in sRGB to avoid quality loss | Behaviour | Product specs page [D] | Yes |
| White or black backgrounds | In the home feed Pinterest lays a faint tint over image Pins with near-white backgrounds (4% black, light mode) or near-black backgrounds (10% white, dark mode). Not applied to video | Behaviour | Pin specs page [D] | Yes |

The 2:3 ratio and 1000 x 1500 size are confirmed as a recommendation, not a requirement. No minimum pixel size is published on the pages I read.

### Text on the image (overlay)

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Text added with Pinterest's own editor | "Textbox character count: 250 characters max" | Hard, for the in-editor text box | https://help.pinterest.com/en/article/review-pin-specs [D] | Yes |
| Text baked into an uploaded image | No published limit | — | Not stated on any official page I read | — |
| Safe zones | Keep text and other elements inside: top 270 px, left 65 px, right 195 px, bottom 790 px | Recommendation | Pin specs page, listed for both image and video Pins [D] | Yes |
| Layout | "Stack your story": visuals in the middle, "text overlay with key messaging at the top and extra details at the bottom" | Recommendation, written for ads | https://business.pinterest.com/creative-best-practices/ [D] | Yes |
| Word count | "Text overlay: Limited to no more than 10 words. Font must be legible." | Hard, but only for Quiz ads and Showcase ads | Product specs page [D] | Yes |
| Editor options | Font style, size, alignment, colour and highlight; several text boxes; per-text timing on video | Tool options | https://help.pinterest.com/en/article/design-a-pin [D] | Yes |
| Video | "try text overlay instead of title cards for a more cohesive viewing experience" | Recommendation | how-to-create-pins page [D] | Yes |
| Watermarks | "Remove watermarks/logos from other platforms and be conscious of safe zones." | Recommendation | https://create.pinterest.com/faq/ [D] | Yes |
| Logo | "Your logo or brand name should be clearly visible on every ad" | Recommendation, for ads and brands only | creative-best-practices page [D] | Yes |
| Three to eight words, top band safest | A headline of "roughly three to eight words", placed in a top band, centre with a scrim, or bottom third with a gradient | — | https://pinpinterest.com/blog/pinterest-pin-text-overlay [A] | No |

Not confirmed: Pinterest does not state the canvas size that the safe-zone pixel values refer to. The same page recommends 1080 x 1920 for full-screen video, so that is the likely canvas, but that is my inference. The bottom value of 790 px on the organic page differs from 440 px on the Idea ad spec; both are as published.

There is no official word limit for overlay text on an ordinary Pin. The "10 words" rule exists only for two paid formats.

### Video

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Length | Minimum 4 seconds, maximum 5 minutes | Hard | https://help.pinterest.com/en/article/review-pin-specs [D] | Yes |
| Length, ad spec | Minimum 4 seconds, maximum 15 minutes; "Recommended length for video ads: 6 to 15 seconds" | Hard and recommendation, for standard width video ads | Product specs page [D] | Yes |
| Ideal length for creators | "keep the content short and sweet, with an ideal length of between 45 to 90 seconds" | Recommendation | how-to-create-pins page [D] | Yes |
| Opening | "make sure your first 10 seconds count. Start your video with a takeaway or useful tip, which could be in the form of a captivating image or final product reveal, instead of a long intro" | Recommendation | Same page [D] | Yes |
| Ratio | 9:16 or 1080 x 1920 recommended for full-screen video. Also allowed: 1:2, 2:3, 3:4, 4:5, 1:1 | Recommendation and options | Pin specs page [D] | Yes |
| File | .MP4 or .M4V on web; .MP4, .MOV or .M4V in the apps. H.264 or H.265 | Hard | Pin specs page [D] | Yes |
| Cover | The creator picks a cover (thumbnail) for a video Pin. "Think: original, positive, relevant, actionable." | Tool and recommendation | https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video [D]; how-to-create-pins page [D] | Yes |
| Player controls | "leave some space at the top and bottom of your video as a video player control bar will display across at the bottom and settings icon at the top" | Recommendation | how-to-create-pins page [D] | Yes |
| In-app extras | Music, stickers, @mention sticker, effects, voiceover. Stickers are app-only | Tool options | how-to-create-pins page [D] | Yes |
| Download | Viewers can download full-screen (9:16) video Pins with a username watermark if the creator leaves the setting on | Behaviour | create-a-pin help page [D] | Yes |

Your list was right about 4 seconds to 5 minutes. The additions are the 45 to 90 second ideal and the 15-minute figure on the ad spec, which is a different number for a different surface.

### Pin formats: image, video, multi-image, carousel, collage

| Format | What it is | Limits | Source | Official |
| --- | --- | --- | --- | --- |
| Standard image Pin | One image | See image rows above | Pin specs page [D] | Yes |
| Video Pin | One video, or several clips and photos stitched into one video in the app | See video rows above | Pin specs page [D]; create-a-pin help page [D] | Yes |
| Several files uploaded on the web | "You can select up to 10 images. Each image will create a new Pin." They do not become one Pin | Hard | https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video [D] | Yes |
| Several files chosen in the app | The app asks whether to make "an individual Pin for each selection" or "a stitched video, which will combine all your photos and videos into one clip" | Behaviour | Same page [D] | Yes |
| Carousel | "A carousel is a Pin with multiple cards." 2 to 5 static images, ratio 1:1 or 2:3, swiped in the feed. Created through the business Pin builder or bulk editor. Can be published as an "organic carousel" | Hard | https://help.pinterest.com/en/business/article/create-a-carousel [D]; product specs page [D]; API `multiple_image_urls` `minItems: 2, maxItems: 5` [D] | Yes |
| Collage | Cut-outs from Pins or camera-roll photos arranged in the collage composer, with optional text, drawing and background colour, then published as a Pin. After publishing only "minor details like the title and whether it can be remixed" can be edited | Behaviour | https://help.pinterest.com/en/article/create-a-collage [D]; https://newsroom.pinterest.com/news/introducing-new-ways-to-create-and-share-collages (September 24, 2024) [D] | Yes |
| Idea Pin (multi-page) | No longer a separate format to create. "We've recently simplified our organic Pin formats to image or video Pins." | Behaviour | https://developers.pinterest.com/docs/work-with-organic-content-and-users/create-boards-and-pins [D] | Yes |

Observed [D]: older multi-page Pins still exist and still play page by page. Their page data carries a `storyPinData` object with a list of pages, each holding a video or image block and often an on-page text block. Two examples are in section 2 (18 pages and 10 pages). A new creator cannot make this format as such; the nearest thing today is a stitched video or a carousel.

Reread on 2026-12-13 [D]: the help page says "Anyone with a Pinterest business account who's in an ad market can create a carousel in Ads Manager or the bulk editor", that carousels "can only be created using a desktop device", and that a Pin with several images or videos on a mobile device is made as a video Pin. It names no route for a personal account.

### Links

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Is a link required | No. "Link: If you have one, add a link to give people on Pinterest a place to learn more." | Optional | https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video [D] | Yes |
| Link length | 2048 characters | Hard, API | API `link maxLength: 2048` [D] | Yes |
| Shorteners and redirects | "When possible, link directly to the source. Since we don't allow certain redirects or URL shorteners, this is the best way to make sure your links work properly." | Hard for some services; Pinterest does not list which | https://help.pinterest.com/en/article/fix-a-broken-link [D] | Yes |
| "No surprises" | "Pinners should be able to reasonably anticipate where your link will take them." Excessive redirection and abused shorteners "may be blocked" | Policy | https://policy.pinterest.com/en/community-guidelines [D] | Yes |
| When the "Visit site" button shows | Shown prominently "when there's a clear content match between a Pin and the landing page it links to". Otherwise the link moves into the "…" menu: 404 pages, mismatched content, slow pages, unsafe pages | Behaviour | https://create.pinterest.com/blog/pin-link-update (April 16, 2025) [D] | Yes |
| Landing page speed | Should load in under 4 seconds | Recommendation | Same post [D]; https://help.pinterest.com/en/business/article/pin-performance-and-distribution [D] | Yes |
| Product tags | Up to five product tags per Pin | Hard | https://help.pinterest.com/en/guide/guide-to-creating-pins [D] | Yes |
| Can a link be changed later | Yes, on Pins you created. The image, video and audio cannot be changed after publishing | Behaviour | fix-a-broken-link page [D]; guide-to-creating-pins [D] | Yes |

### Hashtags

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Are hashtags allowed | Yes. The app steps say "Write a description of your Pin (you can also include hashtags)". The web steps do not mention them. There is no hashtag field | Allowed | https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video [D] | Yes |
| Do they do anything | "We recommend replacing hashtags with words that can help with discoverability (or are relevant and accurate to the final URL). Hashtags will no longer return results of the hashtag, but rather show the search query without the #." | Staff answer, October 16, 2023 | Account "PinterestIvy" at https://community.pinterest.biz/t/are-hashtags-allowed-in-the-pin-description/2511 [D] | Yes (staff forum answer) |
| Current SEO guidance | The November 20, 2026 SEO post talks about titles, descriptions and search-relevant phrasing and does not mention hashtags | Absence | https://create.pinterest.com/blog/pinterest-seo-tips/ [D] | Yes |
| Launch in 2017 | Pinterest announced working hashtags on September 26, 2017 | History | Reported by https://auuptools.com/blog/pinterest-hashtags [S]; I did not open the newsroom archive page | No |
| Second staff statement, 2024 | A Portuguese-language staff answer of January 25, 2024 says hashtags are no longer preferred because the method was abused for spam | Translation by the secondary source | https://pindepth.com/blog/pinterest-hashtags [S] | No |
| Recommended count | Pinterest gives none. "3 to 5" style counts are community advice | — | https://pindepth.com/blog/pinterest-hashtags [A] | No |

Observed [D]: on a pin page a hashtag in the description renders as a link to an ordinary keyword search, for example `#food` links to `/search/pins/?q=food` (seen on https://www.pinterest.com/pin/409546159863241261/). That matches the staff statement. In practice a hashtag in 2026 is a keyword with a `#` in front of it. I found no Pinterest statement that hashtags hurt or help distribution.

### Boards

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Board at publish time | The web steps treat it as a choice ("If you'd like to add your Pin to a board"). The API requires `board_id` unless the Pin is ad-only | Behaviour | create-a-pin help page [D]; API `PinCreate` [D] | Yes |
| Role in distribution | "Everything about a Pin, even the board it's saved to, provides more context so that people on Pinterest can better discover your content." | Recommendation | https://create.pinterest.com/en-us/product-features/how-to-create-pins [D] | Yes |
| Board text and search | "Board names, descriptions and categories all impact how your content shows up in Pinterest search results, in addition to the recommendations that are made. So the more specific, the better." | Behaviour | https://create.pinterest.com/product-features/how-to-create-boards [D] | Yes |
| Naming | "Give boards clear and descriptive titles such as 'Easy No-bake Dinners' to help with search." | Recommendation | https://business.pinterest.com/how-to-make-pins [D] | Yes |
| Focus | One clear theme per board, reflected in the name. "Start with at least 6 to 8 relevant Pins"; "20 Pins paints a fuller, richer picture" | Recommendation | how-to-create-boards page [D] | Yes |
| Sections | Sub-themes inside a board. Closely related boards can be merged, one becoming a section | Tool | how-to-create-boards page [D] | Yes |
| Secret and group boards | A board can be secret (owner and collaborators only) or have collaborators | Tool | how-to-create-boards page [D]; https://help.pinterest.com/en/article/create-a-board [D] | Yes |
| Board name length | Not published on the help pages I read. The API `BoardCreate.name` has no `maxLength` | Not confirmed | https://help.pinterest.com/en/article/create-a-board [D]; API [D] | — |
| Board description length | Not published on the pages I read. The API field has no `maxLength` | Not confirmed | Same | — |

### Topic tags

| Fact | Value | Hard limit or recommendation | Source | Official |
| --- | --- | --- | --- | --- |
| Count | "You can add up to 10 related topics to help people searching for similar ideas find your Pin." | Hard | create-a-pin help page [D] | Yes |
| How | Searched for and selected from Pinterest's own topic list while publishing. Not free text | Behaviour | https://create.pinterest.com/en-us/product-features/how-to-create-pins [D] | Yes |
| Visibility | "People won't see your tagged topics." | Behaviour | Same page [D] | Yes |
| After publishing | The performance guide says to add topic tags "during the publishing process" for new Pins and to edit titles, descriptions and boards on old ones. It does not say tags can be added later | Not confirmed either way | https://help.pinterest.com/en/business/article/pin-performance-and-distribution [D] | Yes |

### Other publishing facts

| Fact | Value | Source | Official |
| --- | --- | --- | --- |
| What Pinterest calls itself | "Pinterest is a visual search engine." "Pinterest is a search engine for inspiration and new ideas." | https://create.pinterest.com/blog/pinterest-seo-tips/ [D]; how-to-create-pins page [D] | Yes |
| Strongest signal | "the strongest metric to measure how people are engaging with a Pin—and how an idea is resonating with people—is saves" | https://business.pinterest.com/blog/beginner-pinterest-content-guide [D] | Yes |
| Shelf life | "There's no set engagement window for Pins, so it's possible that a Pin can gain engagement hours, days, months, or even years after it's first published." | https://help.pinterest.com/en/business/article/pin-performance-and-distribution [D] | Yes |
| Where Pins surface | Home feed, search, related Pins, shopping | https://business.pinterest.com/how-to-make-pins [D] | Yes |
| Cadence | "Create new original Pins at least once a week" | Same page [D] | Yes |
| Scheduling | Business accounts can schedule up to 30 days ahead | create-a-pin help page [D] | Yes |
| AI label | A "Mark as AI-Modified" toggle exists at publish time | create-a-pin help page [D] | Yes |
| Language | Pins are distributed differently by language and location; write in the audience's language | pin-performance-and-distribution page [D] | Yes |
| Four content shapes Pinterest names | Instructional, Quick trick, Comparison, Showcase, each with a linked example Pin | how-to-create-pins page [D] | Yes |
| Tone | "inspiring, positive and actionable"; "It's not a place for clickbait" | beginner-pinterest-content-guide [D] | Yes |

### Official guidance on what to make (trend material)

All [D], all official, all recommendations. Kept apart from the observations in sections 2 and 3.

- **Pinterest Predicts 2027** (https://newsroom.pinterest.com/news/pinterest-predicts-2027 and https://business.pinterest.com/pinterest-predicts/). Pinterest's yearly forecast, built from search, save and outbound-click growth. Named trends I read: Wing Woman, Cyber Grime, Back Story, Moss Boss, Pixiedusted, Swan Affair, DetourCore. Each links to a board on the `PinterestPredicts` account, for example https://www.pinterest.com/PinterestPredicts/detourcore-road-trip-ideas/. Each trend is published as a list of rising search phrases with growth figures, such as "color walk +210%" or "road trip activities +40%".
- **Trends to try** (https://create.pinterest.com/creators/trends/), a monthly page for creators. On 2026-12-12 it featured Royalberry fashion, Plaidstruck nails, Hotel-like home and "Your analog year vision board". The last lists the searches "knitting patterns", "analog hobbies", "journal ideas" and "best friend scrapbook ideas". Each trend links to a curated board and to a "Create Pin" button.
- **Pinterest Trends tool** (https://trends.pinterest.com/). Pinterest tells creators to look up rising search terms there and use them as the words in titles and descriptions. I did not use the tool; it may need an account.
- **How Pinterest presents a trend to creators:** as search phrases, not as hashtags or sounds. The writing agent should treat a trend as a keyword to put in the title, not as a tag.

## 2. Real Pins

All 37 Pins below were read directly [D] on 2026-12-12: the public pin page data, the embed endpoint, and the image itself, which I downloaded and looked at. None comes from a secondary source.

How each was chosen is stated in its "Why it counts as strong" line. There are three kinds of evidence, in falling order of weight:

1. **Curated by Pinterest.** The Pin sits on a board run by one of Pinterest's own editorial accounts (`food`, `trends`, `PinterestPredicts`, `inspiration`, `collages`), which are linked from Pinterest's trend pages.
2. **Named by Pinterest.** Pinterest's creator guide links to it as an example of a format.
3. **High save count.** The aggregate save count is in the thousands or more. These were found on ordinary users' public boards.

Field notes for the entries:

- **Saves** is the aggregate for the image. **Copy** numbers (repins, reactions, comments, shares) belong to the one saved copy I opened. `reactions {'1': N}` is the raw field; type 1 is by far the most common type and I take it to be the default heart, but I did not confirm the mapping.
- **Creator** is the account in the page's `native_creator` field. Where that field is empty I give the `origin_pinner`, the first account to save the image, who may not have made it.
- **Board** is the board of the copy I opened. It is the creator's own board only where the entry says so.
- **Date** is when that copy was saved. For a creator's own copy it is the publish date.
- **Page title** is the browser title Pinterest generates for the pin page. It is useful because it shows which search phrases Pinterest itself attached to the Pin.
- **Alt text**: no entry had creator-written alt text in the data. Where I quote one it is Pinterest's automatic caption.
- Ratios are height divided by width, with the nearest common name.

### Recipe and food

**1. Marry Me Butter Beans**
- URL: https://www.pinterest.com/pin/911838255822635494/
- Format: video Pin, 21.5 seconds, 1080 x 1920 (9:16). Links out to the recipe.
- Metrics: saves 83730. Copy: 186 repins, reactions `{'1': 3334, '7': 1}`, 124 comments, 8 shares.
- Creator: Live Eat Learn | Vegetarian Food Blog (`live_eat_learn`, 118973 followers). Link: liveeatlearn.com/marry-me-butter-beans/.
- Title: "Marry Me Butter Beans" (21 characters).
- Description (464 characters, no hashtags): "With creamy butter beans and our staple Marry Me sauce, these Marry Me Butter Beans are the perfect quick comfort food. The soup comes together in 15 minutes thanks to beans that are already cooked."
- Board of this copy: "Your guide to fibermaxxing" on Pinterest's `food` account, saved 2026-07-20. Board description: "Whole grains, beans and greens turned into recipes you'll actually crave."
- Page title: "Marry Me Butter Beans [Video] | Super healthy vegetarian recipes, Creamy butter bean soup, Dinner ideas beans".
- Image: overhead photo of a steel pan of orange, creamy bean soup with spinach on a teal table, bread at the lower right. Overlay in the upper middle: "marry me" in white italic lowercase serif above "BUTTER BEANS" in white italic serif capitals. Below it the full ingredient list in small white serif, left-aligned over the food. White on orange: the dish name reads at thumbnail size, the list does not.
- Why it counts as strong: curated by Pinterest; the most-saved of the 50 Pins the endpoint listed for that board.
- Why it works: the cover is the finished dish with its name on it, and the name is the same four words as the title. The ingredient list on the cover makes the Pin worth saving even if the link is never opened.

**2. Creamy Vegetable Soup**
- URL: https://www.pinterest.com/pin/585256914125113204/
- Format: standard image Pin, 600 x 1500 (1:2.5, taller than Pinterest recommends). Links out.
- Metrics: saves 47271. Copy: 0 repins, reactions `{'1': 103, '5': 1, '7': 3, '13': 2}`, 53 comments.
- Creator: Feel Good Foodie - Easy, Healthy Family Meals (`feelgoodfoodie1`, 504850 followers, verified). Creator's own copy, saved 2026-12-09. Link: feelgoodfoodie.net/recipe/creamy-vegetable-soup/.
- Title: "Creamy Vegetable Soup" (21 characters).
- Description, in full: "This Creamy Vegetable Soup is a cozy, comforting vegan recipe that's gluten-free, easy-to-make & loaded with veggies- great for lunch or as a dinner starter | Winter Soup | Healthy | Dairy-Free | No Cream | Vegetarian | FeelGoodFoodie".
- Board: creator's own board "Comfort Food" (961 Pins). Its description is written as search text: "Whether it's warming fall or winter recipes to keep the chill out or plain old comfort food for the soul, these are family favorites for breakfast, lunch and dinner…".
- Alt text (automatic): "the steps to make creamy vegetable soup".
- Image: a designed graphic. Top: a 2 x 2 grid of numbered step photos. Middle: a white box with a yellow border holding "COZY, COMFORTING, VEGAN" in magenta condensed capitals and "Creamy Vegetable Soup" in black condensed sans. Bottom: a large photo of the finished soup with nine ingredient lines in white bold rounded sans, centred ("1 medium onion", "2 celery stalks", …), and "@feelgoodfoodie" at the foot. The title box is high contrast. The ingredient lines are white on yellow soup and rely on a drop shadow.
- Why it counts as strong: high save count on a creator's own copy.
- Why it works: it is a whole recipe card in one image: steps, name, three benefit words, ingredients. The description puts one natural sentence first and then a pipe-separated row of search phrases.

**3. Chia seed pudding.**
- URL: https://www.pinterest.com/pin/911838255822635066/
- Format: video Pin (page data type `StoryPinVideoBlock`), 720 x 1280 (9:16). Duration not captured. No link.
- Metrics: saves 60353. Copy: 59 repins, reactions `{'1': 6792}`, 122 comments.
- Creator: The Fitness Foodie (`fitnessfoodie01`, 83 followers). I could not tell whether this account shot the video.
- Title: "Chia seed pudding." (18 characters).
- Description, in full: "what you need: 2 tbsp chia seeds 1/2 cup milk 1/2 cup plain or vanilla Greek yogurt Splash vanilla extract Few dashes cinnamon 2 tsp - 1 tbsp maple syrup".
- Board of this copy: "Your guide to fibermaxxing" on Pinterest's `food` account, saved 2026-07-20.
- Page title: "Chia seed pudding. | Healthy protein snack recipes, Chia seed protein pudding, Healthy chia seed pudding".
- Image: a hand holding a glass dish of chia pudding with a spoon in it, above a board of strawberries and kiwi. Overlay near the top, centred, two lines: "Creamy" and "Vanilla Chia Seed Pudding" in thin white serif. White on pale grey, so contrast is weak.
- Why it counts as strong: curated by Pinterest; 60353 saves from an account with 83 followers.
- Why it works: the description is the recipe itself, so saving the Pin saves the recipe. Follower count played no part.

**4. Wrap Trend - Brie & Prosciutto**
- URL: https://www.pinterest.com/pin/871516965423693615/
- Format: multi-page idea-style Pin, 10 pages: seven video clips of 2.3 to 8.3 seconds (36.5 seconds in total) and three still pages, with music and an @mention sticker on the last page. 1080 x 1920 (9:16). No link.
- Metrics: saves 90289. Copy: 10 repins, reactions `{'1': 12058, '5': 9, '7': 21, '11': 14, '13': 6}`, 118 comments.
- Creator: `AintTooProudToMeg` (64909 followers).
- Title: "Wrap Trend - Brie & Prosciutto" (30 characters).
- Description: "5min · 1 serving Ingredients: • Tortilla • 4 slices of Brie cheese • Handful of Dressed Arugula …" It continues as a bulleted ingredient list and nothing else.
- Board of this copy: "DetourCore road trip ideas" on the `PinterestPredicts` account, saved 2026-11-18.
- Alt text (automatic): "someone is wrapping up food on top of a tortilla".
- Image: overhead shot of two hands folding a tortilla quartered with arugula, prosciutto, brie and fig jam, on a pink-beige stone surface. Overlay dead centre: "WRAP TREND" in heavy black serif capitals on a white rounded label, and under it "with cheese & charcuterie" in white brush script.
- Why it counts as strong: curated by Pinterest for a Pinterest Predicts 2027 trend; the most-saved of the 50 Pins listed for that board.
- Why it works: the cover shows the action half done, which is the hook, and two short lines name the trend and the twist. The description is only time, servings and a bulleted ingredient list; it looks like the output of Pinterest's ingredient-list feature, though I could not confirm that.

### DIY and craft how-to

**5. DIY Floating Centrepiece**
- URL: https://www.pinterest.com/pin/362047257555984316/
- Format: multi-page idea-style Pin, 18 video pages with music. 1080 x 1920 (9:16). No link.
- Metrics: saves 15901. Copy: 15523 repins, reactions `{'1': 5427, '7': 8, '11': 2, '13': 1}`, 47 comments.
- Creator: `thekwendyhome` (44806 followers), "a home decor blogger and content creator". Creator's own copy, published 2021-12-17.
- Title: "DIY Floating Centrepiece" (24 characters).
- Description: "Difficulty: Medium … Feel free to cut your pipes to the desired length to suit the size of your table. You can even use this project for to make a photo backdrop!" Then "Tools: • Copper pipes • Pipe cutter • Trimmings to decorate with".
- Board: creator's own board "Christmas Decor" (216 Pins).
- Page title: "DIY Floating Centrepiece | Table Decorations for Christmas | Tablescapes, Centerpieces, Party decor".
- Image: a dining table with a checked cloth and taper candles under a copper frame hung with greenery and baubles. Overlay in the lower middle: "Let's make a floating centrepiece" in black serif on a white highlight strip.
- On-page text, one short line per page. Page 3: "You will need: Four 6ft copper pipes / Eight copper tees / A pipe cutter". Page 5: "Pipe cutters are quite easy to use! Just tighten and spin". Page 14: "And voila! Your very own set up for beautiful table installations and floating centrepieces". Last page: "Thanks for watching, Pin and follow for more!"
- Why it counts as strong: named by Pinterest as its "Instructional" example at https://create.pinterest.com/en-us/product-features/how-to-create-pins.
- Why it works: the finished result is the cover, then materials, then one instruction per page in plain spoken sentences, then a save-and-follow line. The description holds only what the video does not: difficulty, a tip, a tools list.

**6. Paper chain garland tutorial (untitled)**
- URL: https://www.pinterest.com/pin/1096978421772632488/
- Format: video Pin, 38.4 seconds, 720 x 1280 (9:16). Links to the creator's Instagram Reel.
- Metrics: saves 19283. Copy: 59 repins, reactions `{'1': 1960}`, 15 comments, 8 shares.
- Creator: Cam Lee (`camleeyoga`, 16785 followers, verified).
- Title: none.
- Description (the page data cuts it at 500 characters): "✨ Paper Chain Garland Tutorial ✨ We absolutely love these nostalgic paper chains and have made them for birthdays and holidays." It goes on to answer viewers' questions about paper type and strip size.
- Board of this copy: "Throw a whimsical party" on Pinterest's `trends` account, saved 2026-10-28.
- Alt text (automatic): "colorful streamers hanging from the ceiling in a living room with a television and entertainment center".
- Image: a white living room with rainbow paper chains swagged from a disco ball over a TV console. No overlay text.
- Why it counts as strong: curated by Pinterest for its "Whimsy Party" trend.
- Why it works: the cover is the colourful end result in a real room. With no title, the first line of the description ("Paper Chain Garland Tutorial") does the title's job, and Pinterest used it as the page title.

**7. DIY Puffy Heart Polymer Clay 💖 | Easy & Smart Clay Tutorial~**
- URL: https://www.pinterest.com/pin/985231165335642/
- Format: video Pin (page data type `StoryPinVideoBlock`), 30.7 seconds, 1162 x 1782 (about 2:3). No link.
- Metrics: saves 44755. Copy: 0 repins, reactions `{'1': 6568, '7': 1}`, 55 comments.
- Creator: Dreamy Knots (`khushii2182002`, 3256 followers).
- Title: as above (60 characters; the object and the material sit inside the first 30).
- Description (719 characters): "Fall in love with these adorable puffy heart made from polymer clay! 💕 This easy DIY tutorial is perfect for beginners or anyone looking to create cute, trendy accessories on a budget." It ends "Pin now for step-by-step inspo and start your next clay craft project today!" followed by 13 hashtags, from "#PolymerClay" to "#dreamyknots".
- Board of this copy: a user's board "Töpfern" (97 Pins), saved 2026-02-21.
- Image: close-up of pearly white puffed clay hearts on a white surface, with a metal heart cutter at the edge. No overlay text.
- Why it counts as strong: high save count.
- Why it works: a calm, single-colour close-up of the finished objects. The title leads with "DIY", the object and the material, so the part of the title that shows in the feed still says what it is.

### Home and style inspiration

**8. Jewellery on a candelabra (untitled)**
- URL: https://www.pinterest.com/pin/1096978421751875787/
- Format: standard image Pin, 471 x 597 (about 4:5). No link.
- Metrics: saves 110181. Copy: 503 repins, reactions `{'1': 5155}`, 19 comments, 15 shares.
- Creator: Jeannie Suppa (`jeannabella`, 173 followers).
- Title: none. Description: none.
- Board of this copy: "Fashion forward home decor" on Pinterest's `trends` account, saved 2026-01-06.
- Page title (generated by Pinterest): "DIY Jewelry Display | Jewelry Organizer DIY | Diy jewelry organizer, Diy jewelry storage ideas, How to organize jewelry at home".
- Alt text (automatic): "a silver candelabra filled with lots of different items".
- Image: a plain snapshot of a silver four-arm candelabra on a white shelf, its arms stacked with bangles and necklaces. No text. Low resolution.
- Why it counts as strong: curated by Pinterest; the most-saved Pin on any of the 13 Pinterest-run boards I listed.
- Why it works: one clear, copyable idea that the photo explains without words. Pinterest supplied all the search text itself.

**9. Small balcony ("Balcony")**
- URL: https://www.pinterest.com/pin/545146729890919204/
- Format: standard image Pin, 736 x 981 shown, 2905 x 3873 original (3:4). No link.
- Metrics: saves 25194. Copy: 46 repins, reactions `{'1': 77}`, 10 comments, 4 shares.
- Creator: Stinna Veldt (`stinnaveldt`, 83 followers).
- Title: none. Description, in full: "Balcony".
- Board of this copy: a user's board "small balcony - ideas" (818 Pins), saved 2018-10-15.
- Page title (generated by Pinterest): "Creative Small Balcony Ideas for Glamming Your Tiny Space | Small open balcony, Cute small balcony, Apartment balcony decorating".
- Image: a narrow apartment balcony seen from the doorway: wooden deck tiles, a bench with cushions and a pink throw, a ladder shelf of white planters with pink flowers, string lights, a street of red-brick buildings beyond. Evening light. No text.
- Why it counts as strong: high save count.
- Why it works: the whole small space is in one vertical frame, so every idea in it (ladder shelf, deck tiles, lights) can be copied.

**10. "Chic hosting ideas"**
- URL: https://www.pinterest.com/pin/871516965424249134/
- Format: standard image Pin, 736 x 877 shown, 1179 x 1406 original (about 5:6). No link.
- Metrics: saves 38815. Copy: 5 repins, reactions `{'1': 1793}`, 8 comments.
- Creator: Nathalie Thorn (`nathaliethorn`, 179 followers).
- Title: none. Description: none.
- Board of this copy: "Finishing touches for a hotel-like home" on the `PinterestPredicts` account, saved 2026-12-08.
- Alt text (automatic): "a table topped with plates and bowls filled with wine glasses next to a vase full of white flowers".
- Image: a console table set for guests: champagne in a silver bowl, white hydrangeas, coupe glasses on a silver tray, a dish of dried orange slices. Overlay, centred mid-image and small: "Chic hosting ideas" in thin white serif. Weak contrast against the pale wall.
- Why it counts as strong: curated by Pinterest for its "Hotel-like home" trend; the most-saved of the 50 Pins listed for that board.
- Why it works: the three-word overlay is a search phrase, and it is the only text the Pin has. The original is 1179 pixels wide, a phone-screen width, so it is probably a cropped screenshot and not a produced graphic.

**11. How To Organise Necklaces (but make it cute)**
- URL: https://www.pinterest.com/pin/1096978421751884552/
- Format: video Pin, 6.3 seconds, 576 x 1024 (9:16). No link.
- Metrics: saves 7250. Copy: 168 repins, reactions `{'1': 696}`, 11 comments, 5 shares.
- Creator: Mia's Digital Diary (`miascozycorner`, 5317 followers).
- Title: as above (44 characters).
- Description, in full: "my fave way to organise jewellery is definitely cute pinboards 🥹 this one was from @Urban Outfitters 🤍#organize #bedroommakeover #bedroominspo #goldjewelry #jewelrytiktok #jewelryorganizer".
- Board of this copy: "Fashion forward home decor" on Pinterest's `trends` account, saved 2026-01-07.
- Image: a hand holding an ornate gold-framed pinboard hung with necklaces, rings and Polaroids. Overlay, small and centred: "my favourite way to organise jewellery" in white sans.
- Why it counts as strong: curated by Pinterest.
- Why it works: the title is a "how to" search phrase with a personality tag in brackets. The description is one casual first-person sentence that names where the item came from.

### List and roundup

**12. 5 Easy Reading & Book Tracker Ideas for Your Journal**
- URL: https://www.pinterest.com/pin/278167714480611561/
- Format: standard image Pin, 736 x 919 shown, 1500 x 1874 original (4:5). Links to a blog post.
- Metrics: saves 15921. Copy: 2 repins, reactions `{'1': 509}`, 2 comments.
- Creator: not recorded. First pinner: `snowylimin` (219 followers). Link: erinsmithart.com.au.
- Title: none typed. Pinterest shows the linked page's title: "5 Easy Reading & Book Tracker Ideas for Your Journal — Erin Smith - Bullet Journal & Stationery" (95 characters).
- Description shown on the Pin, taken from the linked page: "Keen to start a reading journal, or include reading tracking pages in your bullet journal? You've come to the right place!"
- Board of this copy: a user's board "2026 Reading Journal Ideas" (201 Pins), saved 2025-11-02.
- Image: a close photo of an open dot-grid journal. Six hand-drawn boxes each hold a printed mini book cover, a handwritten title, format, dates and star rating. Washi tape, a fineliner and book stickers sit around it. No added overlay.
- Why it counts as strong: high save count; the most-saved of the 50 Pins listed for that board.
- Why it works: the photo shows one finished spread clearly enough to copy. The number-led title came for free from the blog post it was saved from.

**13. 22 Beginner-Friendly Pottery Ideas For First-Time Clay Projects**
- URL: https://www.pinterest.com/pin/483644447508250479/
- Format: standard image Pin, 736 x 1104 shown, 1024 x 1536 original (2:3). Links to a blog post.
- Metrics: saves 5668. Copy: 0 repins, reactions `{'1': 159}`, 0 comments.
- Creator: not recorded. First pinner: `hjinglis` (83 followers). Link: thetreetrove.com.
- Title: none typed. Pinterest shows the linked page's title, as above (63 characters).
- Description: "22 Beginner-Friendly Pottery Ideas for First-Time Clay Projects | Hanging Ceramic Planter for Small Herbs | Hanging beige ceramic planter with small green basil plant near window". On the Pin Pinterest shows the page's own summary: "Here are 22 pottery projects that use only basic techniques and everyday tools, so you can start shaping clay right away at home."
- Board of this copy: a user's board "Vasos de Plantas" (170 Pins), saved 2026-10-07.
- Image: a photo of one beige glazed ceramic wall pocket hanging by a rope at a window, with a basil plant in it. No overlay.
- Why it counts as strong: save count in the thousands. The weakest evidence in this section.
- Why it works: the image shows one item from the list; the description names the list, then that item, then describes the picture. Each image from the article can be its own Pin this way.

**14. 33 Exciting Fun Lists To Make When You Are Bored**
- URL: https://www.pinterest.com/pin/262194009551357832/
- Format: standard image Pin, 736 x 1472 (1:2, taller than Pinterest recommends). Links to a blog post.
- Metrics: saves 7714. Copy: 2 repins, reactions `{'1': 242}`, 1 comment.
- Creator: Harman Awal | Manifestation, Affirmations, Self-care ideas (`whimsicalminds1`, 693 followers). Link: whimsicalminds.com/fun-lists-to-make/.
- Title: as above (48 characters).
- Description (591 characters): "Turn boredom into creativity with these fun lists to make when you're bored! Explore ideas like Top Ten Lists Ideas to rank your favorite books, movies, or songs." It ends: "Save this for your next creative moment and start listing!"
- Board of this copy: a user's board "Journaling Ideas" (1999 Pins), saved 2025-04-21.
- Image: a designed graphic on white. Headline "Fun List" in pink brush script with "IDEAS TO MAKE" under it in black bold sans capitals. Below, a pale pink panel with about sixty bullet items in two columns in small black sans ("Bucket List", "Books to Read", …). A pink footer bar reads "WHIMSICALMINDS.COM". The headline is high contrast; the items are small but sharp.
- Why it counts as strong: save count in the thousands from a small account.
- Why it works: the whole list is on the image, so the Pin is useful without a click. The description repeats search phrases in Title Case inside ordinary sentences ("Random Lists To Make", "List To Make When Bored"), which reads as stuffed.

**15. 17 Realistic Cleaning Checklists (blog-linked copy of the graphic in entry 16)**
- URL: https://www.pinterest.com/pin/101190322938773207/
- Format: standard image Pin, 736 x 1398 shown, 1000 x 1900 original (1:1.9). Links to a blog post.
- Metrics: saves 29453. Copy: 0 repins, reactions `{'1': 588}`, 34 comments.
- Creator: not recorded. First pinner: Alicia Bayer (`magicandmayhem`, 19282 followers). Link: involvery.com/cleaning-schedules/.
- Title: none typed. Pinterest shows the linked page's title, cut off: "17 Realistic Cleaning Checklists To Clean House Like a Maid Without BEING" (73 characters).
- Description shown on the Pin, from the linked page: "Simple and realistic cleaning checklists and daily household chore lists to get your entire house clean like a maid and KEEP it clean."
- Board of this copy: a user's board "Cleaning Inspiration" (951 Pins), saved 2025-11-01.
- Image: see entry 16. Same graphic at a higher resolution.
- Why it counts as strong: high save count.
- Why it works: a number-led list title on the page, and an image that already delivers one of the 17 checklists in full.

### Infographic and step-by-step tall Pins

**16. "HOW TO CLEAN YOUR ENTIRE HOUSE LIKE A MAID" (untitled re-upload)**
- URL: https://www.pinterest.com/pin/101190322939613177/
- Format: standard image Pin, 570 x 1114 (about 1:1.95). No link.
- Metrics: saves 97393. Copy: 0 repins, reactions `{'1': 4003, '13': 1}`, 115 comments.
- Creator field: teresa ostrander (`rntostrander`, 318 followers). The graphic is the one the blog in entry 15 publishes, so this account re-uploaded it.
- Title: none. Description: none.
- Board of this copy: a user's board "Cleaning Inspiration" (951 Pins), saved 2026-08-18.
- Page title (generated by Pinterest): "Clean house fast | House cleaning schedule for adults, Deep cleaning schedule for adults printable free, Homemade cleaning solutions".
- Alt text (automatic): "a poster with the words how to clean your entire house like a maid on it".
- Image: a designed graphic. The top third is the headline in black condensed capitals on white, four lines, with orange corner blocks and grey rules. Below is a three-column table, DAILY / WEEKLY / MONTHLY, with an orange band for each room (Kitchen, Bathroom, Bedrooms, Living/Family Rooms, Home Office, Laundry / Utility Room, Entryway / Porch) and tasks in very small text. The headline is readable at thumbnail size; the table is not, which is the reason to open and save it.
- Why it counts as strong: very high save count and 115 comments.
- Why it works: a nine-word headline that promises a result, over a complete reference chart. Pinterest read the headline off the image: its automatic alt text quotes it.

**17. What to do with empty notebooks**
- URL: https://www.pinterest.com/pin/262194009552454265/
- Format: standard image Pin, 735 x 1102 (2:3). No link.
- Metrics: saves 17872. Copy: 0 repins, reactions `{'1': 495}`, 22 comments.
- Creator field: `hotspotdining` (85 followers). The graphic carries the footer "RYANHART.ORG", so it was made by that site and uploaded by this user with a note added.
- Title: as above (31 characters). Description, in full: "Organizing empty notebooks by topics".
- Board of this copy: a user's board "Journaling Ideas" (1999 Pins), saved 2026-04-07.
- Image: a designed graphic on pale pink. Headline top left in a dark grey serif: "What to do with empty notebooks:". Two columns of about fifty ideas in the same serif ("One Sentence a Day", "Vision or Mood Boards", …). The uploader underlined items in coloured pen and added "Same colors means same notebook" in black sans at the top right. A beige footer band holds the site name.
- Why it counts as strong: high save count from an account with 85 followers.
- Why it works: the title, the headline on the image and the likely search query are the same six words. The uploader's hand-marked groupings add a personal layer to a stock list.

**18. 30 Shadow work journal prompts**
- URL: https://www.pinterest.com/pin/262194009551384355/
- Format: standard image Pin, 736 x 1041 (about 5:7). No link.
- Metrics: saves 13671. Copy: 0 repins, reactions `{'1': 1070}`, 15 comments.
- Creator: Spirituality & Wellness | Manifestation, Practices & Symbolism (`Monderiawellness`, 353 followers).
- Title: as above (30 characters).
- Description (760 characters): "These shadow work journal prompts are designed to guide you to look a bit deeper at what is reflected within yourself. The parts of you that might feel uncomfortable or disruptive." Near the end: "Are you going to try them out? Please share your experience below." and "Save to come back to at the next journal session. ✍️", then six hashtags.
- Board of this copy: a user's board "Journaling Ideas" (1999 Pins), saved 2025-04-29.
- Image: a designed graphic on cream. A very large "30" beside "SHADOW WORK JOURNAL PROMPTS" in black condensed serif capitals, then a numbered list of questions in small black sans down the whole page. A small "MONDERIA" wordmark sits at the right edge. Black on cream, high contrast.
- Why it counts as strong: high save count from a small account.
- Why it works: number first, in the title and as the biggest thing on the image. The description explains who it is for, asks a question, and tells the reader to save it.

**19. "What to clean today…" rotating schedule**
- URL: https://www.pinterest.com/pin/181058847493321453/
- Format: standard image Pin, 520 x 680 (about 3:4). Links to a blog post.
- Metrics: saves 190226. Copy: 1 repin, reactions `{'1': 3}`, 8 comments.
- Creator: not recorded. First pinner: Donna Godfrey (`donnagodfrey60`, 7532 followers). Link: ofthehearth.com.
- Title: none typed. Pinterest shows the linked page's title: "Cleaning Schedule Architecture: Building One that Works for You" (63 characters).
- Description of this copy: "Cleaning Schedule Architecture: Building One that Works for You Having a plan is all it takes!"
- Board of this copy: a user's board "Cleaning/Organizing" (171 Pins), saved 2013-12-29.
- Page title: "Rotating Daily Cleaning Schedule | Home Decor | House cleaning chart, House keeping chart, Share house chore chart".
- Image: a simple graphic. A ring of fourteen coloured squares (purple, tan, green, grey), each naming one job set such as "Vacuum bedrooms & hallway", with arrows showing the order. A white centre box holds "What to clean today…" in bold sans and short instructions. Footer: "www.OfTheHearth.com".
- Why it counts as strong: the highest save count among the infographics, built up since 2013.
- Why it works: the system is fully explained inside the picture. It is an old Pin in an old size, and it shows how long a useful chart keeps being saved.

**20. "the ultimate CAPSULE WARDROBE checklist"**
- URL: https://www.pinterest.com/pin/87960998967885270/
- Format: standard image Pin, 612 x 792 (US letter page, about 4:5). Links to a blog post.
- Metrics: saves 6595. Copy: 0 repins, reactions `{'1': 64}`, 3 comments.
- Creator: not recorded. First pinner: andie murray (`andie3650`, 9 followers). Link: gabriellearruda.com/start-a-capsule-wardrobe-7-steps/.
- Title: none typed. Pinterest shows the linked page's title: "how to start a capsule wardrobe in 7 easy steps {simplified closet}" (67 characters).
- Description: "Level up your wardrobe with a capsule wardrobe. These seven steps will change your women's wardrobe and make your outfits chic and simple." It continues in short keyword fragments such as "Including capsule wardrobe checklist."
- Board of this copy: a user's board "Mom Life Capsule Wardrobe" (38 Pins), saved 2026-02-05.
- Image: a printable page. A black header bar with "the ultimate" in white script, "CAPSULE WARDROBE" in white sans capitals and "checklist" in script. Three columns of tick boxes under headings such as TOPS, SWEATERS, OUTERWEAR, JACKETS, PANTS / BOTTOMS, SHOES and DRESSES, with small cut-out product photos. Footer: "GABRIELLEARRUDA.com".
- Why it counts as strong: save count in the thousands.
- Why it works: it is the printable itself, not a teaser for it.

### Quote and text-only

**21. "YOU ARE BIGGER THAN WHAT IS MAKING YOU ANXIOUS"**
- URL: https://www.pinterest.com/pin/135882113746839132/
- Format: standard image Pin, 749 x 936 (4:5). No link.
- Metrics: saves 37746. Copy: 18 repins, reactions `{'1': 3}`, 15 comments.
- Creator: Marija The Red & Grey (`moneypennygrey`, 1522 followers).
- Title: none. Description: none.
- Board of this copy: "Mindset Quotes" on the account The Blissful Mind (270656 followers), saved 2020-04-18. Board description: "This board includes the best mindset quotes and inspirational quotes."
- Page title (generated by Pinterest): "Happy words | Infj, Note to self, For thought".
- Image: a photograph of the white-painted brick side of a city building with a fire escape and a pink awning. The quote is painted on the wall in large pink sans capitals over five lines. The text is part of the scene, not an overlay. Pink on white, clear.
- Why it counts as strong: high save count.
- Why it works: nine words, readable at thumbnail size, in a real place. It looks found, not designed.

**22. "The goal is to grow so strong on the inside…"**
- URL: https://www.pinterest.com/pin/135882113747178264/
- Format: standard image Pin, 735 x 1102 (2:3). Links to the creator's site.
- Metrics: saves 30014. Copy: 36 repins, reactions `{'1': 6, '7': 1}`, 6 comments.
- Creator: Homebody Club | Mum Life, Routines + Cosy Home (`homebodyclub`, 24642 followers). Link: homebodyclub.com.
- Title: "Homebody Club: a space for modern mindfulness and wellbeing" (59 characters). It reads like the site's own page title.
- Description: "The goal is to grow so strong on the inside that nothing on the outside can affect your inner wellness without your conscious permission." Then 15 hashtags, from "#homebodyclub" to "#visualisation".
- Board of this copy: "Mindset Quotes" on The Blissful Mind, saved 2020-06-16.
- Page title (generated by Pinterest): "Inspirational Quote: Grow Strong on the Inside | Inner growth inspiration, Internal growth quotes, Own home quotes".
- Image: text only. A plain blush background, the quote in a small dark brown serif, left-aligned in five lines in the upper middle, with "homebody club." in bold beneath. About two thirds of the image is empty.
- Why it counts as strong: high save count.
- Why it works: the description is the full quote as plain text, so the words are searchable. The title says nothing about the quote, and Pinterest wrote its own search title from the image.

**23. "I am surrounded by love."**
- URL: https://www.pinterest.com/pin/1150317929834456756/
- Format: standard image Pin, 500 x 500 (1:1). No link.
- Metrics: saves 14457. Copy: 297 repins, reactions `{'1': 541}`, 10 comments.
- Creator: Lena Hadraschek (`lenahadraschek1`, 336 followers).
- Title: none. Description: none.
- Board of this copy: "Manifestation quotes and mantras" on Pinterest's `inspiration` account, saved 2025-12-08. Board description: "Say it, believe it, receive it—discover quotes and affirmations to help turn your dreams into reality."
- Page title (generated by Pinterest): "I Am Surrounded by Love | …" followed by German search phrases.
- Image: text only. A soft radial gradient from pink at the centre to purple at the edge. Five words in white bold display serif, centred, three lines. White on pink, clear.
- Why it counts as strong: curated by Pinterest.
- Why it works: a five-word first-person affirmation that fills the square. Pinterest turned the words on the image into the page title.

**24. "i am divine protected and blessed"**
- URL: https://www.pinterest.com/pin/1150317929858096917/
- Format: standard image Pin, 736 x 870 (about 5:6). No link.
- Metrics: saves 19016. Copy: 36 repins, reactions `{'1': 2309}`, 7 comments, 2 shares.
- Creator: Iman (`idylliced`, 2960 followers).
- Title: none. Description: none.
- Board of this copy: "Manifestation quotes and mantras" on Pinterest's `inspiration` account, saved 2026-11-18.
- Alt text (automatic): "a four leaf clover with the words i am divine protected and blessinged".
- Image: a green four-leaf clover on a pale, grainy background. Six lowercase words in white sans, one or two per line, centred over the clover. White on dark green reads well; the last word runs onto the pale stem and fades.
- Why it counts as strong: curated by Pinterest. The save count rose from 19012 to 19016 between my two reads about an hour apart, so it is being saved now.
- Why it works: one image, one short line, lowercase and unpolished. It reads as a phone wallpaper.

**25. "Be firm about your choices right now…"**
- URL: https://www.pinterest.com/pin/135882113747512392/
- Format: standard image Pin, 750 x 1333 (9:16). No link.
- Metrics: saves 20837. Copy: 70 repins, reactions `{'1': 7}`, 10 comments, 1 share.
- Creator field: `canhenderson`. The image carries a small "averstu.com" credit.
- Title: none. Description: none.
- Board of this copy: "Mindset Quotes" on The Blissful Mind, saved 2020-08-20.
- Alt text (automatic): "a quote that reads be firm about your choices right now don't go backwardss to".
- Image: text only. Pale pink background, about fifty words in a black serif, left-aligned, filling the middle of a phone-shaped frame.
- Why it counts as strong: high save count.
- Why it works: a longer passage set at reading size on a screen-shaped canvas. It is the longest text among the quote Pins and still one paragraph.

**26. "WHAT IF IT ALL WORKS OUT?" (collage)**
- URL: https://www.pinterest.com/pin/894034963537645741/
- Format: collage published as an image Pin, 736 x 1308 (9:16). Its link points to shffls.com/shuffles/…, Pinterest's Shuffles collage app.
- Metrics: saves 8105. Copy: 158 repins, reactions `{'1': 364}`, 3 comments, 8 shares.
- Creator: kate (`kayyets`, 26 followers).
- Title: none. Description shown on the Pin: "it's the little things ig #vintage #nature #vibes #wallpaper …" (13 hashtags in all).
- Board of this copy: "Motivational reminders to save" on Pinterest's `collages` account, saved 2025-07-21. Board description: "A collection of daily pick-me-up quotes to keep you smiling."
- Image: a border of forty or so cut-out stickers (fruit, bows, a disco ball, bottles, a gummy bear) on beige around a newspaper clipping. The six words are hand-painted across the clipping in pink capitals.
- Why it counts as strong: curated by Pinterest.
- Why it works: the quote is the centre and the cut-outs set a mood around it. This is what the collage format looks like when an individual uses it.

### More Pins, in brief

All [D], read the same way on 2026-12-12.

| # | Pin | Format and ratio | Saves; copy numbers | Title; description | Image and overlay | Note |
| --- | --- | --- | --- | --- | --- | --- |
| 27 | https://www.pinterest.com/pin/911838255818503285/ | Video, 22.0 s, 9:16, links to thefeedfeed.com | 22497; 217 repins, reactions `{'1': 2068}` | "Nojito-Style Ice Cubes"; "These Nojito-Style Ice Cubes are my favorite drink upgrade…", ends "#feedfeed #spindrift" | Hands holding a lemon-and-mint ice cube over a muffin tin. Only a spoken-caption fragment, "favorite hacks is to" | Curated by Pinterest (`food`, "Batch cocktails & mocktails"). Creator is The Feedfeed, a publisher with 149282 followers, not an individual |
| 28 | https://www.pinterest.com/pin/9218374233764378/ | Video, 60.3 s, 9:16, no link | 33241; reactions `{'1': 3714}`, 36 comments | No title; "headscarf styling hack!" | Back view of a woman tying a blue scarf. Top overlay in white rounded sans with a dark outline: "My favorite scarf hack I use every week" | Uploaded by `shedevilcouture` (2077 followers). The frame carries an Instagram watermark for a different handle, so it is probably a repost |
| 29 | https://www.pinterest.com/pin/985231165335635/ | Video, 9:16, links to an Instagram Reel | 51921; reactions `{'1': 3079}`, 13 comments | No title; "We're bringing summer inside with this cute bud vase😍 the perfect make to learn in one of our vase making classes!🏺🪷" | A cream ribbed handmade vase of dried grasses on marble. No text | Creator Pottery With A Purpose (495 followers), a small class business |
| 30 | https://www.pinterest.com/pin/703756189617790/ | Video, 9:16, no link | 93612; reactions `{'1': 17466}`, 148 comments | No title; no description | Top-down shot of a woman on a wood floor beside a black-and-white striped crochet piece. No overlay | Uploaded by `Kitt_illy` (32660 followers). The frame carries an Instagram watermark for a different handle, so it is probably a repost |
| 31 | https://www.pinterest.com/pin/101190322939092351/ | Image, 720 x 1280 (9:16), no link | 26474; reactions `{'1': 1128}`, 102 comments | No title; no description | Graphic on peach with a dashed border: "How To Keep A Clean Home" in black display capitals, then six blocks, MONDAY to SATURDAY, each a room ("Bedroom day") with four or five tick items | Pinterest's page title begins "Me+｜Daily Routine Planner", so it is probably a screenshot from that app |
| 32 | https://www.pinterest.com/pin/19632948394871599/ | Image, 1599 x 1297 original (landscape), no link | 45040; reactions `{'1': 4141}`, 37 comments | No title; no description | Photo: a hand lifts a mint paper tab topped with a printed book cover in a reading journal, showing a handwritten log (started, finished, pages, format, stars) | Creator Kirsten Wilson (169 followers). The only landscape Pin here |
| 33 | https://www.pinterest.com/pin/6262886977636580/ | Image, 9:16, no link | 15224; reactions `{'1': 829}`, 13 comments | "Book Basket Gift / Party"; "Everyone brings a basket/container with gifts based around a book. This is such a great idea either for a personal gift for someone or as a theme for a party." | Phone photo of gift baskets of books on a wooden table. Caption boxes in white on black, centre: "Such a blessed group of women. Book basket party" | Creator Jose Argerami (77 followers). A plain personal description of a real event |
| 34 | https://www.pinterest.com/pin/181058847493783633/ | Image, 497 x 715, links to listotic.com | 155673; reactions `{'1': 1}`, 3 comments | No title; "55 Must-Read Cleaning Tips & Tricks. Some of these I just don't care enough about, but there are def a few gems in there." | Two stacked photos of a cabinet door being scrubbed with a toothbrush; "BEFORE" and "AFTER" in white hand lettering with arrows | Saved 2014-03-09. The description is the saver's own comment |
| 35 | https://www.pinterest.com/pin/821977369492450662/ | Multi-page idea-style Pin, 3 video pages, 9:16 | 369; 181 repins | "No-Stick Fish Grilling Trick"; "Try grilling your fish on a bed of citrus!" | Page 1 text: "No-Stick / Fish / Grilling / Trick" and "Grill your fish / On a comfy bed of citrus 🐟 🍋 🛏" | Pinterest's "Quick trick" example. Creator's own copy, Peter J. Kim (4141 followers), board "My Recipes", 2021-04-26 |
| 36 | https://www.pinterest.com/pin/21603273201890136/ | Multi-page idea-style Pin, 5 pages | 53; 33 repins | "90's Inspired Spring Outfits to Try"; not recorded | Not viewed | Pinterest's "Comparison" example, 2021-03-22. My cached record was lost in an orb restart; these figures are from the first read |
| 37 | https://www.pinterest.com/pin/397724210852426201/ | Multi-page idea-style Pin, 7 video pages, 9:16 | 509; 486 repins | "Core Strengthening Exercises"; "Are basic ab crunches boring you to tears?😭 Try something new!" Ends with "Which exercise will you try? Leave a comment and let me know!" | Page 1 text: "Core / Strengthening / Exercises". Page 2: "Standing Bicycle Crunch Modification: Don't go as low in the squat" | Pinterest's "Showcase" example. Creator's own copy, Wendy Traylor (11143 followers), board "Workout Tips" (251 Pins), 2022-01-25 |

Pins 35 to 37 are in Pinterest's guide as format examples. Their save counts are low, so they show what Pinterest wants, not what performs.

### Seen but not counted

- **First row of a logged-out search for "easy weeknight dinner"** [D], screenshot `search1.png`. Before the sign-in dialog covered the page, three result Pins were readable. All three were tall food photos with a text band: "THE BEST QUICK & EASY / COWBOY BUTTER CHICKEN PASTA" in dark serif capitals on a pale band between two photos of the dish; "Easy Weeknight Dinners" in white bold sans on a dark panel with a site address under it; "COWBOY CASSEROLE / FAMILY DINNER TOPPED WITH CRISPY TATER TOTS" in orange and brown capitals on a band between two photos. Above the results Pinterest showed its own refinement chips: Diet, Meat, Healthy, Family, Ideas, Recipes, Quick, Crockpot, Healthy high protein, Kids, A budget, Kid friendly, Cheap, High protein, Summer, Picky eaters. I have no metrics for these Pins and did not open them.
- **Six food-blogger Pins found by web search** [D], read on 2026-12-12; the cached records were lost in an orb restart and the figures are from my log of the first read. Their titles follow one pattern: "Easy 35-Minute Parmesan Chicken Sheet Pan Dinner" (pin 752312312799887924, saves 1), "30-Minute One Pan Chicken Meatballs with Lemon Turmeric Rice" (531706299782042207, saves 1), "Creamy Lemon Chicken and Asparagus" (265571709273214178, saves 96), "Easy Weeknight Dinner with Chicken and Sweet Potatoes" (184295809751602129, saves 1), "One-Pan Asian Ground Beef and Rice Recipe" (559361216240207530, saves 21), "Unstuffed Peppers – One-Pan Weeknight Dinner" (585256914121339688, saves 2). These are single fresh images from blogs that publish many images per recipe, so a low count per image says little. They are evidence of how food bloggers word titles, not of strong performance.

## 3. Style traits

Everything here is an observation [D] unless marked otherwise. Two samples are used.

- **The 34.** Pins 1 to 34 in section 2. I looked at every image. Pins 35 to 37 are left out because their save counts are low.
- **The 642.** Every Pin the embed endpoint listed (up to 50 per board) for 13 boards run by Pinterest's own accounts: three `food` boards, four `trends` boards, two `PinterestPredicts` boards, and one each from `inspiration`, `collages`, `aesthetics` and `beauty`. 642 unique Pins, median 1161 saves, 81 of them with 10000 saves or more. I did not look at these images. The endpoint gives the description, link domain, size and save count, but not the title.

Both samples are small and chosen by convenience. The counts describe these samples. They do not establish what "most successful creators" do across Pinterest.

### Is the image the post, and the text search text?

Yes, with one correction: **strong Pins often have no text fields at all, and Pinterest writes the search text itself.**

- 16 of the 34 have no title. 10 of the 34 have no title and no description. Those ten include the most-saved Pinterest-curated Pin (Pin 8, 110181 saves).
- 355 of the 642 (55%) have an empty description field. Among the 100 most-saved it is 63. This is an upper bound: Pin 26 has an empty field but shows text on the page.
- For every untitled Pin, Pinterest generated a page title out of search phrases, for example "DIY Jewelry Display | Jewelry Organizer DIY | Diy jewelry organizer, …" for a photo with no words (Pin 8).
- Pinterest's automatic alt text quotes the words printed on images: "a poster with the words how to clean your entire house like a maid on it" (Pin 16), "a quote that reads be firm about your choices right now…" (Pin 25). So text on the image is read by the system and acts as search text.
- Where creators publish on purpose, they do fill the fields. On the three `food` boards only 19 of 143 descriptions are empty, and the median length of the rest is 350 characters.

Reading for the writing agent: the image, and the words on it, carry the Pin. A clear title and description are cheap insurance and are what Pinterest asks for, but they did not separate strong Pins from weak ones in these samples.

### Wording

**Titles**

- 13 of the 34 have a typed title. 5 more show a title pulled from the linked web page. 16 have none.
- Typed titles are short: 9 of 13 are 40 characters or fewer, and none is over 60. Lengths: 18, 21, 21, 22, 24, 24, 30, 30, 31, 44, 48, 59, 60.
- A typed title is a noun phrase that names the thing, not a sentence and not a teaser: "Marry Me Butter Beans", "DIY Floating Centrepiece", "What to do with empty notebooks", "Book Basket Gift / Party".
- The search word comes first. 4 of 13 are a bare dish name. 2 start with "DIY". 1 starts with "How To". 2 start with a number ("33 Exciting Fun Lists…", "30 Shadow work journal prompts").
- Titles pulled from blog posts are longer (63 to 95 characters). 4 of the 5 are list or step titles: "5 Easy…", "22 Beginner-Friendly…", "17 Realistic…", "…in 7 easy steps". One was cut off mid-phrase by Pinterest (Pin 15).
- Emoji appear in 1 of 13 typed titles. A pipe splitting two keyword phrases appears in 1 (Pin 7). A bracketed aside appears in 1 ("(but make it cute)", Pin 11).
- The six food-blogger titles in "Seen but not counted" share a pattern: a time or method claim plus the dish, such as "Easy 35-Minute…" or "One-Pan…". Pinterest's own search chips for "easy weeknight dinner" are the same kind of modifier: Quick, Healthy, Crockpot, Kid friendly, Cheap, High protein.

**Descriptions**

- 24 of the 34 show some description. They fall into five kinds:
  - **The recipe itself.** An ingredient list and nothing else (Pins 3, 4). In the 642, 51 of the 124 non-empty food descriptions contain ingredient or measure words.
  - **Two to five plain sentences.** What it is, why it is good, how long it takes (Pins 1, 6, 29, 33). No keywords bolted on.
  - **One sentence, then a keyword tail.** Separated by pipes (Pins 2, 13) or as fragments (Pin 20).
  - **Sentences, then hashtags.** Pins 7, 11, 18, 22, 26, 27.
  - **A few words.** "Balcony" (Pin 9), "headscarf styling hack!" (Pin 28), "Organizing empty notebooks by topics" (Pin 17).
- In the 642, the non-empty descriptions (287) have a median length of 216 characters. A quarter are 60 characters or shorter and a quarter are 458 or longer.
- Voice: first person and casual where an individual wrote it. "my fave way to organise jewellery is definitely cute pinboards" (Pin 11). "We absolutely love these nostalgic paper chains" (Pin 6). In the 642, 64 of 287 descriptions use I, my, we or our.
- Emoji: 85 of the 287 descriptions in the 642 contain at least one.
- Hashtags: 6 of the 34 and 94 of the 642 (15% of all, 33% of non-empty descriptions). Among those 94 the median is 5 per Pin. In the six I read they sit at the very end. Among the 100 most-saved of the 642 only 12 have any. They look like a habit carried over from Instagram and TikTok, not a Pinterest practice: the tags include "#jewelrytiktok" and "#bookstagram".

**Calls to action**

- A save or follow request appears in 4 of the 34: "Pin and follow for more!" (Pin 5, on the last video page), "Pin now for step-by-step inspo" (Pin 7), "Save this for your next creative moment" (Pin 14), "Save to come back to at the next journal session." (Pin 18).
- In the 642 it is 14 of 287 non-empty descriptions (5%).
- A question to the reader appears in 2 of the 37 (Pins 18 and 37).
- Pinterest recommends a save call to action (section 1). In practice most strong Pins here do not have one. Where it appears it is one short sentence at the end, and it names when the reader will use the Pin.

### Structure: who does what

- **The words on the image are the hook.** 17 of the 34 have a headline on the image; 6 more are a quote that is the image. The headline names the thing or the promise in 3 to 9 words (median 5): "WRAP TREND with cheese & charcuterie", "What to do with empty notebooks:", "HOW TO CLEAN YOUR ENTIRE HOUSE LIKE A MAID".
- **The title repeats the headline in search words.** All 10 Pins that have both a typed title and a headline on the image share their key words (Pins 1, 2, 3, 4, 5, 11, 14, 17, 18, 33). Pin 1: overlay "marry me BUTTER BEANS", title "Marry Me Butter Beans". Pin 17: identical. The loosest match is Pin 11: overlay "my favourite way to organise jewellery", title "How To Organise Necklaces (but make it cute)".
- **The description holds what the image cannot.** Ingredients and amounts (Pins 3, 4), difficulty and tools (Pin 5), where an item was bought (Pin 11), who it is for (Pin 18). It does not retell the title.
- **The image holds the content itself, not a teaser.** All 12 designed graphics put the full list, chart, recipe or quote on the image. None says "click to read". 20 of the 34 have no outbound link at all.
- **Links are a minority.** 11 of the 34 link to the creator's or a publisher's site, 2 to Instagram, 1 to Shuffles. In the 642: 436 (68%) have no outbound link, 81 link to Instagram, 3 to TikTok, 122 to another site. Among the 100 most-saved of the 642, 84 have no link.
- **Boards are named as plain topics.** Creators' own boards seen: "Christmas Decor", "Comfort Food", "My Recipes", "Workout Tips". Savers' boards: "small balcony - ideas", "2026 Reading Journal Ideas", "Journaling Ideas", "Cleaning Inspiration", "Mindset Quotes". Two to four words, a topic noun, often plus "ideas", "recipes" or "inspiration". Pinterest's editorial boards are phrased as an invitation instead: "Your guide to fibermaxxing", "Throw a whimsical party", "Motivational reminders to save".
- **Board descriptions are mostly empty.** Among the boards I read, the ones with a description belong to Pinterest or to professional creators (Pins 1, 2, 21, 37). Ordinary users' boards have none.

### Media

**Ratio**

- The 34: fourteen are 9:16, six are near 4:5 (4:5 to 5:6), four are 2:3, four fall between 3:4 and 2:3 (Pins 9, 18, 19, 34), four are taller than 9:16 (1:1.9 to 1:2.5), one is square, one is landscape.
- The 642: 267 are 9:16 (42%), 151 are 3:4 (24%), 82 are 4:5 (13%), 70 are 2:3 (11%), 60 are square (9%), 9 are landscape, 3 are taller than 9:16.
- The 100 most-saved of the 642: 45 are 9:16, 24 are 3:4, 14 are 4:5, 11 are square, 4 are 2:3.
- **This differs from the official advice.** Pinterest recommends 2:3 for images. In both samples 2:3 is a small minority and the phone-screen shape, 9:16, is the most common. Phone photos (3:4) and Instagram-shaped posts (4:5) come next. The likely reason is that people post straight from the phone camera, from screenshots and from short-video apps. I could not see how the feed crops 9:16 stills.
- By topic in the 642: food is 88% 9:16 (126 of 143). Quotes and mantras are most often square (21 of 50). Collages are all 9:16 (50 of 50).
- Very tall graphics (taller than 9:16) appear only among older blog-made infographics and recipe cards (Pins 2, 14, 15, 16).

**Photo or graphic**

- 20 of the 34 are a photo or video frame of a real thing. 12 are designed graphics. 2 mix the two (Pins 24, 26).
- By kind: recipe, DIY and home Pins are photos of the finished result. Lists, charts and quotes are graphics.
- The photos are ordinary. Phone snapshots, one low-resolution image (Pin 8, 471 x 597), a probable screenshot (Pin 10). No studio work outside the two professional food blogs.
- Single image: 31 of the 34. Multi-photo layouts: 3 (a step grid over a hero shot in Pin 2, a before and after stack in Pin 34, a collage in Pin 26).
- Who posted them: of the 26 Pins where the uploading account and its follower count are known, 13 come from accounts with under 1000 followers and 5 more from accounts with 1000 to 10000. Pin 3 has 60353 saves from an account with 83 followers. Saves did not track follower count. Some of these accounts re-uploaded other people's work (see "Not verified").

**Text on the image**

- Headline length: 3 to 9 words across the 17 headline Pins, median 5.
- Placement: upper third (Pins 1, 3, 14, 16, 17, 18, 20, 28, 31), centre (Pins 4, 10, 11, 19, 33), or between photos (Pin 2, and two of the three search-row Pins). Pin 5 puts it in the lower middle.
- Style in plain words: one or two typefaces. The commonest pairing is heavy capitals for the key words with a script or italic for the small words ("WRAP TREND" plus script, "Fun List" script plus capitals, "the ultimate" script plus "CAPSULE WARDROBE"). Colour is white on a photo or black on a pale background. A solid label behind the text appears on Pins 2, 4, 5 and 33.
- Contrast is not always good. Pins 3 and 10 put thin white type on pale backgrounds and still have 60353 and 38815 saves.
- Second layer of text: on recipe Pins the ingredient list is printed on the image under the dish name (Pins 1, 2). On charts and lists the body text is small and dense, readable only when the Pin is opened (Pins 14, 16, 17, 18, 20).
- A site name or handle in small type appears on 8 of the 34 (Pins 2, 14, 17, 18, 19, 20, 22, 25), usually at the bottom edge. It is a line of text, not a logo block. All eight are designed graphics; none of the plain photos has one.
- 9 of the 34 are photos with no added text. All nine are inspiration or finished-object shots.

**Video**

- 11 of the 34 are video or multi-page Pins. All are vertical; 10 are 9:16.
- Known lengths: 6.3, 21.5, 22.0, 30.7, 38.4 and 60.3 seconds, and 36.5 seconds of clips across the ten pages of Pin 4. Five of the six single videos are shorter than the 45 to 90 seconds Pinterest calls ideal.
- The cover frame is the finished result in 9 of 11. The two exceptions show the key action half done: the wrap being folded (Pin 4) and the scarf being tied (Pin 28).
- 6 of the 11 covers carry a headline (Pins 1, 3, 4, 5, 11, 28). 4 have no text (Pins 6, 7, 29, 30). 1 has only a spoken-caption fragment (Pin 27).
- On-screen text does the teaching. In Pin 5 each of 18 pages has one short spoken-style line, starting with the materials ("You will need: …") and ending with a save-and-follow line. Pins 35 and 37 work the same way.
- Four of the videos are cross-posts or reposts from Instagram (the link or a watermark shows it: Pins 6, 28, 29, 30). Pinterest advises removing other platforms' watermarks.

**Shelf life**

- Pin 24's save count rose from 19012 to 19016 between my two reads about an hour apart. I saw similar small rises on a few other Pins in the first session, but those first-read records were lost in the orb restart, so only Pin 24 is documented.
- Pins from 2013 and 2014 (Pins 19, 34) carry the highest counts in the sample: 190226 and 155673. This fits Pinterest's statement that Pins have "no set engagement window".

### What general creator advice adds

[A] Not evidence. Kept for contrast.

- "A headline of roughly three to eight words", in a top band, with a solid band or scrim behind it (https://pinpinterest.com/blog/pinterest-pin-text-overlay). The word range matches what I observed (3 to 9). The claim that nearly every Pin needs text does not: 9 of 34 strong Pins had none.
- "One main keyword per Pin, plus two or three close variations", main keyword first in the title (https://pindepth.com/blog/how-to-add-keywords-to-pinterest). Consistent with the typed titles here.
- Use few or no hashtags (https://pindepth.com/blog/pinterest-hashtags, https://auuptools.com/blog/pinterest-hashtags). Consistent with the staff statement in section 1.

## 4. Template skeletons

Each skeleton is abstracted from the Pins named under it. Slots are in the order a viewer meets them. The alt text slot is the same everywhere and comes from official guidance, because no Pin I read had creator-written alt text: one or two plain sentences that say what is in the picture and read out any words on it, up to 500 characters. Pinterest's automatic captions are the model for the register ("a pan filled with cheese and spinach on top of a blue table next to bread").

Size note for all: Pinterest recommends 2:3 at 1000 x 1500 for images and 9:16 at 1080 x 1920 for video. The Pins these come from are mostly 9:16. State the official recommendation as the default and the observed shape as the common alternative.

### Template 1: Recipe card cover

Abstracted from Pins 1, 2, 3, 4 and 27.

- **Suits:** a dish or drink the author made and can give exact amounts for.
- **Image:** the finished dish, close, from above or at a slight angle, filling the frame. Still or the first frame of a short video (20 to 40 seconds in the sources).
- **Overlay, line 1:** the dish name, 3 to 5 words, large, in the upper or middle third (Pin 1: "marry me BUTTER BEANS").
- **Overlay, line 2 (optional):** two or three benefit words (Pin 2: "COZY, COMFORTING, VEGAN") or the twist (Pin 4: "with cheese & charcuterie").
- **Overlay, body (optional):** the ingredient list, one item per line, smaller, over or under the dish (Pins 1, 2).
- **Title:** the dish name as people would search it, under 40 characters (Pins 1, 2, 3 are 18 to 21). Add a time or method word only if true ("One-Pan", "30-Minute").
- **Description, option A:** the recipe itself: time and servings, then ingredients with amounts (Pins 3, 4).
- **Description, option B:** two to four sentences: what it is, why it is easy, how long it takes, one variation (Pin 1). Optionally a short tail of diet or season phrases (Pin 2).
- **Board:** a plain meal-type board. Seen on creators' own copies: "Comfort Food" (Pin 2), "My Recipes" (Pin 35). Pinterest's own naming example is "Easy No-bake Dinners" (section 1).

### Template 2: Result-first how-to video

Abstracted from Pins 5, 6, 7, 11 and 28, and Pinterest's named examples 35 and 37.

- **Suits:** a craft, a styling trick, a home fix, an exercise: anything shown in steps in under a minute.
- **Cover frame:** the finished result in a real setting (Pins 5, 6, 7, 11).
- **Cover overlay:** one line that names the project in the author's voice, 5 to 8 words (Pin 5: "Let's make a floating centrepiece"; Pin 28: "My favorite scarf hack I use every week"). It may be left off when the result is striking (Pins 6, 7).
- **Screen 2:** materials. "You will need:" and a short list (Pin 5).
- **Following screens:** one step per clip, one short spoken-style line of text each (Pin 5: "Pipe cutters are quite easy to use! Just tighten and spin").
- **Last screen:** the result again, then one line asking for a save or follow (Pin 5: "Pin and follow for more!").
- **Title:** "DIY" or "How to" plus the object, under 45 characters (Pins 5, 11). A short aside in brackets is fine (Pin 11).
- **Description:** what the video does not show: difficulty, tools, sizes, where a material came from, answers to likely questions (Pins 5, 6, 11). First person. If there is no title, the first line of the description must name the project (Pin 6).
- **Board:** the project type or the occasion. Seen: "Christmas Decor", "Workout Tips".

### Template 3: Wordless inspiration photo

Abstracted from Pins 8, 9, 10, 12, 29 and 32.

- **Suits:** a corner of a home, an outfit, a table, a handmade object, a journal page: one idea that a photo explains by itself.
- **Image:** one vertical photo (3:4 or 4:5 in the sources) of the whole idea in its real setting, in natural light. Everything that makes it copyable is in frame (Pin 9: bench, ladder shelf, deck tiles, string lights).
- **Overlay:** none, or at most a three-word search phrase in small type (Pin 10: "Chic hosting ideas").
- **Title:** the sources have none. For a new Pin, write the phrase Pinterest generated for such images: object or space, plus "ideas" or "DIY" (Pin 8's page title begins "DIY Jewelry Display"; Pin 9's begins "Creative Small Balcony Ideas").
- **Description:** the sources have none or one word. For a new Pin, one or two plain sentences naming the space, the items in it and where one of them came from, in the manner of Pin 11.
- **Board:** space or object plus "ideas". Seen: "small balcony - ideas" (Pin 9), "2026 Reading Journal Ideas" (Pin 12).
- **Caution:** this template leans on Pinterest's own image reading. The title and description slots follow official guidance, not the observed Pins.

### Template 4: Numbered list Pin

Abstracted from Pins 12, 13, 14, 15 and 18.

- **Suits:** a set of ideas, prompts, tips or picks the author has gathered.
- **Image, option A:** a graphic with the whole list on it. Headline with the number largest, then the items in one or two columns (Pins 14, 18).
- **Image, option B:** a photo of one item from the list, with no text, and the list named in the title (Pins 12, 13).
- **Overlay headline (option A):** number, then topic, 4 to 6 words (Pin 18: "30 SHADOW WORK JOURNAL PROMPTS").
- **Footer (optional):** the author's handle in small type (Pins 14, 18).
- **Title:** number first, then an adjective, the topic and who or when it is for: "22 Beginner-Friendly Pottery Ideas For First-Time Clay Projects", "33 Exciting Fun Lists To Make When You Are Bored". Typed titles are 30 to 48 characters; put the number and topic inside the first 40.
- **Description:** sentence one says what the list is and who it is for. Sentence two names two or three items. Optional last sentence says when to come back to it (Pin 18: "Save to come back to at the next journal session.").
- **Board:** topic plus "ideas". Seen: "Journaling Ideas", "2026 Reading Journal Ideas".

### Template 5: Save-for-later chart

Abstracted from Pins 16, 17, 19, 20 and 31.

- **Suits:** a schedule, checklist, routine, cheat sheet or planner the reader will use again.
- **Image:** a designed page, pale background, dark text. The sources range from 3:4 to 1:1.95.
- **Overlay headline:** top quarter or third. Names the outcome in 4 to 9 words, in the largest type on the page (Pin 16: "HOW TO CLEAN YOUR ENTIRE HOUSE LIKE A MAID"; Pin 31: "How To Keep A Clean Home").
- **Overlay body:** the complete chart: columns or blocks with short labels (DAILY / WEEKLY / MONTHLY; MONDAY to SATURDAY; rooms; categories) and items of two to five words each.
- **Footer (optional):** site or handle in small type (Pins 17, 19, 20).
- **Title:** the headline in search words, with "checklist", "schedule" or "printable" where true. Pin 17 uses the headline unchanged.
- **Description:** one or two sentences: what the chart covers and how to use it (Pin 19's source page: "Here are some questions to ask yourself to help you develop a schedule that works for you.").
- **Board:** topic plus "inspiration", "tips" or "ideas". Seen: "Cleaning Inspiration", "Cleaning/Organizing".

### Template 6: Quote card

Abstracted from Pins 21, 22, 23, 24 and 25, with Pin 26 as the collage variant.

- **Suits:** a line the author believes, an affirmation, a reminder, a short reflection.
- **Image:** the words are the image. Either a plain or gradient background (Pins 22, 23, 25) or one simple picture behind the words (Pins 21, 24). Square, 4:5, 2:3 and 9:16 all occur.
- **Overlay:** the quote and nothing else. Short form: 5 to 9 words, large, centred (Pins 21, 23, 24). Long form: one paragraph of up to about 50 words at reading size, left-aligned (Pin 25).
- **Credit (optional):** a small handle or name under the quote (Pin 22).
- **Collage variant:** the short quote on a central scrap, ringed by cut-out stickers on a plain background, built in Pinterest's collage tool (Pin 26).
- **Title:** the sources mostly have none. For a new Pin, the first words of the quote or its theme plus "quote", in the manner of the titles Pinterest generated ("I Am Surrounded by Love", "Inspirational Quote: Grow Strong on the Inside").
- **Description:** the quote typed out in full as plain text (Pin 22), so the words can be searched. One more sentence at most.
- **Board:** theme plus "quotes". Seen: "Mindset Quotes", "Manifestation quotes and mantras".

## Not verified

**Could not access**

- **Search results.** Logged-out search is covered by a sign-in dialog after the first row. I have no evidence about what ranks at the top of search for any query, and no Pin here was chosen for that reason.
- **Rendered counters.** The numbers are from page data and the embed endpoint, not from the visible page. I did not confirm how Pinterest labels or rounds them on screen, or what each reaction type number means.
- **Pinterest Trends tool, the Pinterest Predicts PDF, Pinterest Academy.** Not opened.
- **The API reference pages on developers.pinterest.com.** They did not render for me. API limits come from Pinterest's `api-description` repository on GitHub.
- **The 2017 hashtag announcement and the 2024 Portuguese staff post.** Known only through the secondary sources named in section 1.
- **Pages after the cover of multi-page and video Pins.** I saw the cover image and read the on-page text from the data. I did not watch the videos or hear the audio.

**Could not confirm**

- **Whether the 40-character title cut-off applies to ordinary Pins in today's apps.** It is stated on the ad-spec pages; I did not see a feed.
- **The canvas size behind the safe-zone pixel values**, and why the organic page says bottom 790 px where the Idea ad spec says 440 px.
- **Board name and board description length limits.** Not on the help pages I read; no `maxLength` in the API description.
- **A minimum image resolution.** Not published where I looked.
- **How the feed shows a 9:16 still image.** Pinterest says images taller than 2:3 "might get cut off". Most strong Pins here are 9:16 anyway. I could not see the crop.
- **Whether hashtags change distribution at all.** Pinterest's staff answer says they act as plain search words. No Pinterest source says they help or hurt.
- **Whether topic tags can be added after publishing**, and which tags any of these Pins carry. Tags are invisible to viewers.
- **Whether the creators are personal or business accounts.** The page data I read does not say. Several are clearly small blogs or publishers (Pins 1, 2, 14, 22, 27).
- **Creator-written alt text.** None was visible in the data for any Pin. I cannot say how many creators write it.
- **Original publish dates, original boards and original text** for Pins reached through someone's saved copy. A saver can edit or blank the title and description, so "no title" on a copy does not prove the creator published without one.
- **Who made each Pin.** The creator field names the uploading account. At least four Pins are re-uploads of someone else's work (Pins 16, 17, 28, 30), and I could not check the others.
- **Video length for Pins 3, 29 and 30.**
- **Pin 36.** Read once; the cached record was lost and I did not re-read it.
- **Whether an empty description field in the embed endpoint always means no text on the page.** Pin 26 shows it does not.

**Limits of the sample**

- 34 strong Pins and 642 listed Pins, English-language, from food, craft, home, organising, journaling and quotes. No travel, beauty or outfit Pins were examined closely.
- The 642 were chosen by Pinterest's editors, so they reflect editorial taste as well as performance.
- I found no organic carousel Pin and only one collage Pin.
- The counts cannot show cause. A trait common among strong Pins may be just as common among weak ones; the only comparison I ran (the 100 most-saved of the 642 against all 642) showed similar ratios, fewer hashtags and fewer links among the most-saved.

