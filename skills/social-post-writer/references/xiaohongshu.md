# Xiaohongshu / 小红书 posts

Read this when the post is for Xiaohongshu (小红书, RedNote), whether it is one note, an adaptation from another platform, or a complete package. The limits were checked and the notes were read on 2026-12-12; the seventh template and the designed-cards variant come from notes read on 2026-12-16, outside the 26-note counts. Recheck a limit against its linked source when a note depends on it.

Xiaohongshu is a feed of covers. A feed card shows the cover, the title, the author's name and the like count, and none of the body. A note cannot be published without at least one image or a video. The first image is the cover, and it decides whether anyone opens the note. So plan the media first: choose the cover, then the other images or the video beats, and write the body last, to carry only what the media does not.

Find out what media the user has or can make: their own photos, screenshots, a video, or nothing. When the user has no image, the note still needs one. Use the editor's 文字配图 option, which turns typed text into an image, or make a text card with the claim in two or three large lines, or screenshot the user's own notes in a memo app.

Short paragraphs still have to connect. For a trip, meal, or day out, default to one continuous account rather than a section per place. Put practical advice where the story earns it: “买 medium” lands after the reader sees why. An invented example of the difference:

> **Notes:** 周六去看红叶，十点半到停车场满了，停镇口走二十分钟。路上吃了牛肉面，很好吃，汤很浓。到山脚一点多，人少了。推荐别赶早上。
>
> **Still notes:** 🍁 红叶很美，很推荐。🍜 路上的牛肉面也很好吃，汤很浓。🚗 停车场会满，建议错峰。
>
> **A post:** 十点半到的时候停车场已经满了，只能停在镇口，再走二十分钟进去。走到一半饿了，干脆先坐下来吃了碗牛肉面，汤很浓。就这么一耽搁，到山脚已经一点多，早上那批人反而散了。所以要是也没赶上早，不用急，先去吃面。

The last version adds no facts. It only puts them in order and lets one lead to the next.

## Format facts

