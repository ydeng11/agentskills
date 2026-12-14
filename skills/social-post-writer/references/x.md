# X (Twitter) posts

Read this when the post is for X. The limits were checked and the posts were read on 2026-12-12. Recheck a limit against its linked source when a post depends on it.

X is a fast timeline of text from strangers. The posts that travel sound like one person saying one specific thing out loud, and they stop the moment the point lands. Text can carry a post alone. Add an image when the image is the evidence or the joke.

Find out two things when they matter: whether the account is paid (long posts and editing need one), and which language the post is in (Chinese, Japanese and Korean characters cost double).

## Format facts

- Length: 280 weighted characters. Hard limit. Latin letters, digits, punctuation, spaces and line breaks weigh 1. Emoji, CJK characters and full-width punctuation such as ，and 。weigh 2, so a Chinese post holds 140 including its punctuation. Every URL costs 23 and attached media costs 0. Count a post with `scripts/check_post.py --platform x --body-file post.txt --max-body 280`, one file for each post of a thread. The script misses a link written without `http://` or `https://`, which X still counts as 23. [Counting characters](https://docs.x.com/fundamentals/counting-characters)
- Long posts: up to 25,000 characters, paid accounts only. The timeline shows about the first 280 weighted characters and then "Show more", so that opening must work as a complete post. [X Premium](https://help.x.com/en/using-x/x-premium)
- Threads: each post has its own 280. Four or more posts are cut in the timeline with "Show this thread". A thread cannot be edited, so tell the user to check every post before it goes out. When the user asks for a thread, also say that a paid account could post the same text as one long post. [Create a thread](https://help.x.com/en/using-x/create-a-thread)
- Media: X staff announced 20 photos and videos per post on 2026-11-12. The help centre still says 4, and free accounts are unconfirmed. Plan for 4 unless the user's composer shows more. [Announcement](https://x.com/dinkin_flickaa/status/2120946118267732158)
- Images: a single photo shows in full between 2:1 wide and 3:4 tall. X does not publish how it crops two to four images, so keep the subject near the centre. [Posting photos](https://help.x.com/en/using-x/posting-gifs-and-pictures)
- Video: the help centre gives a free account 140 seconds, and the API documentation says 20 minutes. Keep a clip under 140 seconds. [X videos](https://help.x.com/en/using-x/x-videos)
- Alt text: up to 1,000 characters per image. Write it for every image. [Image descriptions](https://help.x.com/en/using-x/add-image-descriptions)
- Hashtags: X recommends no more than 2. [Hashtags](https://help.x.com/en/using-x/how-to-use-hashtags)
- Links: X staff said repeatedly from April 2025 to July 2026 that posts with links are not down-ranked. Outside measurements from 2025 disagreed, and those from 2026 agree. Write the post to work for a reader who never clicks.
- Editing: paid accounts only, within 1 hour. On a free account a post is final, so check it before it goes out. [Edit post](https://help.x.com/en/using-x/edit-post)

## How strong posts read

The counts come from 82 English posts by individuals with 10,000 or more likes, posted in 2025 and 2026. "Of 34" refers to the posts studied closely.

Wording:

- Spoken and first person: 50 of 82 use "I", "my", "me" or "we".
- Two registers are both normal: lowercase texting style (30 of 82 contain no capital letter) and standard sentence case. Write in the one the user already uses.
- Short. The median is 102 characters, and 57 of 82 are a single sentence.
- The last full stop is usually dropped: 57 of 82 end on a letter or digit.
- Specific nouns and numbers carry the post: "a tick in his hair", "three shrimp one by one", "that is not a W-2 position".
- The surprise comes last and nothing follows it. No explanation, no "lol".
- Emoji are rare (5 of 82): a single one at the end to set the tone.
- Posts start on the point. None of the 34 opens with a greeting, "hot take:" or "unpopular opinion:".

Structure:

- One idea per post.
- Hashtags are nearly absent: 4 of 82, each a show's own tag on the night of its finale.
- Links stay out of the main post (1 of 82). Authors add a link, a credit or a plug as a reply to their own post after it has travelled.
- Nobody asks for a follow, like or repost (0 of 34).
- The first post of a thread is a complete post. None of the four threads numbers its posts.
- Quote posts are the shortest form, with a median comment of about 35 characters, because the quoted post supplies the context.
- Commentary is fast. The strong TV posts went up within hours of the episode or the news.

Media:

- Half the sample carries media (41 of 82). Jokes and stories are mostly text only, and TV commentary mostly has an image or a clip.
- One image is the norm: 18 of 33 photo posts.
- With an image, the caption is short (median 82 characters) and does one job: label it, misapply it to something else, say what the photo looks like it is about to do, prove a claim, hold a list too long for the text, or stand for the author's mood. It never describes what the viewer can already see.
- Screenshots are cropped to the relevant part. A notes-app list holds what 280 characters cannot.

Common advice that the strong posts do not follow: opening with a hook line and 👇, numbering thread posts "1/", ending with a call to action, and adding hashtags for reach.

## Templates

Each template is a move that worked in the posts cited under it. Never reuse an example's wording or subject. Lengths are what the source posts used.

### Deadpan reframe

- Suits: a small observation about daily life, or a true thing about a show, book or franchise that nobody has phrased yet.
- Shape: a familiar thing or saying, then a literal or mock-serious account of it, with the unexpected phrase last. One or two sentences, 60 to 150 characters, text only.
- Seen in: "Seeing a black cat is actually good luck because you get to see a cat" ([@oeufs_brouilles](https://x.com/oeufs_brouilles/status/2120608202266227164), 117K likes).
- Why it worked: the turn sits in the final words, and the whole post reads at a glance.
- Vary it: switch register mid-post, from casual to mock-formal.

### Fond interrogation

- Suits: an opinion on a show, book or habit when the user has one exact example.
- Shape: a stance in a few words, one exact detail or quoted line, a literal-minded objection, two or three questions that get shorter and odder, then a short demand. 100 to 150 characters.
- Seen in: "I love hallmark movies. "I'm the town christmas pageant director". that is not a W-2 position. how do you buy groceries. Do you eat tinsel. answer me" ([@_hood_mona_lisa](https://x.com/_hood_mona_lisa/status/2131086417392529637), 34K likes).
- Why it worked: affection first, then practical questions asked with a straight face.
- Vary it: a concession, "but", then a firm comparison against something everyone knows ([@therealsupes](https://x.com/therealsupes/status/2006586338288742831), 22K likes).

### Tiny story with a last-clause turn

- Suits: a personal anecdote, an overheard moment, something a child or relative said.
- Shape: who and where in one clause, what happened with one or two odd concrete details, then the turn as the final clause, ideally in someone's exact words. 170 to 280 characters, past tense, no moral.
- Seen in: "I was at the airport the other day and saw a kid with dinosaur luggage. I asked the parents where they got it so I could buy it for myself. / The kid, thrilled I liked their bags, spent the next 10 minutes roaring and stomping at me like a dinosaur. I roared back" ([@alanisnking](https://x.com/alanisnking/status/2123080577536680006), 3.5K likes from 35K views).
- Why it worked: the odd true details earn trust, and the three-word closer has nothing after it.
- Vary it: the sincere version runs "what I used to assume, what I understand now, how that feels" ([@maramarvellous_](https://x.com/maramarvellous_/status/2123368564954431585), 60K likes).

### Field-note lesson

- Suits: a how-to, a hobby or parenting lesson, a money-saving tip. It can be a joke, advice, or both.
- Shape: where the knowledge comes from, a colon, then the rule as a flat statement, or two parallel cases where only the ending differs. One to three sentences.
- Seen in: "9 years of parenting has taught me this: the only permanent way of cleaning is throwing things away." ([@jecwick](https://x.com/jecwick/status/2122449044261994780), 3.1K likes).
- Why it worked: a credential in numbers, then one blunt rule with no hedging.
- Vary it: give a personal practice with real quantities and put the general lesson last, as in "Reading isn’t expensive if you know where to go." ([@SketchesbyBoze](https://x.com/SketchesbyBoze/status/2131281538289713596)).

### Picture plus plain caption

- Suits: something seen or found, a pet or family moment, a show compared with something it resembles.
- Shape: one photo or short clip, plus a caption of 10 to 90 characters that does one of the caption jobs listed above. No adjectives about the image.
- Seen in: "My grandpa put this on his bedroom door to let us know he was taking a nap", with a photo of him holding a hand-drawn sticky note ([@callmecadette](https://x.com/callmecadette/status/2121367340973490246), 172K likes).
- Why it worked: the caption says only who and why. It never says "cute".
- Vary it: put the wrong image under a pointing caption and let the mismatch make the argument, as in "every shot from the stranger things finale looks like this" over a still from a cheap music video ([@kennixonette](https://x.com/kennixonette/status/2006879179225411964), 278K likes).

### Quote post

- Suits: reacting to news about a show or book, answering a question someone asked the timeline, disagreeing with a take.
- Shape: as a label, the quoted post carries the context and the comment is a three-to-eight-word name for it. As an answer, the user's own practice with a name and two or three concrete details, then a plain recommendation. As a rebuttal, the other side's own line in quotes, a one-word concession, then the verdict.
- Seen in: "Not the white lotus quarter quell", quoting news of an all-stars season ([@mellieesinatraa](https://x.com/mellieesinatraa/status/2130025100015714388), 52K likes, more than the news post).
- Why it worked: it maps one show onto another in six words.
- Vary it: the answer form gave a habit a name and repeated it, as in "…I highly recommend Café Bedtime" ([@Caol_MacCormaic](https://x.com/Caol_MacCormaic/status/2122745686169170230), 55K likes).

### Claim plus image, then replies to yourself

- Suits: a recommendation or list, a better way of doing something, a thing the user made.
- Shape: one line of 80 to 100 characters that claims or labels, plus one to three images that hold the list, the method or the proof. Later, as replies to the same post: an extra item, then credit and the source link, with any plug last.
- Seen in: "i can’t believe someone solved recipe design decades ago and everyone just decided to ignore it", over one image of a recipe drawn as a table ([@juanbuis](https://x.com/juanbuis/status/2082162851553398821), 115K likes, 44K bookmarks).
- Why it worked: the image is the whole lesson, and holding the link back kept the post complete for people who never click.
- Vary it: put the list in a notes-app screenshot and invite additions in a reply ([@bangbyers](https://x.com/bangbyers/status/2006579931271307456), 100K likes).

### Explainer: thread or long post

- Suits: a how-to with steps, the background behind an opinion, a ranked list with reasons, a build log.
- Shape, thread: the first post says why this is being written and what the reader will understand by the end. Each later post makes one claim with its own image. The last post is a practical pointer, with no recap.
- Shape, long post: the first 280 characters hold the thesis, what the user did and the key numbers. Then dash or numbered items and a short close. No headings.
- Seen in: a 17-post thread on the history of a suit cut ([@dieworkwear](https://x.com/dieworkwear/status/2131548303380844969)), and a long post that opens "Weekend hack: HackerTube. I was annoyed with YouTube's recommendations…" ([@karpathy](https://x.com/karpathy/status/2116957135661945283), 52K likes).
- Why it worked: a reader who stops at the first post, or at "Show more", already has the point.
- Vary it: a thread works on a free account. A live thread starts with a complete situation and labels each later post "UPDATE:" ([@Joseph_Fasano_](https://x.com/Joseph_Fasano_/status/1628223577030815746), 19K likes).

## Limits of this evidence

- The 82 posts were found through editors' weekly roundups, so they lean toward humour, family moments and TV fandom. How-to and recommendation posts by ordinary accounts are under-represented.
- The thread and long-post shapes rest on four examples each, and three of the long posts are by famous accounts.
- Only English posts were studied. For another language, read a handful of current strong posts in that language first.
