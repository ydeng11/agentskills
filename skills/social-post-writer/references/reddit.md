# Reddit posts

Read this when the post is for Reddit. The limits were checked and the posts were read on 2026-12-12. Subreddit rules change, so read the live rules for the target subreddit every time.

A Reddit post is written for one subreddit. That community's rules and habits decide the form: whether a title needs a prefix, whether a body is allowed at all, how long it runs, and whether an image can be the post. What travels is a plain first-person account in which the title says the whole thing and the body stops when the story stops. Anything that smells of promotion gets removed.

Settle three things before drafting: which subreddit, what its rules say about AI-assisted writing and self-promotion, and the exact title, because a title can never be edited after posting. The user's account carries the risk of removal or a ban, so tell them what the rules say and let them decide.

## Read the subreddit first

- Read the rules, the sidebar and the 10 to 20 top posts of the past year that are the same kind as the user's post.
- How to fetch them: open `https://www.reddit.com/r/<subreddit>/top/?t=year` with a page-reading tool. That returned the sidebar rules and the top posts for 5 of 7 subreddits tried. Reddit's JSON endpoints, old.reddit.com and a headless browser were all blocked without a login.
- When Reddit blocks the fetch, ask the user to paste the live rules. The Arctic Shift archive (`https://arctic-shift.photon-reddit.com/api/subreddits/rules?subreddits=<name>`) returns rules, but its copies were almost two years old and two had since changed.
- Take these from the rules: a required title prefix and its exact form, whether flair is required, whether a body is required, banned or has a minimum length, which post types are allowed, and what is said about self-promotion, links and AI-written or AI-assisted text.
- Take these from the top posts: the shape of the titles, typical body length, the emotional range (jokes only, confessions, arguments, blunt verdicts), and what the poster does in the comments.
- When the user has not named a subreddit, suggest two or three that fit and say how their norms differ. A funny family story fits r/CasualConversation (positive only, no venting) or r/tifu (the poster's own mistake, 750 characters or more, a TL;DR), and it would be written differently for each.

## Format facts

- Title: 300 characters, and it cannot be changed after posting. Site-wide hard limits. [API docs](https://www.reddit.com/dev/api/), [Editing posts](https://support.reddithelp.com/hc/en-us/articles/205191195-Can-I-edit-my-posts-and-comments)
- Required title prefixes are subreddit rules, and a post without one is removed: "TIFU" in r/tifu, "CMV:" in r/changemyview, "ELI5:" in r/explainlikeimfive, "LPT" in r/LifeProTips.
- Body: 40,000 characters. Site-wide hard limit. Whether a body is allowed is a subreddit rule: r/AskReddit allows none, r/tifu requires at least 750 characters and r/changemyview at least 500.
- Formatting: Markdown pasted into the mobile app shows as literal symbols. Deliver the body as plain paragraphs separated by blank lines. [Formatting](https://support.reddithelp.com/hc/en-us/articles/205191185-How-do-I-format-my-comment-or-post)
- Post types: text, image, video, link and poll, each allowed or refused per subreddit. r/books and r/movies refuse image-only posts. Image and video posts can carry body text.
- Flair and spoilers: pick flair from the subreddit's list where it is required. Tag a post that discusses an ending as a spoiler and wrap plot details in `>!text!<`.
- Self-promotion: Reddit's spam rule asks for "authentic content into communities where you have a personal interest", and 13 of 16 subreddits read have their own rule against promotion. Leave out any link to something the user owns unless the live rules allow it. [Spam](https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam)
- AI, site-wide: AI-made content is "generally allowed", subject to each community's rules. Presenting it as human-generated is prohibited. [Policy](https://support.reddithelp.com/hc/en-us/articles/41180423371156-Manipulated-Content-and-Misleading-Behavior)
- AI, by subreddit: many communities ban it. r/CasualConversation says "No AI", r/changemyview requires "500+ human-generated characters", and some rules cover text that AI rewrote or proofread. A post drafted or polished with this skill is AI-assisted. Check the target subreddit's AI rule before drafting and tell the user what it says. Where AI text is banned, help with the angle, the title and feedback, and have the user write the post in their own words.

## How strong posts read

The counts come from 31 top posts across 16 subreddits. 27 of them have body text.

Across most subreddits:

- First person, about the poster's own experience: 24 of 27 bodies.
- The title says the thing. 27 of 31 state the event, claim or question outright, as in "TIFU by taking a nap so hard I showed up to work 9½ hours early".
- Titles are one plain sentence with a median of 67 characters. None has a hashtag.
- Conversational and left a little rough. Typos stay in top posts, and only one opens with a greeting.
- Specifics over adjectives. 17 of 27 bodies contain figures (prices, sizes, durations, dates) and 7 quote someone's exact words.
- Short. The median body is 901 characters, about 150 words.
- Plain paragraphs. None of the 27 uses headings or lists.
- Posts stop when the story stops. 21 of 27 end on the punchline, the verdict or the last fact, and 2 end on a question.
- No calls to action, and no links to anything the poster owns.
- Posters stay in the thread and answer. Of 13 whose comments could be read, 12 replied.
- When an image is the post, it is a plain photo with no overlay text or watermark, and 10 of 11 media posts explain the making in the body.

What varies by subreddit:

- Whether the title is the whole post: questions in r/AskReddit and r/explainlikeimfive have no body, while r/tifu and r/changemyview set a minimum length.
- Body length: captions of 84 to 221 characters in craft subreddits, against book reviews of 1,058 to 4,289.
- Mood: r/CasualConversation bans venting and controversy, r/TrueOffMyChest exists for them, and r/books and r/movies reward blunt verdicts.

Common advice that the strong posts do not follow: writing a teaser title, formatting the body with headings and bullets, ending with a question to drive comments, and adding a link to the poster's own site.

## Templates

Each template is a move that worked in the posts cited under it. Never reuse an example's wording or subject. Lengths are what the source posts used.

The live rules of the target subreddit override every template.

### Small true story

- Suits: conversational and confessional subreddits such as r/CasualConversation and r/TrueOffMyChest. Match the mood the subreddit allows.
- Shape: the title is who and what happened, as one plain first-person sentence. The body runs 745 to 1,904 characters: a sentence or two of setup, the events in order with the actual words people said or texted, then the turn on its own line. Then stop.
- Seen in: "My dad sent the worst text ever and we've been absolutely crying laughing over it" ([r/CasualConversation](https://www.reddit.com/r/CasualConversation/comments/1w7oflj/my_dad_sent_the_worst_text_ever_and_weve_been/), 34K upvotes).
- Why it worked: the title promises one specific thing and the body delivers it in the real words.
- Vary it: put the reversal in the title, as in "I hate my SIL with all my being and now she went and saved my son" ([r/TrueOffMyChest](https://www.reddit.com/r/TrueOffMyChest/comments/1qdkby7/i_hate_my_sil_with_all_my_being_and_now_she_went/), 4,536).

### TIFU confession with TL;DR

- Suits: r/tifu, and other subreddits that prescribe a story format by rule.
- Shape: the title is "TIFU by" plus the mistake stated completely, in 62 to 75 characters. The body runs 781 to 1,540 characters: where and when, what the poster did step by step, the moment they realised, the consequence in figures, then "TL;DR:" and one dry sentence.
- Seen in: "TIFU by saying to Natalie Portman that she looks a lot like Natalie Portman" ([r/tifu](https://www.reddit.com/r/tifu/comments/1ssj777/tifu_by_saying_to_natalie_portman_that_she_looks/), 23,365).
- Why it worked: the whole mistake is in the title, so the body only has to show how it happened.
- Vary it: write it in the present tense when it has just happened. It must be the user's own mistake.

### Defended view

- Suits: r/changemyview and other debate subreddits.
- Shape: the title is "CMV:" plus one specific, arguable claim in about 100 characters. The body, 878 characters in the source, restates the claim with its main reason, meets the strongest objection, and adds a caveat the user already accepts.
- Seen in: "CMV: Allowing Redditors to hide their post and comment history degrades the quality of the platform." ([r/changemyview](https://www.reddit.com/r/changemyview/comments/1upujvl/cmv_allowing_redditors_to_hide_their_post_and/), 3.3K upvotes and 1.3K comments).
- Why it worked: the claim is narrow enough to argue with, and the body meets the best objection before anyone raises it.
- Vary it: add what kind of evidence would change the view. The user must actually hold it and reply to challengers within 2 hours.

### Just finished it, here is my verdict

- Suits: commentary on a book, film or show, in subreddits that accept text opinion posts (r/books, r/movies, r/television).
- Shape: the title is the work's name plus the verdict or thesis, with no spoilers. The body runs 395 to 1,267 characters: how the user came to the work, the reaction stated plainly, then two or three specific things in the work that caused it. It ends on the verdict.
- Seen in: "I just finished Atlas Shrugged. And I hated it." ([r/books](https://www.reddit.com/r/books/comments/1xuuk72/i_just_finished_atlas_shrugged_and_i_hated_it/), 4,201 with 1,592 comments).
- Why it worked: a blunt verdict in the title gives everyone something to agree or argue with.
- Vary it: state a thesis about the work and end on one comparative question, as in "The Sopranos figured out something about TV nobody else has topped…" ([r/television](https://www.reddit.com/r/television/comments/1xutruv/the_sopranos_figured_out_something_about_tv/), 3,219).

### Title-only question

- Suits: question subreddits (r/AskReddit, r/explainlikeimfive, r/NoStupidQuestions).
- Shape: the title is the entire question, self-contained, in 56 to 111 characters, in the subreddit's own form. There is no body.
- Seen in: "ELI5: How did the explorers from hundreds of years ago provide drinking water to their crew for months on end?" ([r/explainlikeimfive](https://www.reddit.com/r/explainlikeimfive/comments/1p63ha4/eli5_how_did_the_explorers_from_hundreds_of_years/), 6,437).
- Why it worked: a concrete question many people have half-wondered about, which needs no context to answer.
- Vary it: for a request, put the situation and its constraints in the title, as in "My crush is coming over… I need a movie that says “I have great taste” but also…" ([r/movies](https://www.reddit.com/r/movies/comments/1lcm75u/my_crush_is_coming_over_i_need_a_movie_that_says/), 5,536 with 4,034 comments).

### Tip with one worked example

- Suits: advice subreddits (r/LifeProTips, r/personalfinance) and warnings in hobby subreddits.
- Shape: the title is the complete tip as an instruction, with the prefix the subreddit requires. The body runs 336 to 1,452 characters: the problem the tip solves, how the user learned it, one concrete example, then one line on why it works.
- Seen in: "LPT: Stop rewarding chronic lateness. Set a start time, then start without them." ([r/LifeProTips](https://www.reddit.com/r/LifeProTips/comments/1s2a5y4/lpt_stop_rewarding_chronic_lateness_set_a_start/), 15,314).
- Why it worked: the tip is usable from the title alone.
- Vary it: lead with a surprising fact and its figures, as in "$20k raise, but only $100 more per paycheck" ([r/personalfinance](https://www.reddit.com/r/personalfinance/comments/1n96stx/20k_raise_but_only_100_more_per_paycheck/), 7,587).

### Show your work

- Suits: craft and hobby subreddits (r/knitting, r/woodworking, r/Pottery).
- Shape: one photo or a gallery of 2 to 7 images. The first image is the finished object in plain daylight with no overlay text. The title says what it is, in 25 to 67 characters, in the maker's voice. The body runs 84 to 914 characters: what it is made from, how it was made, and what was hard. Where the subreddit asks, the first comment gives the pattern and materials.
- Seen in: "I carved this bowl from walnut" ([r/woodworking](https://www.reddit.com/r/woodworking/comments/1unl95u/i_carved_this_bowl_from_walnut/), 16,265).
- Why it worked: a plain photo and a plain title, then the making told honestly, including the tedious part.
- Vary it: put a joke or a personal stake in the title, as in "Made my boyfriend the halibut sweater, now I don't have a boyfriend" ([r/knitting](https://www.reddit.com/r/knitting/comments/1xu11fk/made_my_boyfriend_the_halibut_sweater_now_i_dont/), 18K upvotes).

### Owned-it report and update

- Suits: product durability and consumer subreddits (r/BuyItForLife). The update form suits any subreddit where an earlier post drew questions.
- Shape: one plain photo of the actual item. The title gives the brand, how long owned and what happened as a full statement, and it may be long. The body runs 366 to 684 characters: the exact model, what still works or what failed with dates, and one line of verdict.
- Seen in: "I bought a GPS with free lifetime map updates 15 years ago. Despite being made obsolete due to smartphones, Garmin continues to release regular map updates…" ([r/BuyItForLife](https://www.reddit.com/r/BuyItForLife/comments/1vhzuje/i_bought_a_gps_with_free_lifetime_map_updates_15/), 38,716).
- Why it worked: the title is the whole claim, about a company keeping a promise, which is what that subreddit cares about.
- Vary it: for an update, start the title "UPDATE:", link the original post in the first two sentences, recap it, then say what happened since ([r/BuyItForLife](https://www.reddit.com/r/BuyItForLife/comments/1yhy5iv/update_tempurpedic_is_now_warning_me_about_a/), 1,335 after one day).

## Limits of this evidence

- 16 of the 31 posts were read only through the Arctic Shift archive. Exact scores are archive snapshots taken days after posting and understate the live score. Scores given as "K" are Reddit's own figures.
- The rules for 11 of the 16 subreddits come from archive copies dated January and February 2025.
- The sample is the top of each subreddit. It says nothing about posts that failed, and nobody can tell from outside which stories are true or written with AI help.