"Publisher code" means checks read from the JavaScript of the official [web publisher](https://creator.xiaohongshu.com/publish/publish), without a login. The phone app may differ.

- Media: 1 to 18 images, or one video. Never both, and never text alone. Hard limit. The first image is the cover. [xhs.postNote](https://miniapp.xiaohongshu.com/doc/DC604617)
- Title: 20 characters. Hard limit. The web publisher counts an ASCII character as half and most emoji as 2, so 20 Chinese characters or 40 Latin letters fit (publisher code). The phone app's count is unconfirmed. Keep the title within 20 by the web rule, and check it with `scripts/check_post.py --platform xiaohongshu --title-file title.txt --max-title 20`.
- Body: 1,000 characters. Hard limit. Topics are stored inside the body, and whether they count toward the 1,000 is unconfirmed, so keep text plus topics under 1,000. A longer 长文 format exists for some accounts. Write for 1,000 unless the user confirms they have it.
- Counting the body: how the publisher counts toward 1,000 is unconfirmed. `scripts/check_post.py` counts the body's code points without whitespace, which may differ from the platform's counter. When a body is close to the limit, check the live editor.
- Topics: typed inside the body, with no separate field. The web publisher allows 10 per note (publisher code). Plan for 10 at most.
- Image shape: no ratio is enforced. The official [e-commerce course](https://school.xiaohongshu.com/lesson/normal/af0fe7e97bb0433fac9da5d1df52b07f) recommends a 3:4 cover and one ratio for every image in the note. Default to 3:4 throughout, and keep the cover's text and subject away from the top and bottom edges.
- Declarations: the publisher offers the labels 「笔记含AI合成内容」 and 「内容包含营销广告」 (publisher code). Tell the user to apply each one that is true. Undeclared AI content gets limited distribution, according to a [press report](https://www.thepaper.cn/newsDetail_forward_32599956) of the platform's announcement.
- Contact details: phone numbers, WeChat IDs, links, QR codes and watermarks count as 导流 (steering users off the platform), and the penalties include 笔记限流. Hard rule. Keep them out of the text and the images. [社区规范](https://www.xiaohongshu.com/protocols/community-rule)

## How strong notes read

The counts come from 26 notes read on the public web feed, each with at least 1,500 likes: 20 image notes and 6 videos. "Of 19" refers to the notes whose body has at least one sentence. The other 7 carry topics only.

Wording:

- Opinion and daily-life titles are something the author would say aloud. 14 of 26 are a first-person statement or reaction, such as 「今年冬天吃了很多三文鱼饭」.
- Pick the title's register by what the reader gets, not by the topic. A plan the author is excited about is a daily-life note even when it holds a full itinerary, and its title is the feeling: 「我将要一个人去冰岛了啊哈哈哈哈哈哈」 drew 11.6K likes and 1,016 comments on a trip that had not happened yet. Use a search title only when the note is reference someone will use.
- How-to and list titles are built for search: a keyword, 「｜」 and a promise. Numbers belong here: 6 of the 7 titles with a number are how-to or list notes.
- The title names its subject. 11 of 26 contain a proper noun people search for, and only 2 give no searchable subject.
- Bodies start on content. 0 of 26 open with a greeting, and 0 ask for a like or a follow.
- Two registers are both normal, and a note stays in one. The chat register uses short lines with no punctuation at the end, spaces in place of commas, and spoken forms such as 「为啥」. The written register uses full sentences and no emoji. Write in the one the user already uses.
- Emoji are optional. 9 of the 19 written bodies have none, and the two most-liked opinion notes use none.

Structure:

- Body length follows where the content lives. 11 of 26 have under 40 characters before the topics, 9 have 600 to 950, and none falls between 250 and 590. Opinion and story notes are long, and guides whose content is on the images are short.
- The body is plain text with no headings or bold. Structure comes from numbering, 「：」 labels and line breaks.
- Notes end when they are done: on the last item, a feeling or a joke. Only 1 of 19 asks readers a question, and it drew the fewest comments of the long notes.
- Every note has topics, and 25 of 26 put them all after the text. The median is 7. They are the subject as plain keywords, then names (the show, the cast, the place), then a seasonal topic.

Media:

- Cover text follows the kind of note: 0 of 6 daily-life covers carry large text, against 8 of 9 how-to and list covers.
- A cover headline is usually 2 to 4 lines, large, white or yellow with a dark outline. It adds what the title leaves out, or repeats the title's key phrase.
- Photos look like phone photos: natural light, ordinary rooms, a hand holding the object.
- Videos: 5 of 6 are vertical 9:16, they run 110 to 393 seconds, and 5 of 6 have no sentence in the body. The title, the cover text and the topics do the written work.

Common advice that the strong notes do not follow: keeping text off the cover, holding every body to 100 to 400 characters, ending with a question to get comments, and breaking up text with emoji.

## Templates

Each template is a move that worked in the posts cited under it. Never reuse an example's wording or subject. Lengths are what the source posts used.

First decide where the content lives. When the words are the content, look at the first, second, fourth and seventh templates. When the pictures are, look at the third and fifth. The sixth is for video.

### 亲历故事带立场 (a first-person story that takes a side)

- Suits: something that happened to the user that bears on an argument people are having, or a family or work scene where readers will take sides.
- Shape: the cover is a text card with the claim in two or three large lines, or a plain photo of the writer. Other images are proof, such as screenshots with personal details blurred. The title, 15 to 18 characters, is one sentence about the writer with a concrete fact and a turn. The body, 700 to 950 characters with no emoji, gives the time and setting, what happened in order, the turn placed late, and where the writer stands. Topics: 4 to 6.
- Seen in: 「我也曾给Vogue主编刘冲发过私信」, which opens 「两年前，刚到米兰读书不久的我，独自来到巴黎旅行。」 ([Rui.](https://www.xiaohongshu.com/explore/6b13d9f6000000000d03b0b4), 41.3K likes).
- Why it worked: a personal story that is also a position on a current argument, with screenshots that prove it.
- Vary it: tell the scene in dialogue, one line per turn, as in 「40岁果然没人催婚了，却被惦记上家产了」 ([总有人破坏我的独居生活](https://www.xiaohongshu.com/explore/6af85bbc000000002a02595a), 8,569 likes, 4,228 comments).

### 单一角度的观后感 (one angle on a show, film or book)

- Suits: commentary on something the reader may also have watched or read, or a disagreement with a common view.
- Shape: one image can be enough: a text card with the work's name and the claim in one sentence, or the official poster. The title, 11 to 16 characters, gives the angle or the reaction. The body is about 150 characters of reaction, or 600 to 900 of argument: the claim at once, two to four points tied to a specific episode or scene, one reservation, then a joke or a wish. Topics: 6 to 10, covering the work, cast names and genre words.
- Seen in: 「美食综被我看成职场综了」, with the cover card 「中餐厅10 / 新一期感觉他们现金流快拉爆了」 ([想取一个有趣的id](https://www.xiaohongshu.com/explore/6a6316a7000000001302e80a), 5,828 likes).
- Why it worked: one specific angle on a show everyone is watching, backed with real arithmetic, and cast names in the topics catch searches.
- Vary it: write a short essay with a contrarian sentence as the title, one quiet photo and one topic, as in 「我不想赋予solo trip太多意义。」 ([栗子茶](https://www.xiaohongshu.com/explore/69d70de300000000220249c1), 4,023 likes).

### 一图一句日常 (a daily moment or a find, led by photos)

- Suits: a meal, a purchase, a room, a small habit. Also a verdict on a product from an ordinary buyer.
- Shape: the cover is the user's own phone photo of the thing, 3:4, with no text and no face. The other images, 2 to 6 in total, show the same subject from other angles. The title, 7 to 15 characters, is a diary sentence or a reaction. The body, 0 to 250 characters in short lines, holds a reaction, one to three facts people will ask about, and perhaps an honest limit. Topics: 3 to 9.
- Seen in: 「今年冬天吃了很多三文鱼饭」, whose body opens 「最好吃的还是最简单的[皱眉R]」 and then lists the ingredients in two lines ([橄榄维亚](https://www.xiaohongshu.com/explore/69515515000000002103005b), 4,536 likes).
- Why it worked: the title is a plain diary sentence, the photos carry the appeal, and the body gives just enough to copy the dish.
- Vary it: leave the body empty, as 「每年圣诞季都要在muji消费下」 does with four photos and three topics ([鱼籽鱼籽](https://www.xiaohongshu.com/explore/6b03d7a80000000018028561), 2,422 likes).

### 同构编号清单 (a numbered list where every item has the same slots)

- Suits: lessons, fixes, skills, or people and things the user can compare on the same two or three questions.
- Shape: a single image is enough, and it can be a mood photo with no text. The title, 10 to 19 characters, is a save cue or a reframing idea plus what the list is. The body, 700 to 950 characters, gives four to eight items. Each item is a label line followed by the same two or three slots under the same labels, and it ends in something to do. Topics: 8 to 10.
- Seen in: 「存一些说不清楚的down情绪对应的解法(1)」, whose first item is 「1. 空虚感：什么都没发生，但就是提不起劲」 followed by a 「原因：」 line and a 「解法：」 line ([幸福小lian](https://www.xiaohongshu.com/explore/6afd7a94000000002a010a93), 5,320 likes, 4,047 收藏).
- Why it worked: the title says 「存」, the item names match how people describe the feelings, and every item ends in an action.
- Vary it: reframe a set of people as teachers, each with a nickname, as in 「惊觉遇到的每个男人都是命运的安排」 ([奥尔良鸡腿](https://www.xiaohongshu.com/explore/6b06d07e000000002a02f76d), 6,274 likes).

### 备忘录截图攻略 (a guide carried by memo screenshots and maps)

- Suits: a trip, a route, or any plan with days, places, times and prices. Also a cheat sheet or a reference list.
- Shape: the cover is the first memo page, or a text card that tells the small story of the plan. The other images, 9 to 18 in total, are memo-app screenshots laid out by day: a day heading, the place with its price in brackets, a line or two of advice. The title, 17 to 22 characters, is the place, 攻略 or 怎么玩, 「｜」, the duration and a qualifier. The body is nothing, or a short skeleton with the stops joined by ➡️. Topics: 7 to 10, as place-plus-activity search phrases.
- Seen in: 「厦门旅游攻略｜三天两夜不绕路版🔥」, eleven memo screenshots and no sentence in the body ([布依孜则](https://www.xiaohongshu.com/explore/6a6a07a6000000000101f8ea), 1,804 likes, 1,633 收藏).
- Why it worked: the title is the search query plus a promise, and the detail sits on images that look personal and are easy to save.
- Vary it: put a cheat sheet on one to five cards and keep the body to one line, as a single-topic content account did with 「这么多Excel快捷键，建议收藏」 ([Excel随手记](https://www.xiaohongshu.com/explore/6b0aa394000000002a0278e9), 8,182 likes, 10.1K 收藏).
- Vary it: for a how-to, design the cards instead of screenshotting a memo. Six cards in one template, each holding two numbered sections with a heading, a payoff in brackets, numbered fragments and one picture, plus a cover with the difficulty and the key needs. The caption carries the why, the variety picks and a calendar by region, none of which repeats a card. Seen in 「家庭种植小番茄｜新手攻略｜阳台种植」 ([园艺学长](https://www.xiaohongshu.com/explore/69a8725f000000001d011ba4), 1,176 likes, 1,549 收藏). Layout rules are in [image-packages.md](image-packages.md).

### 视频笔记：标题与封面分工 (a video note where title and cover share the writing)

- Suits: a vlog, a talk to camera about an experience, a recipe, a tutorial, a tasting or review.
- Shape: the cover is a frame with one or two lines of large text saying who and what. The video is vertical 9:16 and runs from just under 2 minutes to 6.5 minutes. The source videos were not watched, so plan the beats with the user from what they filmed. The title, 17 to 20 characters, is a line of feeling with the facts left to the cover. The body is topics only, or one diary sentence. Topics: 2 for a personal story, 5 to 10 for a review or tutorial.
- Seen in: 「如果不提她 好像没有办法讲述我的青春...」, with the cover text 「30岁未婚独立女」 and 「真实记录见绝交十年的闺蜜」 ([飙马野人](https://www.xiaohongshu.com/explore/6affd523000000002301147e), 19.9K likes).
- Why it worked: the title is a feeling with no keywords, and the cover supplies the facts.
- Vary it: ask a question that promises a first-hand account, as in 「在程序员最吃香的那几年工作 是什么体验」 ([陈同学在上海](https://www.xiaohongshu.com/explore/6b0bf4e7000000001603c12b), 5,217 likes, 1,187 comments).

### 说出口的计划 (a plan told as a feeling)

- Suits: a trip, a move or a challenge that has not happened yet, which the author is excited or nervous about.
- Shape: the cover is a text card repeating the title in three large lines, with one word marked. The title is the feeling said aloud. The body, 200 to 300 characters in the chat register, puts the two numbers that make it bold up front, such as the budget and a risky detail, then the plan as a day list, and closes by repeating one number. A refrain across the list carries the voice. Topics: up to 10, with mood words alongside the places.
- Seen in: 「我将要一个人去冰岛了啊哈哈哈哈哈哈」, where every day of the list ends 「睡觉。」 until 「第六天：反正也要睡觉。」 ([大啾啾四处飞](https://www.xiaohongshu.com/explore/69116ba50000000007008b6c), 11.6K likes, 5,142 收藏, 1,016 comments).
- Why it worked: the reader gets the author's nerve before the itinerary, and the refrain makes a plain list funny.

## Before publishing

Check these once, before opening the editor:

- Which browser you can control holds the author's sign-in, and which creator site they use: creator.xiaohongshu.com and creator.rednote.com sign in separately.
- The upload files exist in a format and size the editor takes. Export them with the render, for example as JPGs under 10 MB, not at publish time.
- The body plus topics leaves room under 1,000. One post counted 768 with `scripts/check_post.py` and 904 in the editor, topics included.

## Limits of this evidence

- The 26 notes were picked on one day from the public web feed. All had already done well, so the counts describe these notes and do not show which trait causes engagement.
- Everything was read on the web without a login. Title counting, the topic cap and the feed crop were not checked in the phone app.
- The videos were not watched. Nothing here describes a spoken script, subtitles or editing.
