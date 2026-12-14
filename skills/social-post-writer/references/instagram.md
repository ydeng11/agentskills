# Instagram posts

Read this when the post is for Instagram. The limits were checked and the posts were read on 2026-12-12. Recheck a limit against its linked source when a post depends on it.

An Instagram post is its media. People see a photo, the first slide or the first second of a video, and only then a line of caption. So choose the format first (single photo, carousel or Reel), plan the first slide or the first second, and write the caption last, sized to what the media leaves unsaid. A caption can be four words, or nothing at all.

Find out what the user has to show before drafting: the photos or footage they have or can make, and whether they will speak or appear on camera. With only words and no pictures, the post becomes text on slides.

## Format facts

- Caption: 2,200 characters. Hard limit. `scripts/check_post.py` leaves out spaces and line breaks, so treat its number as a floor and check the app when a caption is close. Search reads captions, so put the words a searcher would use there. [IG User Media reference](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media)
- Characters shown before "more" in the feed: unconfirmed. The often-quoted 125 is Meta's recommended length for ad text. Make the first line complete in 80 characters or fewer.
- Hashtags: the help centre says up to 5 per post, since December 2025. The API reference still says 30. Write to 5. [Use hashtags](https://help.instagram.com/351460621611097)
- Carousel: up to 20 photos and videos. Hard limit. One orientation applies to every item, and the first item is what the feed and the profile grid show. Slides cannot be added after posting. [Carousel posts](https://help.instagram.com/269314186824048)
- Photo shape: the app keeps any ratio between 1.91:1 wide and 3:4 tall and crops the rest. The API stops at 4:5. Use 3:4 (1080 x 1440) for phone photos, and 4:5 (1080 x 1350) when the user posts through a scheduling tool. [Photo resolution](https://help.instagram.com/1631821640426723)
- Reels: up to 20 minutes, between 1.91:1 and 9:16. A Reel over 3 minutes is not recommended to people who do not follow the account, so stay under 3 minutes. The cover cannot be changed after upload. [Reels](https://help.instagram.com/270963803047681)
- Reel text: Meta publishes safe zones for ads only. Keep text out of the top 14%, the bottom 35% and 6% at each side. [Reels ad specs](https://www.facebook.com/business/ads-guide/update/video/instagram-reels)
- Alt text: Instagram writes it automatically, and the user can replace it. [Alt text](https://help.instagram.com/503708446705527)
- Links: a clickable link in a post needs a paid Meta One subscription. Point to the link in the bio. [Meta One links](https://www.meta.com/help/subscriptions/1121274400471172)

## How strong posts read

The counts come from 31 posts by individuals with high visible like counts: 23 feed posts and 8 Reels. One has no caption, so caption counts are out of 30.

Wording:

- A person talking to people who already know them: "you guys", "y'all", contractions everywhere.
- Standard sentence case is the majority (23 of 30) and deliberate lowercase a minority (6 of 30). Write in the one the user already uses.
- The first line names the post or states the news. 12 of 30 read like a title, such as "26 to 16 🎈" or "How I color my drawings 🌈".
- No first line is a question or a curiosity hook (0 of 30), and 21 of 30 run 80 characters or fewer.
- Emoji are sparse. 14 of 30 have none and 13 have one to four, at the end of a line.
- Recommendations are owned opinions with a reason, and two include a criticism.

Structure:

- Caption length runs opposite to how much the media already says. Photo dumps run 37 to 254 characters, Reels 51 to 806, how-to carousels 386 to 1,241, text-on-slide carousels 3 to 275, and recommendation roundups 1,523 to 2,200.
- Most captions ask for nothing (18 of 30). "Save this" appears once. "Share" and "tag a friend" never appear.
- Most use no hashtags (20 of 30, and 11 of the 13 posts with 50K or more likes). Those that have any put them on the last line, mostly one to five topic tags.
- Nobody pastes a URL.

Media:

- Portrait is the default. Phone photos are 3:4, designed slides are mostly 4:5, and all 8 Reels are 9:16.
- The carousel is the main feed format (17 of 23), with 3 to 18 slides and a median of 10.
- The first slide of a photo dump shows the creator in the place or at the occasion (5 of 7). The first slide of a how-to shows a title plus the finished result (4 of 4).
- Photo dumps carry no added text (6 of 7), and the photos look like handheld phone pictures.
- Every Reel starts with the action already under way, with text on screen within 1 second and the premise or the finished result within 5 seconds (8 of 8).
- All 8 Reels use the creator's own voice, and 7 burn in subtitles. Lengths run 28 to 179 seconds.
- Only one caption of 30 repeats the text of its own cover.

Common advice that the strong posts do not follow: opening the caption with a question or a curiosity hook, ending with "save and share" or a "follow me" slide, and adding a block of hashtags or search phrases.

## Templates

Each template is a move that worked in the posts cited under it. Never reuse an example's wording or subject. Lengths are what the source posts used.

### Title-line photo dump

- Suits: everyday life. A week, a trip, a birthday, a small piece of news.
- Shape: 8 to 18 phone photos at 3:4 with no added text. The cover shows the user in the place or at the occasion, and the last slide is the thing the caption named. The caption is one line of 10 to 60 characters, a title built from one or two specifics. No hashtags.
- Seen in: "26 to 16 🎈", over one birthday photo per age, newest first ([@haleypham](https://www.instagram.com/p/DgntYNLk9N2/), 127.9K likes).
- Why it worked: the title explains the order of the photos, and the photos need no other words.
- Vary it: tell a piece of news with up to three plain text stickers, as in "HQ secured 🤓" ([@mkbhd](https://www.instagram.com/p/DgQSOpsltN8/), 231K likes). The shortest form is one photo with a four-word caption, or none.

### Photos with a reflection

- Suits: a personal reflection, a milestone, an opinion about the user's own life.
- Shape: ordinary unposed photos from the same weeks, with no text on them. The caption runs 700 to 950 characters: the news or the uncomfortable thought stated straight, one concrete memory, what the user has decided, then a small last line. No request and no hashtags.
- Seen in: "There's so many wonderfully magical moments of my life that i'll never share online…", over 18 plain photos of home life ([@elyse_myers](https://www.instagram.com/p/DeFxXMHDVj4/), 11.8K likes).
- Why it worked: the caption says something the photos cannot, so each does one job.
- Vary it: for good news, put the fact on the cover and in the first five words, and close on a joke about yourself ([@jackbenedwards](https://www.instagram.com/p/DdHTriqmwNq/), 115.8K likes).

### One-claim text carousel

- Suits: an opinion, a lesson or commentary, when the user has words and few pictures.
- Shape: 3 to 9 slides at 4:5 on one background. The cover is the claim in six words or fewer, plus one line giving the user's standing to say it. Then one idea per slide in 25 to 60 words. The close restates the claim. The caption is almost nothing.
- Seen in: a cover reading "Health is political." with "(a timely reminder from a fitness coach who values science)" beneath it, and a caption of three emoji ([@soheefit](https://www.instagram.com/p/DfVBY5hGacu/), 3.9K likes).
- Why it worked: the post still makes sense when someone shares it without the caption.
- Vary it: make the claim one drawing or chart, and let the caption be the honest feeling behind it ([@lizfosslien](https://www.instagram.com/p/DXE749tANg6/), 2.4K likes).

### Numbered how-to carousel

- Suits: a how-to or hobby method. Drawing, editing, a recipe, a craft.
- Shape: 6 to 15 slides. The cover is a title plus the finished result, with before and after side by side when the user has both. Each step slide has a large number, a short step name and the same subject at that stage. The caption runs 380 to 1,250 characters: why this exists, one tip that is not on the slides, then one to five topic tags.
- Seen in: "How I color my drawings 🌈", with a cover titled "GUIDE TO DRAWING COLORS" and six numbered step slides ([@zephy.fr](https://www.instagram.com/p/DZNZuUXgkfK/), 24.8K likes).
- Why it worked: the same subject appears throughout, so the only thing that changes is the step.
- Vary it: put the whole method on slide 1 as one illustrated card worth saving, then show the real result ([@cafemaddy](https://www.instagram.com/p/DcGt_adjSF2/), 11K likes).

### Slide-by-slide roundup

- Suits: recommendations and reviews. Places to eat, books read, things bought.
- Shape: 8 to 13 slides, one close phone photo per item with no text, in the order the caption discusses them. The caption runs 1,500 to 2,200 characters, so watch the limit. It gives one short paragraph per item: the name, the @handle, a verdict stated as the user's own taste, and one concrete reason. Include at least one disappointment.
- Seen in: "These are some of the best things I've eaten in NYC recently, with some thoughts to go along with them.", with verdicts such as "Thin but not TOO thin. CRISPY EDGES." ([@alex_delany](https://www.instagram.com/p/Deujr--IFki/), 3.4K likes).
- Why it worked: paragraph n matches slide n, so the caption reads as notes on what the viewer is looking at.
- Vary it: design the slides with top picks before the full list, and ask for the reader's own pick, as in "mid year reading wrapped 📚✨" ([@marcereads](https://www.instagram.com/p/DaLO73OiBY5/), 1.1K likes).

### Talk-to-camera Reel

- Suits: an opinion, a short personal story, a recommendation with a reaction.
- Shape: 28 to 180 seconds at 9:16 in the user's own voice. In the first second the user is already talking, with the topic readable as a subtitle or a one-line title. No greeting. It ends on the punchline with no recap. The caption is one line under 65 characters: a second joke, or the sentence the user wants remembered.
- Seen in: a 28-second story about being told she cannot wear red, captioned "maybe the red sweater will distract from my rosacea" ([@elyse_myers](https://www.instagram.com/reel/Dd9pF20PPPL/), 53.5K likes).
- Why it worked: the story starts on its first word, and the caption does not summarise it.
- Vary it: for recommendations, show each pick and then someone's reaction to it ([@jackbenedwards](https://www.instagram.com/reel/DU3aXH_jTyg/), 397.9K likes).

### Voiceover process Reel

- Suits: a recipe, a craft, a how-to, any process worth watching.
- Shape: 60 to 135 seconds at 9:16, voiceover with subtitles. The first second is the best-looking shot, or the problem as an object in frame. Within 5 seconds the user says what this is and shows the finished result. Then one close shot per step, with amounts or settings on screen. The caption names the thing and says who it is for.
- Seen in: "(Part 3) Tteokonomiyaki is back :)", a Reel that opens on her face behind a whole cabbage ([@cafemaddy](https://www.instagram.com/reel/DgEOS91NDW9/), 13.1K likes).
- Why it worked: the problem and the finished result are both on screen inside 4 seconds, and the amounts are readable in the video.
- Vary it: for a screen tutorial, show the finished result scrolling on a phone in the first 3 seconds ([@sleepy.tofu](https://www.instagram.com/reel/DWlv-tlEnVQ/), 20.6K likes).

## Limits of this evidence

- The sample is 31 posts chosen by hand. It is English-language, heavy on food and books, and mostly from accounts with hundreds of thousands of followers, so like counts say little about a small account.
- "Strong" means a high visible like count. Views, saves and shares are hidden from logged-out visitors.
- Reel audio was not heard. What is said is known only from burned-in subtitles.
