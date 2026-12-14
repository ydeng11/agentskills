# Xiaohongshu (小红书 / RedNote): evidence for the social-post-writer reference

Research notes, gathered 2026-12-12. This file is evidence, not the reference itself.

## How this was gathered, and how to read the labels

- **Read directly on the platform**: 33 notes. I opened each public note page anonymously (no login, no account, no captcha) and read the title, the full body, the linked topics, the post date, the images, and the like / 收藏 / comment counts the page shows. 31 were read in a browser from the page's own data, 1 through a page reader (N33), and 1 in a browser whose saved data was later lost, so it is recorded from my session log (N24).
- **Quoted by a secondary source**: none of the 33 notes. Secondary write-ups are used only for format facts and are named with their URL.
- **General creator advice**: marked as such wherever it appears. It is kept apart from observations.
- URLs are given as `https://www.xiaohongshu.com/explore/<id>`. From this machine they redirect to `https://www.rednote.com/discovery/item/<id>`, the same note on the international domain.
- Metrics are copied as the web page showed them on 2026-12-12 (the international web UI writes `41.3K`; the app in China would write `4.1万`). Order is always likes / 收藏 / comments. The web page does not show a share count in its UI; where I give one it comes from the page data and is labelled.
- Post dates are Beijing time, from the page data.
- "Core set" below means the 26 directly-read notes with at least 1,500 likes (20 图文, 6 视频). All counts in section 3 use the core set unless stated. The other 7 notes are kept as supplementary examples and are marked "below core threshold".
- How notes were chosen: I sampled the anonymous web feed's category tabs (影视, 情感, 美食, 旅行, 职场, 家居, 健身, 推荐), sorted the cards by likes, dropped brands, official media, celebrities, fan edits and shop notes, and opened high-like notes of each requested kind. Four 观后感 notes came from a web search for note URLs instead. This is a convenience sample of the public web feed in December 2026. It does not prove what the platform as a whole looks like, and the feed shows only notes that already did well.
- Account type is a judgment from the note and nickname. Five accounts read like single-topic content accounts rather than private individuals and are flagged in their entries (N19, N27, N28, N29, N32). None is a brand or a shop.

## 1. Format facts

Source labels used in this section:

- **Official doc**: a page published by Xiaohongshu (developer docs, rules, courses, help centre).
- **Official code**: text strings and validation logic in the JavaScript that Xiaohongshu's own web publisher loads at https://creator.xiaohongshu.com/publish/publish. I fetched the bundle `https://fe-static.xhscdn.com/formula-static/ugc/public/resource/js/project-publish-vue.7179e3b6.js` on 2026-12-12 without logging in. These are the messages the publisher shows a creator. I did not see them rendered, because the publisher itself needs a login. The bundle file name changes with each release.
- **Press**: news coverage of a platform announcement.
- **Third party**: tool vendors and blogs. Not confirmed by an official source unless stated.
- **Observed**: what the 33 notes in section 2 show.

### 1.1 Title, body, topics

| Fact | Value | Hard limit or recommendation | Source | Official? |
|---|---|---|---|---|
| Title length | 20 characters maximum | Hard. The API returns an error above it, and the publisher shows 「标题最多输入20字哦~」 | https://miniapp.xiaohongshu.com/doc/DC604617 (xhs.postNote, updated 2025-09-01); https://miniapp-sandbox.xiaohongshu.com/minitool/doc §3.3 (updated 2026-12-04); publisher bundle | Official doc and official code |
| How the title is counted | In the web publisher, an ASCII character counts as half and any other UTF-16 code unit counts as one, rounded up. So 20 Chinese characters or 40 Latin letters fit. Most emoji cost 2, a flag emoji costs 4 | Hard, on the web publisher | Publisher bundle (the counting function used by the 20-character check) | Official code |
| Title counting in the phone app | Not confirmed. N23's title counts 22 by the web rule (its 🇫🇷 costs 4) and was published, so the app seems to count emoji more cheaply. N21's title is 29 code points but exactly 20 by the web rule | Unknown | Observed | No |
| Body length | 1,000 characters maximum | Hard. The publisher shows 「正文最多支持1000字」, and the server has an error code named 「正文长度限制」 | Same three sources as title length | Official doc and official code |
| How the body is counted | Not confirmed. Topics and @ mentions are stored inside the body text (a topic is serialised as `#名称[话题]#`), and two tool vendors say they count toward the 1,000. Observed: N5's displayed body is exactly 1,000 code points with topics, N29's is 1,021, so the counter is not a plain character count of what is displayed | Unknown | https://hubstudio.ai/zh/help/social/xiaohongshu and publishport (third party); observed | No |
| Body may be empty | 7 of the 26 core notes have no sentence in the body, only topics (N13, N18, N22, N26, N30, N31, N32) | Allowed in practice | Observed | No |
| Number of topics | 10 maximum per note in the web publisher: 「最多支持添加10个话题」, 「正文最多添加10个话题，请删除部分话题后重试」. Server error code 「话题数量限制」 | Hard on the web publisher | Publisher bundle | Official code |
| Topic cap of 3 | The same check has a second branch that limits a note to 3 topics, with the message 「正文最多添加3个话题，以保障笔记更精准得推荐」, when a flag called `isTopicLimit` is set for the user. I could not find out which accounts get this flag | Hard for whoever is flagged | Publisher bundle | Official code |
| More than 10 topics in the wild | N21 (posted 2026-04-18) shows 18 linked topics. Either the app allowed more at that time or the cap changed. Not reconciled | Unknown | Observed | No |
| Where topics go | Inside the body, anywhere. There is no separate tag field. 25 of 26 core notes put them at the very end | Convention | Publisher bundle (serialisation); observed | Official code plus observed |
| Recommended body length | 100 to 400 characters for 图文, at most 200 for video | Recommendation, written for merchants | https://school.xiaohongshu.com/lesson/normal/af0fe7e97bb0433fac9da5d1df52b07f (e-commerce course, dated 2026-02-11) | Official doc |
| Recommended topic count | The same course says 4 to 8 in one place and 5 to 20 in another. It contradicts itself, and the 20 contradicts the publisher's cap of 10 | Recommendation | Same course | Official doc |

### 1.2 Images and covers

| Fact | Value | Hard limit or recommendation | Source | Official? |
|---|---|---|---|---|
| A note needs media | 1 to 18 images, or one video. Text alone cannot be posted through the API. In the app, text can be turned into an image (see 1.4) | Hard | https://miniapp.xiaohongshu.com/doc/DC604617; minitool doc; https://agora.xiaohongshu.com/doc/android (2023-10-11); publisher bundle 「请选择 1 至 18 张已上传的普通图片」 | Official doc and official code |
| Images and video together | Not allowed: 「不支持同时上传图片和视频文件」 | Hard | Publisher bundle | Official code |
| Live Photo notes | 1 to 18 Live Photo groups | Hard | Minitool doc | Official doc |
| Image ratio | No ratio is enforced: 「不限制宽高比例，推荐上传3:4至2:1之间、分辨率不低于720*960的照片」 | Recommendation | Publisher bundle | Official code |
| Image file | At most 32 MB each. The web publisher takes png, jpg and jpeg and rejects webp, gif and Live Photo files | Hard on the web | Publisher bundle | Official code |
| Cover | The first image is the cover of a 图文 note | Hard | https://miniapp.xiaohongshu.com/doc/DC604617 | Official doc |
| Cover ratio | 3:4 is recommended, with every image in the note at the same ratio. The publisher describes a good cover as 「画质清晰，比例在3:4至4:3之间」 | Recommendation | E-commerce course (URL above); publisher bundle | Official doc and official code |
| Cover ratio in practice | 19 of 26 core covers are 3:4. The others: 4:3 landscape (N3, N20), 9:16 (video covers N31, N32), 2:3 (N19), 5:6 (N16), about 3:5 (N28) | Observation | Observed | No |
| Cover A/B test | A feature called 「PK封面」 lets a creator upload up to 3 candidate covers, tested for 72 hours | Optional feature | Publisher bundle | Official code |
| Text on covers | The e-commerce course advises against putting text on product covers. Personal notes do not follow this: 13 of 26 core covers carry large text | Recommendation, for product notes only | E-commerce course; observed | Official doc versus observed |
| Recommended image count | The course says 4 to 6 in one passage and 6 to 10 in another. Observed median for 图文 is 5, range 1 to 18, and 5 of 20 use a single image | Recommendation | E-commerce course; observed | Official doc versus observed |

### 1.3 Feed display

| Fact | Value | Hard limit or recommendation | Source | Official? |
|---|---|---|---|---|
| Card content | A feed card shows the cover, the title (wrapping to about two lines), the author's name and avatar, and the like count. The body is not shown | Behaviour | Read directly on the web feed, 2026-12-12 | Observed on the platform |
| Cover crop on the web feed | Cards have a fixed width. Covers measured 227×303 px (3:4) for portrait and 227×170 px (4:3) for landscape. A 9:16 cover was cropped to 3:4, so the top and bottom of a 9:16 cover are cut | Behaviour | Read directly on the web feed | Observed on the platform |
| Columns | The web feed showed 4 columns at my window size. The phone app's feed is two columns. I did not open the app, so the two-column layout and its crop are general knowledge here, not something I measured | Behaviour | General knowledge | Not verified |
| Consequence | A landscape cover takes about 56% of the height of a 3:4 cover in the same column | Arithmetic from the measurements above | | |

### 1.4 Video notes, text-to-image notes, long-form notes

| Fact | Value | Hard limit or recommendation | Source | Official? |
|---|---|---|---|---|
| Video per note | One video, with one optional cover image | Hard | https://miniapp.xiaohongshu.com/doc/DC604617; minitool doc | Official doc |
| Video length limit | Up to 4 hours on the web publisher: 「请选择时长在4小时以内的视频」. An older string in the same bundle announces 60 minutes. Third-party pages still say 5 or 15 minutes, which is out of date | Hard | Publisher bundle | Official code |
| Video file size | A maximum in GB is built into the message at run time. I could not read the number from the code. tovaki.com reports 20 GB | Hard | Publisher bundle; tovaki.com (third party) | Number not confirmed |
| Recommended video length | At least 1 minute | Recommendation, for merchants | E-commerce course | Official doc |
| Observed video length | 110 s to 393 s across the 6 core videos (median 164 s, about 2 min 44 s). One 5-second video outside the core set has 24.2K likes (N33) | Observation | Observed | No |
| Video ratio | The course says to make the video cover separately at 16:9 or 9:16. Observed: 5 of 6 core videos are vertical 9:16 and 1 is horizontal 16:9 (a software tutorial, N26). 4 of 6 have a 3:4 cover and 2 have a 9:16 cover | Recommendation versus observation | E-commerce course; observed | Official doc versus observed |
| 文字配图 (text to image) | The 图文 upload area of the web publisher has an option labelled 「文字配图」 and the prompt 「上传图片，或写文字生成图片」. So a creator can type text and have the platform make the image. The in-app version was reported in 2023 under the feature name 「此刻」 | Feature exists | Publisher bundle; https://m.jiemian.com/article/9805606.html (界面, 2023) | Official code and press |
| 文字配图 limits | A limit of 140 characters per card is claimed only by https://hubstudio.ai/zh/help/social/xiaohongshu. Not confirmed | Unknown | Third party | No |
| 文字配图 in practice | The covers of N1, N4, N21 (and N6 outside the core set) are plain coloured cards with a few lines of large text, some with quote marks. They look like this feature or a similar in-app template. That is my inference from the images | Observation | Observed | No |
| 长文 (long-form note) | Launched as an invite-only test in July 2025: title 20 characters, body far above 1,000, automatically laid out into image pages with templates, phone app only at first. 爱范儿 gives 6,000 characters | Feature, access limited at launch | https://www.cls.cn/detail/2076580 (财联社, 2025-07-04); https://tech.ifeng.com/c/8ksCdosUMgc (爱范儿, 2025-07-10) | Press |
| 长文 today | The web publisher has a 「写长文笔记」 entry with an image reading 「支持千字长文」. Its code rejects a draft above 10,000 characters in one check (20,000 in another) and stops at 48 generated pages (「已到达页数上限」). These numbers come from code defaults and may be overridden by the server | Hard limits in code, values not confirmed in the UI | Publisher bundle | Official code |
| 长文 availability | Whether every account now has it is not confirmed. None of the 33 notes is visibly a 长文 note | Unknown | | No |

### 1.5 Declarations a creator can attach

The web publisher offers these labels on a note (official code): 「笔记含AI合成内容」, 「虚构演绎，仅供娱乐」, 「内容包含营销广告」, a source declaration (「自主拍摄」 or 「来源转载」), and an 原创声明 (not available for a video under 10 seconds). It also has scheduled publishing, visibility settings and up to 100 drafts.

### 1.6 Content that gets a note suppressed

| Topic | What the rule says | Hard rule or advice | Source | Official? |
|---|---|---|---|---|
| Off-platform contact details | The community rules list 手机号、微信号、邮箱、地址、网址链接、二维码、水印 as 导流 (steering users off the platform). Penalties include 限制展示范围 | Rule. Penalty is at the platform's discretion | https://www.xiaohongshu.com/protocols/community-rule §3.2 (2021) | Official doc |
| Same, newer rule | 《交易导流违规管理细则》 applies to all users, and its penalties include 笔记限流 | Rule | https://school.xiaohongshu.com/rule/detail/119931 (effective 2026-09-18) | Official doc |
| Undeclared AI content | The platform's governance account 薯管家 announced on 2026-02-12 that AI content without a declaration gets a platform label and 「平台将限制分发」 | Rule | Reported at https://www.thepaper.cn/newsDetail_forward_32599956 | Press report of an official announcement |
| Declared AI content | An April 2026 statement says the AI label does not reduce traffic for content that breaks no rule. Read with the row above: declare it and distribution is not cut for that reason, hide it and it may be | Rule | https://www.stdaily.com/web/gdxw/2026-04/27/content_508976.html; 社区公约2.0 (2026-01-19) at https://pgy.xiaohongshu.com/help/detail?id=1eda0a065dd894063c2e029a49e8f6a1&userType=4 | Press and official doc |
| Undeclared advertising | Paid promotion that is not registered (未报备) has its exposure limited, and the brand is scored for it. The publisher has a self-declaration label 「内容包含营销广告」 | Rule | https://pgy.xiaohongshu.com/help/list?id=308&userType=1 (品牌违规营销分) | Official doc |
| 极限词 (absolute claims such as 最、第一、顶级) | The official rules cover commercial promotion: merchants, 买手 and other users promoting goods. Penalties include 减少曝光. The 蒲公英 review standard explicitly allows subjective use such as 「我最喜欢用这个」 | Rule, for commercial content | https://school.xiaohongshu.com/rule/detail/119725 (effective 2026-03-20); https://pgy.xiaohongshu.com/help/detail?id=8831673b1022806d31fd48440f223340&userType=601 | Official doc |
| 极限词 in ordinary personal notes | I found no official statement that a non-commercial note is throttled for using 最 or 第一. In the sample, 11 of 26 core bodies contain 「最」 (for example N10 「最好吃的还是最简单的」). The common claim that such words get any note throttled is general creator advice | Not confirmed | Observed | No |
| Clickbait | The 社区公约 asks creators to avoid 夸张、猎奇 titles and covers. A notice of October 2025 on 低差营销 names 标题党 | Rule, loosely worded | 社区公约2.0 (URL above) | Official doc |

What I could not confirm about suppression: how much any of these reduce reach in practice, and whether detection is automatic. The rules state penalties. They do not publish thresholds.

## 2. Real notes

All 33 are **read directly on the platform**, observed 2026-12-12.

### 2.1 Personal reflection, opinion, 观后感

**N1. 我也曾给Vogue主编刘冲发过私信**
- URL: https://www.xiaohongshu.com/explore/6b13d9f6000000000d03b0b4 (posted 2026-12-05, author Rui.)
- Format: 图文, 3 images (3:4).
- Metrics: 41.3K / 3,031 / 1,107 (shares in page data: 4,276).
- Body opens: 「两年前，刚到米兰读书不久的我，独自来到巴黎旅行。刷小红书时，看到当时刚刚调任 Vogue 主编的 Rocco 来巴黎时装周工作。」
- Rest of body: about 690 characters in 9 paragraphs, with blank lines between them. No emoji. Order: what I did (sent a cold DM) → what happened (he replied in four hours and followed me) → what did not happen (we never worked together) → what it meant over two years → then it turns to a current controversy about a student who was mocked, and takes a side in plain words. Ends by addressing that student directly: 「勇敢追梦，不要气馁！」 plus one closing sentence. Six topics on the last line: #Vogue #时尚从业者 #Rocco #刘冲 #求职 #时尚行业打工.
- Images: cover is a pale pink text card with three lines of large type, 「2年前，我也曾经给刘冲发过求职私信。」 Images 2 and 3 are screenshots of the DM thread with personal details blurred.
- Why it works: a first-person story that is also a position on a trending argument, and the screenshots are the proof. The title is the whole hook and contains two searchable names.

**N2. 40岁果然没人催婚了，却被惦记上家产了**
- URL: https://www.xiaohongshu.com/explore/6af85bbc000000002a02595a (posted 2026-11-14, author 总有人破坏我的独居生活)
- Format: 图文, 13 images (cover 3:4, the rest 3:2 landscape and portrait).
- Metrics: 8,569 / 1,637 / 4,228 (shares in page data: 1,480). The comment count is half the like count, which is unusually high.
- Body opens: 「前些日子，我姑突然电话说在我家附近。」「她跟姑父趁秋天带小外孙来旅游。」「我爸妈都未必能说清楚我家具体地址，她咋知道？」
- Rest of body: about 950 characters, 38 short lines in 6 blocks separated by blank lines. No emoji. A chronological scene told mostly in reported dialogue (「我说：3800，我姑说：这么贵呢？」), one line per turn. The reveal comes late (the aunt was sizing up his property), then a short loop back to the opening question, and it ends on a rhetorical line: 「但我姑颇费周折的心机又何尝不让人无奈呢？」 Four topics on the last line, all identity or series topics: #一个80后独居大叔的日常 #不婚不育有罪吗 #人到中年的鸡零狗碎 #吃独户.
- Images: cover is a plain portrait photo of the author in a water town, no text. The other 12 are scenery photos from the same trip and have nothing to do with the story.
- Why it works: the title states an age, a turn (「却」) and a stake. The body is a family argument readers can take sides on, which shows in the comment count. The photos only supply a face and a mood.

**N3. 我不想赋予solo trip太多意义。**
- URL: https://www.xiaohongshu.com/explore/69d70de300000000220249c1 (posted 2026-04-09, author 栗子茶)
- Format: 图文, 1 image (4:3 landscape).
- Metrics: 4,023 / 856 / 139 (shares in page data: 108).
- Body opens: 「一个四五天的异国之旅不能拯救你于现实生活中的泥潭。它顶多是解救你于苦闷生活中的小小绿洲，一种让你于忙碌中得到喘息的机会，一种支持你明天上班的期盼。」
- Rest of body: about 600 characters in 6 paragraphs of roughly 100 characters each, blank line between them, full written punctuation, no emoji, no list. Thesis first, a counter-question, an analogy (travelling alone is like life), a list of sensations in one sentence, advice in the second person, and a final aphorism: 「没有找到的话，那不叫不幸，那不过是常态罢了。」 One topic: #独自旅行.
- Images: one unedited photo of an empty beach and sea, no text.
- Why it works: the title is a contrarian sentence with a full stop, in a category full of itineraries. The essay is written in a literary register and trusts the reader to read it.

**N4. 美食综被我看成职场综了** (commentary on the TV show 中餐厅 season 10)
- URL: https://www.xiaohongshu.com/explore/6a6316a7000000001302e80a (posted 2026-07-24, author 想取一个有趣的id)
- Format: 图文, 1 image (3:4).
- Metrics: 5,828 / 492 / 637 (shares in page data: 190).
- Body opens: 「第五期截至518，摆摊一天+营业三天，毛算一下：」「营业额7w，启动资金4w，结余6.4w（倒推成本4.6w）」
- Rest of body: about 885 characters, 22 lines, most separated by blank lines. It runs the restaurant's numbers episode by episode, gives opinions on why the business plan fails (menu choice, setting, what local diners understand), with an analogy (开水白菜 in a street stall). Tone markers are the platform's own stickers, 11 of them, often tripled (`[笑哭R][笑哭R][笑哭R]`, `[捂脸R]`). The last block switches to fan chatter about dishes and cast members, ending 「还有晓明哥，你也“锈”色可餐，哈哈哈哈」. Eight topics on the last line: the show, the season, four cast names, #下饭综艺 #综艺.
- Images: one cream text card with red quote marks: 「中餐厅10 / 新一期感觉他们现金流快拉爆了」, one phrase highlighted. It looks like an in-app generated text card.
- Why it works: one specific angle on a show everyone is watching (treat it as a business case), real arithmetic, and the cast names in the topics catch search traffic.

**N5. 惊觉遇到的每个男人都是命运的安排**
- URL: https://www.xiaohongshu.com/explore/6b06d07e000000002a02f76d (posted 2026-11-25, edited 2026-11-29, author 奥尔良鸡腿)
- Format: 图文, 9 images (3:4).
- Metrics: 6,274 / 1,385 / 583 (shares in page data: 718).
- Body opens: 「记录一下走进过我生活的几位老师和我学到的东西#总有些惊奇的际遇」「1️⃣初恋哥」「高中同学，恋爱3年。」
- Rest of body: about 940 characters, at the 1,000 limit. Five numbered sections, each headed with a keycap emoji and a nickname for the person (「2️⃣五道口在读硕士养鱼哥」), each with the same three beats: who he was, what happened, what I learned. A few emoji replace words (💌, 💤, 🏥). One closing line: 「期待命运安排的下一个课题」. Nine topics, and this is the only core note that puts topics inline, one at the end of each section (#初恋, #筛选, #情绪价值, #过情关) plus three at the end.
- Images: nine casual phone photos (food, bars, a street, a park), no text, no faces. They do not illustrate the sections.
- Why it works: a list with a reframing idea (each ex as a teacher), nicknames that are funny on their own, and a repeatable structure readers copy in the comments.

**N6. 关于电影《七天》我以为会好评如潮…** (below core threshold)
- URL: https://www.xiaohongshu.com/explore/68b2456a000000001c0048c8 (posted 2025-08-30, author 山令)
- Format: 图文, 1 image (3:4).
- Metrics: 729 / 134 / 184 (shares in page data: 124).
- Body opens: 「首先我觉得电影里那个儿童剧《 骄傲的顺时针 》特别好的解读了这个电影。」
- Rest of body: about 730 characters in 3 blocks, long run-on paragraphs joined with 然后, 后来, 当然. It defends the ending against other viewers, explains the two leads' choices, praises one craft detail (wind in every shot), and ends with a personal promise to rewatch every autumn. No emoji. Ten topics on the last line: generic film topics, the film title, both lead actors.
- Images: one yellow text card, 「关于电影《七天》我以为会好评如潮，没想到都是差评」 with a crying sticker. The cover finishes the sentence the title leaves open.
- Why it works: it takes the minority side of an argument, and 184 comments on 729 likes shows the argument happened.

**N7. 《去有风的地方》：我在低谷过后，刚好遇见** (below core threshold)
- URL: https://www.xiaohongshu.com/explore/69452f7e000000001e004c78 (posted 2025-12-19, author 爱你的包菜)
- Format: 图文, 4 images (2:3 and 3:4).
- Metrics: 397 / 68 / 25 (shares in page data: 31).
- Body opens: 「我很少追剧。」「也不是不看，只是一直觉得」「真正能走进心里的作品，其实是可遇不可求的。」
- Rest of body: about 930 characters broken into 65 very short lines (average 13 characters), like free verse, in 6 blocks. How I found the show → where I was in life → what the show said to me → the love story and what it changed in my view → a recommendation addressed to 「你」. Ends 「有些相遇，从来不嫌晚。」 No emoji. Seven topics: the show plus mood words (#治愈 #活在当下).
- Images: an official still of the two leads as cover, a second still, then two of the author's own landscape photos. No text on any.
- Why it works (modestly): it is about the writer's own turning point more than the plot. Engagement is low, so treat it as an example of the genre, not of success.

**N8. 看完国色芳华的我好像走不出来了.....** (below core threshold)
- URL: https://www.xiaohongshu.com/explore/68dd20eb0000000005003cb2 (posted 2025-10-01, author 爱吃贝多芬)
- Format: 图文, 1 image. Metrics: 245 / 4 / 32.
- Body opens: 「国色芳华已经播出好久了，最近才刷到，并且把两部完完整整地看了一遍」. Then two numbered reasons (「1.题材好」「2.氛围好」) as dense paragraphs, one favourite scene, and a wish for the leads to work together again with three `[蹲后续H]` stickers. Seven topics. Cover is the official poster.
- Low engagement. Useful only as a plain example of the "two numbered reasons" 观后感 shape.

**N9. 终于看完了all her fault** (below core threshold)
- URL: https://www.xiaohongshu.com/explore/69500b95000000001f00f899 (posted 2025-12-28, author 牙牙是门牙)
- Format: 图文, 1 image. Metrics: 52 / 5 / 21.
- Body opens: 「有剧透！」「耗时一个月终于看完了」. About 470 characters, a spoiler warning first, favourite line, a comparison to another show, then a jump to a pop album the show reminded her of. Six topics, several of them mood topics (#都给我去看 #根本不够看).
- Very low engagement. Kept only because the spoiler-warning first line is a real convention.

### 2.2 Daily-life moment

**N10. 今年冬天吃了很多三文鱼饭**
- URL: https://www.xiaohongshu.com/explore/69515515000000002103005b (posted 2025-12-29, author 橄榄维亚)
- Format: 图文, 5 images (3:4).
- Metrics: 4,536 / 941 / 186 (shares in page data: 1,445).
- Whole body (39 characters before topics): 「最好吃的还是最简单的[皱眉R]」「三文鱼+甜虾+蛋黄」「米饭+寿司醋+拌饭海苔拌匀」
- Topics on their own line after a blank line, five: three plain keywords (#三文鱼 #三文鱼刺身 #三文鱼饭) and two that are really a joke split across topics: #我大言不惭地讲 #日料店未必有我做的好吃.
- Images: five overhead photos of home-made salmon rice bowls on the same counter, natural light, no text, no filter look.
- Why it works: the title is a plain diary sentence, the photos carry all the appeal, and the three-line body gives just enough to copy the dish.

**N11. 这个苹果杯也太圣诞了！**
- URL: https://www.xiaohongshu.com/explore/6af72304000000002a0290c4 (posted 2026-11-13, author Cecilia)
- Format: 图文, 2 images (3:4).
- Metrics: 11K / 2,961 / 158 (shares in page data: 871).
- Body opens: 「今日份拆快递的快乐」「虽然不是为了圣诞节才买它的」「但拆完看到它的第一眼就觉得很圣诞！」
- Rest of body: about 245 characters, 8 lines in 3 blocks. Short lines without end punctuation, then two longer chatty sentences with asides in brackets (「虽然独居人士八百年也迎不来一位客人[笑哭R]」), a private theory about milk tasting better in a straight glass, and a last line that closes the scene: 「好了，明天开始这就是我的牛奶杯了[派对R]」. Four platform stickers, no Unicode emoji. Five topics attached straight after the last sentence, mixing keywords (#玻璃杯 #高颜值餐具) with seasonal campaign topics (#圣诞礼物指南 #圣诞氛围组已就位).
- Images: a hand holding the glass against a dark background, then the pair of glasses on a table. No text. The shop and brand are never named.
- Why it works: one object, one strong photo, and a voice that sounds like a message to a friend. It never sells.

**N12. 跟你们没买这个杯子的人说不清楚** (also a product verdict)
- URL: https://www.xiaohongshu.com/explore/6b0982c8000000002b02941d (posted 2026-11-27, author ppp)
- Format: 图文, 6 images (3:4).
- Metrics: 5,794 / 1,258 / 354 (shares in page data: 4,592).
- Body opens: 「太喜欢了 看了好多帖子」「怕翻车怕诈骗（照骗）」「没想到 真的深得我心」
- Rest of body: 101 characters in 11 lines averaging 8 characters, no punctuation at line ends, spaces instead of commas. Triple repetition for emphasis (「爆闪 巨闪 无敌闪」), one honest limit (「小是真的小」), and it ends 「开心啦啦啦啦」. No emoji. Six topics on two lines after a blank line: #杯子颜值控 #星巴克新品 #昼雪夜焰 #我的星年仪式感 #保温杯 #猫眼杯.
- Images: six phone photos of the same cup in hand and on packaging, from different angles. No text. A cat walks into one.
- Why it works: the title borrows a meme sentence pattern, and the body is pure reaction with one caveat. The six angles answer "does it look like the ads".

**N13. 每年圣诞季都要在muji消费下**
- URL: https://www.xiaohongshu.com/explore/6b03d7a80000000018028561 (posted 2026-11-23, author 鱼籽鱼籽)
- Format: 图文, 4 images (3:4).
- Metrics: 2,422 / 518 / 90 (shares in page data: 413).
- Body: none. Only three topics, one per line: #muji #圣诞氛围 #圣诞礼物指南.
- Images: dark, moody photos of gift-wrapped packages held in hand and a shop shelf. No text.
- Why it works: the title is the entire caption, and the photos are the content. Evidence that a note can do well with no body text at all.

**N14. 非典型极简宿舍**
- URL: https://www.xiaohongshu.com/explore/6b10f71200000000260119f6 (posted 2026-12-03, author 夸美纽斯)
- Format: 图文, 5 images (3:4).
- Metrics: 2,810 / 940 / 228 (shares in page data: 60).
- Whole body (15 characters): 「百搭比数量更重要」「宿舍衣橱分享」
- Nine topics directly under it, including three platform "howto" campaign topics (#收纳分享howto #宿舍改造howto #极简生活howto).
- Images: five photos of one clothes rail, each showing one category (outerwear, tops, trousers). Each has a small block of white caption text in a corner listing the items and counts. The detail lives in those captions, not in the body.
- Why it works: a 7-character title that is a label, one principle as the body, and the inventory on the photos.

**N15. 用宜家复刻的老友记Monica厨房**
- URL: https://www.xiaohongshu.com/explore/6af079a00000000012008047 (posted 2026-11-08, author 菜狗小龚)
- Format: 图文, 6 images (3:4).
- Metrics: 1,862 / 605 / 130 (shares in page data: 554).
- Body opens: 「橱柜1w」「购买送货上门和安装服务花了2000」「柜门改色的木器漆花了200，自己刷了一天」
- Rest of body: one more sentence with the result and the feeling (「现在还没搬进去，已经迫不及待想把它填满！」). About 90 characters, no emoji. Seven topics after a blank line, then an @ mention of an official category account on its own line (@装修薯).
- Images: six photos of the finished blue kitchen from different distances. No text.
- Why it works: a recognisable reference in the title, the three costs people will ask about answered in the first three lines, and photos that deliver the title.

### 2.3 Recommendation or review

**N16. 这么搞笑的韩剧 怎么没人推啊啊啊**
- URL: https://www.xiaohongshu.com/explore/69f1d25a000000003501efca (posted 2026-04-29, author 我最好的朋友是三文鱼和烤肉)
- Format: 图文, 8 images (mixed ratios, including one very long screenshot strip).
- Metrics: 1,715 / 985 / 43 (shares in page data: 76).
- Body opens: 「这部剧真的很好看，怎么没有人看呢！！！」「更新到第六集了！这周还会更新」
- Rest of body: 144 characters in 8 lines. One honest reservation (the maths-study scenes hurt to watch), one image of her own reaction (rolling on the bed laughing, 「哈哈哈哈哈哈哈哈哈哈😂」), one line each on the two leads, and it trails off with 「喜剧喜剧」. Punctuation is expressive: 「！！！」 and 「。。。」. Ten topics after a blank line: genre words, both actors, the show title, #韩剧推荐.
- Images: the official poster as cover (the title is not in the note's title, so the poster and the topics identify the show), then stills with the author's own yellow captions, a screenshot of the show's rating page, and strips of subtitled frames.
- Why it works: the title is a complaint that nobody has recommended it, which reads as a discovery. Collects are more than half of likes: people save it to watch later.

**N17. 滨寿司＞寿司郎＞争鲜** (below core threshold on likes; shares are high)
- URL: https://www.xiaohongshu.com/explore/68dd02380000000005003746 (posted 2025-10-01, author 小果哥)
- Format: 图文, 5 images (3:4).
- Metrics: 817 / 193 / 55 (shares in page data: 1,173).
- Body opens: 「📍滨寿司没有抽奖，寿司郎和争鲜虽然都可以抽奖，但是我从来没抽到过 ，此为一胜」
- Rest of body: about 345 characters, 9 lines, each starting with 📍 and each ending in a running score in mock-classical phrasing (「此为二胜」「此为二不胜」), with prices and one hedge (「只是我吃的那家店的问题」). Last line is the verdict: 「所以综上所述滨寿司大胜」. Four topics attached to the last sentence: the three chains plus one campaign topic.
- Images: cover is a three-photo collage with large outlined text 「寿司郎 VS 滨寿司 VS 争鲜」. Then one table photo per restaurant.
- Why it works: the title is the verdict in 10 characters, and the scorekeeping device makes a comparison fun to read and to argue with.

**N18. 《山姆餐吧》大测评🔥到底哪些值得吃⁉️** (video)
- URL: https://www.xiaohongshu.com/explore/6a3cee22000000000803c839 (posted 2026-06-25, author 88斤的阿呆儿)
- Format: 视频, 1 min 59 s, vertical 9:16, cover 3:4.
- Metrics: 2,522 / 816 / 154 (shares in page data: 3,143).
- Body: no sentences. Seven topics (#山姆 #山姆餐吧 #山姆美食 #山姆新品 #山姆超市 #超市 #美食测评) and two @ mentions of official accounts (@吃货薯 @视频薯).
- The author's own pinned comment carries the question to viewers: 「山姆还有什么好吃的~记得告诉我」.
- Cover: a designed collage. The creator's surprised face, four food shots, the queue, and large rounded text 「山姆餐吧 大测评！」, a 「Top1」 sticker and 「到底好吃吗？！」.
- Why it works: a named place plus a ranking promise, on both title and cover. Shares exceed likes, which fits "send this to whoever I shop with".

### 2.4 How-to, 教程, 攻略

**N19. 这么多Excel快捷键，建议收藏** (account reads like a single-topic tips account)
- URL: https://www.xiaohongshu.com/explore/6b0aa394000000002a0278e9 (posted 2026-11-28, author Excel随手记)
- Format: 图文, 5 images (about 2:3 and 4:5).
- Metrics: 8,182 / 10.1K / 18. Collects exceed likes.
- Whole body (12 characters): 「五张图带你全部了解快捷键」, then seven topics on the same line (#快捷键 #Excel操作技巧 #办公技巧 #零基础学电脑 and two "howto" campaign topics).
- Images: five reference cards. Cover is a keyboard-key grid titled 「Excel常用快捷键」. The others are green-headed tables grouped by modifier key (Ctrl+数字/字符, Ctrl+字母, Ctrl+Shift+数字, Alt+字母/字符).
- Why it works: the images are the whole product, a cheat sheet worth saving. The title says what it is and tells you to save it.

**N20. 存一些说不清楚的down情绪对应的解法(1)**
- URL: https://www.xiaohongshu.com/explore/6afd7a94000000002a010a93 (posted 2026-11-18, author 幸福小lian)
- Format: 图文, 1 image (4:3 landscape).
- Metrics: 5,320 / 4,047 / 45 (shares in page data: 744).
- Body opens: 「1. 空虚感：什么都没发生，但就是提不起劲」「原因：大脑的奖励机制在期待和得到之间失衡。」
- Rest of body: about 710 characters. Four numbered items separated by blank lines, each with the same three lines: a name and a one-clause description of the feeling, 「原因：」, 「解法：」. The fixes are concrete actions (hold a wall sit, wring a wet towel, two inhales and a long exhale). Research is mentioned loosely with no links. No intro, no outro, no emoji. Eight topics after a blank line.
- Images: one soft photo of cocoa being poured into a red mug. No text. The image has nothing to do with the list and works as a mood.
- Why it works: the title uses 「存」 (save these) and a series number, the item names match how people describe the feelings, and every item ends in something to do. Collects are 76% of likes.

**N21. J 人花 72h 总结的大连攻略已经 next level**
- URL: https://www.xiaohongshu.com/explore/69e34f7d000000002301290a (posted 2026-04-18, author 小五饿不着)
- Format: 图文, 9 images (3:4).
- Metrics: 1,666 / 1,939 / 79 (shares in page data: 634). Collects exceed likes.
- Body opens: 「五一想去大连的姐妹，这一篇直接抄作业，不用愁了🥰」「-」「✅ 大连 DAY1 路线」
- Rest of body: 166 characters. Three ✅ day headings, each followed by one line of stops joined with ➡️ (「菱角湾 ➡️ 渔人码头 ➡️ 棒棰岛 ➡️ …」). A line holding only 「-」 separates blocks. 24 emoji, all structural. Then 18 linked topics in one unbroken run, nearly all "大连 + something" search phrases.
- Images: cover is a lavender text card in the quote style: 「计划去大连 最终还是放弃了 精心做好的攻略 就分享给有缘人参考吧」. Images 2 to 9 are screenshots of the phone's memo app (备忘录): day headings highlighted in yellow, time ranges, place names with a pin and the price in brackets, a row of three small photos per stop, and red handwritten arrows with the walking or taxi time between stops.
- Why it works: the detail is in the memo screenshots, which look personal and are easy to save. The body repeats only the route skeleton. The cover is a small story (I planned it and could not go).

**N22. 厦门旅游攻略｜三天两夜不绕路版🔥**
- URL: https://www.xiaohongshu.com/explore/6a6a07a6000000000101f8ea (posted 2026-07-29, author 布依孜则)
- Format: 图文, 11 images (3:4).
- Metrics: 1,804 / 1,633 / 32 (shares in page data: 840).
- Body: no sentences. Seven topics and one emoji: #吃货友好旅行 #美食锐评从夯到拉 #旅游攻略 #出行攻略 #游玩攻略 #特种兵大学生旅游 #旅游小众城市 🏙️.
- Images: all eleven are memo-app screenshots in the same layout as N21 (「厦门Day1：」, time range, 📍 place, price in brackets, two lines of advice, three photos). The cover is simply the first memo page.
- Why it works: the title is the search query plus a promise (「不绕路」). Everything else is on the images.

**N23. 🇫🇷巴黎一个人怎么玩｜6天5晚含地图路线版**
- URL: https://www.xiaohongshu.com/explore/68bd7bee000000001c031631 (posted 2025-09-07, edited 2025-09-22, author 中午吃什么)
- Format: 图文, 18 images (the maximum; cover 3:4, others mixed, including landscape map screenshots).
- Metrics: 2,566 / 3,326 / 93 (shares in page data: 807). Collects exceed likes.
- Body opens: 「第N编-更新了一下p2整体路线图对巴黎能比较有概念」「迪士尼还有凡尔赛宫离主要的景区比较远都各自需要预留一天的时间」
- Rest of body: about 660 characters. A paragraph on where she stayed and how she grouped sights, pointing at specific images (「可以看p3、6、11、15」). A dash list of 16 sights. A paragraph on transport, the hotel name, one restaurant she went to three times, advice to book tickets. Three footnote lines starting with `**`. Light punctuation, two stickers. Ten topics on the last line.
- Images: cover is a four-photo collage with outlined text 「🇫🇷巴黎 Solo Trip 6天5晚」. Then a map with each day's area boxed in red, per-day tables (sight, how to get there, minutes), per-day route maps, and photo collages.
- Why it works: the title answers a specific worry (alone, how many days, has maps). The body cross-references the images and is updated after reader questions.

**N24. 星露谷物语-如何种出巨大作物教程攻略** (below core threshold)
- URL: https://www.xiaohongshu.com/explore/6991e4c2000000000a0335bb (posted 2026-02-15, edited 2026-02-21, author 圆圆的脑袋)
- Format: 图文, 3 images (3:4).
- Metrics: 894 / 426 / 11 (shares in page data: 151).
- Whole body: 「包含哪些作物可种出巨大作物，以及巨大作物的产生方式和注意事项」, then ten topics on the next line (game name variants, #模拟经营 #steam #像素风).
- Images: three infographic cards drawn in the game's own parchment style, with headed sections (简要介绍, 产生条件, 适用作物, 种子获取 as a table, 种植范例).
- Why it works: a hobby guide where the card is the guide and the body is one sentence saying what the card covers.

**N25. 《与美食相处》免油炸空气大薯角🥔** (video)
- URL: https://www.xiaohongshu.com/explore/6958e5d4000000001e034567 (posted 2026-01-03, author 7东7)
- Format: 视频, 2 min 16 s, vertical 9:16, cover 3:4.
- Metrics: 9,196 / 4,125 / 140 (shares in page data: 1,003).
- Whole body (93 characters, one run-on sentence with emoji as commas): 「迎接新的一年🎆大扫除结束后买了新鲜蔬菜填满冰箱🤗土豆挑选块头大的做成大薯角🥔不去皮，制作过程片中有提到…」 and it ends 「希望你能喜欢～祝大家新年快乐吧🍀」. Five topics attached directly, no spaces.
- Cover: a close-up of a potato wedge with dip about to be eaten, green background. No text.
- In the comments the author answers method questions in detail (which oil, why soak then coat), so the recipe continues there.
- Why it works: a series name in 《》, then the dish and its selling point (no deep-frying). The body is a diary line, and it says twice that the method is in the video.

**N26. 超详细｜用AI 从0-1给自己搭个专属工作台** (video)
- URL: https://www.xiaohongshu.com/explore/6af6efee000000001c030e59 (posted 2026-11-13, author 小七姐不小气)
- Format: 视频, 3 min 11 s, horizontal 16:9, cover 3:4.
- Metrics: 3,223 / 3,824 / 978. Collects exceed likes.
- Body: no sentences, ten topics (#AI工具 #AI教程 #个人工作台 #提高工作效率 and two "howto" campaign topics).
- Cover: a designed 3:4 card. Large two-line text 「我的创作工作台 / 从0到1搭出来」, the creator's face, a screenshot of the finished tool.
- Why it works: a tutorial people save and ask about (978 comments). The title leads with 「超详细」 and states the outcome.

### 2.5 List or 合集

**N27. 大学生有电脑别浪费…** (account reads like a training-niche content account)
- URL: https://www.xiaohongshu.com/explore/690c031d0000000007001a7b (posted 2025-11-06, author 网安潇潇)
- Format: 图文, 1 image (3:4).
- Metrics: 10.5K / 9,626 / 73 (shares in page data: 453).
- Body opens: 「1、学PPT」「为啥学？」「课堂报告、比赛答辩、毕业展示都要用。做得清楚好看，老师同学都夸」
- Rest of body: about 870 characters in 49 short lines with no blank lines. Eight numbered skills, each with the same slots: 「为啥学？」 with one sentence of everyday uses, then 「跟谁学：」 with two lines starting ➔ that name a channel and say in brackets what it is good for. One closing line: 「🌟 每天花1小时，坚持一个月，收获远超想象！」 Ten topics on the last line. Wording is spoken: 「为啥」, 「不用求人还省钱」.
- Images: one image, a dark screenshot of a university timetable with large white outlined text over it: 「大学生有电脑 一定不要浪费的 八个技能」.
- Why it works: the reader is named in the first three characters of the title, the cover gives the count, and every item answers "why" and "where do I start". Collects are 92% of likes.

**N28. 收藏!我心中的兴趣旅行最佳目的地TOP34** (account reads like a food and travel content account)
- URL: https://www.xiaohongshu.com/explore/6979ecec000000000b00bbef (posted 2026-01-28, author 靠谱吃货)
- Format: 图文, 1 image (tall, about 3:5).
- Metrics: 3,237 / 1,836 / 90 (shares in page data: 425).
- Body: the title repeated once, then ten topics after a blank line (#假期去哪玩 #国内游 #周边游 #春节去哪玩 #旅游攻略 and others).
- Images: one tall image of plain black text on white, like a typed note. Two lines of disclaimer (「仅代表个人体验，还有很多地方没去过」), one heading line, then 34 numbered lines, each "a kind of traveller or mood：three or four cities" (「7. 嗦粉星人本命城：柳州、南昌、衡阳」).
- Why it works: a list organised by what the reader wants instead of by place, posted before a holiday, and short enough per line to argue with in the comments.

**N29. 悄悄挖来书单，刘亦菲究竟读了多少书？** (account reads like a book content account; the prose may be AI-assisted, which I cannot verify)
- URL: https://www.xiaohongshu.com/explore/6a59f5f2000000000503b1f4 (posted 2026-07-17, author 念念读书)
- Format: 图文, 10 images (mostly 3:4).
- Metrics: 1,530 / 1,026 / 19 (shares in page data: 58).
- Body opens: 「邓超说在片场看到她看书，以为装的，“直到有天我去看，才发现她居然真的在看。”」
- Rest of body: about 950 characters, at the limit. First half is a short essay in 12 small paragraphs about reading and being alone, built on quotes from the actress. Second half is a bare list of about 30 book titles in 《》, one per line. It ends with a labelled prompt: 「📚 今日互动：你最近一次“和自己相处”超过两小时，是什么时候？」 Ten topics on the last line.
- Images: cover is a two-photo collage of the actress reading, with outlined text 「刘亦菲究竟读了多少书」 and a smaller second line. Then screenshots of her old posts and photos of her with books.
- Why it works: a famous name gives a reason to click on a reading list. It is the only core note that ends with an explicit question to readers, and it has the fewest comments of the long notes (19), so the prompt did not visibly help.

### 2.6 Other video notes

**N30. 如果不提她 好像没有办法讲述我的青春...** (video, vlog)
- URL: https://www.xiaohongshu.com/explore/6affd523000000002301147e (posted 2026-11-20, author 飙马野人)
- Format: 视频, 6 min 33 s, vertical 9:16, cover 3:4.
- Metrics: 19.9K / 1,432 / 743 (shares in page data: 1,080).
- Body: no sentences. Two topics: #vlog #友情.
- Cover: a frame of the creator eating and close to tears, with two lines of text at the top: 「30岁未婚独立女」 in white and 「真实记录见绝交十年的闺蜜」 in a highlighted band.
- Why it works: the title is a line of feeling with no keywords, and the cover text supplies the facts (who, what happens). Title and cover split the job.

**N31. 在程序员最吃香的那几年工作 是什么体验** (video, talking to camera)
- URL: https://www.xiaohongshu.com/explore/6b0bf4e7000000001603c12b (posted 2026-11-29, author 陈同学在上海)
- Format: 视频, 3 min 46 s, vertical 9:16, cover 9:16.
- Metrics: 5,217 / 615 / 1,187 (shares in page data: 3,500).
- Body: no sentences. Two topics: #程序员 #互联网.
- Cover: a plain talking-head frame in a bedroom with the title repeated as yellow outlined caption text in the lower third.
- Why it works: the 「…是什么体验」 question form promises a first-hand account, and the topic invites other people's stories (1,187 comments on 5,217 likes).

**N32. 看完ENEMY大结局，才发现里面的细节** (video; account reads like a drama-commentary account)
- URL: https://www.xiaohongshu.com/explore/69fa19720000000035029b6a (posted 2026-05-06, author 抓马刘铁柱)
- Format: 视频, 1 min 50 s, vertical 9:16, cover 9:16.
- Metrics: 1,821 / 318 / 14 (shares in page data: 172).
- Body: no sentences. Ten topics, mixing the work's title, creator names, and feeling words (#细节 #心酸 #感人 #都给我去看 #期待第二部).
- Cover: a dark frame from the work, no text.
- Why it works: the 「看完X，才发现…」 title promises details the viewer missed.

**N33. 【麦当劳】实现薯条自由啦9.5两份中薯！** (video; a deal tip, not a style model for this skill)
- URL: https://www.xiaohongshu.com/explore/6a451155000000001101951b (read through a page reader; the page shows "Edited at Aug 29", author 一鸣超爱吃🍟)
- Format: 视频, 5 seconds.
- Metrics: 24.2K / 2,062 / 291.
- Whole body: 「麦当劳必点单品，9.5性价比在线！」 plus eight topics.
- Kept only as evidence that a video note can be a few seconds long. I did not see its cover.

## 3. Style traits

Everything here is an observation on the core set: the 26 directly-read notes with at least 1,500 likes (20 图文, 6 视频), unless a line says otherwise. Counts come from the saved page data (`.amp/in/orb-backup/rn/`), not from memory. "Bodies with sentences" means the 19 core notes whose body has at least one sentence (the other 7 have topics only). The sample is small and was picked from notes that already did well, so read "N of 26" as a description of these notes, not as a rate for the platform.

### 3.1 Wording

**Titles**

- Length, counted the way the web publisher counts: 7 to 22, median 16.5. 10 of 26 use 18 or more of the 20 available. 5 of 26 use 12 or fewer (N4, N10, N11, N14, N27). Long and short both work. The short ones are plain statements (「非典型极简宿舍」, 「美食综被我看成职场综了」).
- 14 of 26 titles are a first-person statement or reaction, something the author would say aloud: 「今年冬天吃了很多三文鱼饭」, 「我不想赋予solo trip太多意义。」, 「这个苹果杯也太圣诞了！」 (N1, N2, N3, N4, N5, N10, N11, N12, N13, N16, N20, N21, N30, N32). This is nearly every opinion and daily-life note.
- The other 12 are built for search or for a promise: keyword｜promise (N22, N23, N26), a question (N18, N29, N31), an instruction to the reader (N19 「建议收藏」, N27, N28 「收藏!」), a label (N14, N15), or a series name plus the subject (N25). This is nearly every how-to and list note.
- 7 of 26 titles contain a number (N2, N20, N21, N22, N23, N26, N28). 6 of those 7 are how-to or list notes. The number is a duration, a count or an age: 「三天两夜」, 「6天5晚」, 「TOP34」, 「40岁」.
- 11 of 26 titles contain a proper noun that people search for: a person, show, place, shop or tool (N1, N13, N15, N18, N19, N21, N22, N23, N26, N29, N32). 14 of 26 contain a number or a proper noun. Almost all of the rest name their subject with an ordinary noun (三文鱼饭, 杯子, 宿舍, 韩剧, 电脑, 程序员). Only N5 and N30 give the reader no searchable subject, and N30 puts the facts on the cover instead.
- 10 of 26 titles mix in a Latin-script word (Vogue, solo trip, muji, Monica, Excel, down, next level, AI, TOP34, ENEMY). These cost half a character each.
- 4 of 26 titles contain emoji (N18, N22, N23, N25): a flag, 🔥, a food emoji. All four are how-to or review notes. No opinion or daily-life title has one.
- 11 of 26 titles have no punctuation mark at all. 3 use a half-width space as a pause instead of a comma (N16, N30, N31). Marks that do appear: 「｜」 to split keyword from promise (3), 《》 around a series or segment name (2), a trailing ellipsis (2: N27, N30), an exclamation mark (2), a question mark (2), a full stop (1: N3, where it makes the sentence sound final).
- Recurring title patterns, with the notes that use them:
  - a turn inside one sentence: 「…果然…，却…」 (N2), 「看完X，才发现…」 (N32), 「…被我看成…了」 (N4)
  - a complaint that is really a recommendation: 「…怎么没人推啊啊啊」 (N16), 「跟你们没买…的人说不清楚」 (N12)
  - search query plus qualifier: 「厦门旅游攻略｜三天两夜不绕路版」 (N22), 「巴黎一个人怎么玩｜…含地图路线版」 (N23), 「超详细｜…从0-1…」 (N26)
  - audience first: 「大学生有电脑别浪费…」 (N27)
  - save cue: 「存一些…」 (N20), 「…，建议收藏」 (N19), 「收藏!…」 (N28)
  - 「…是什么体验」 (N31)
  - a series marker: 「(1)」 (N20), 《与美食相处》 (N25)
- No core title uses the stock shock words that creator guides list (震惊, 绝了, 救命, 谁懂啊). 0 of 26.

**Body wording**

- 0 of 26 bodies open with a greeting or a self-introduction (no 大家好, 哈喽, 宝子们, 家人们). 1 of 26 addresses readers as 姐妹 (N21).
- 0 of 26 ask for a like or a follow. The save cue, where there is one, is in the title (3 notes, listed above).
- 11 of the 19 bodies with sentences use 「我」. 8 of 19 contain 「你」.
- Two registers, and a note stays in one of them.
  - Chat register (N10, N11, N12, N14, N15, N16, N21, N23): short lines, usually no punctuation at the end of a line, spaces in place of commas, asides in brackets. Lines without end punctuation: 10 of 11 in N12, 28 of 31 in N23, 9 of 9 in N21. Average line length 7 to 29 characters.
  - Written register (N1, N2, N3, N20): full sentences with standard punctuation, paragraphs of 60 to 100 characters, no emoji. N2 is the same register in short dialogue lines (average 24 characters).
- Spoken forms appear in both registers: 「为啥」 (N27), 「咋知道」 (N2), 「毛算一下」 (N4), 「好看死了」 (N11), 「1w」「7w」 for 万 (N4, N15).
- Emphasis is done by lengthening and repeating, not by adjectives: 「啊啊啊」 (N16 title), 「开心啦啦啦啦」 (N12), 「爆闪 巨闪 无敌闪」 (N12), 「！！！」 and 「。。。」 (N16), 「哈哈哈哈」 (N4, N16).
- Honest limits are common in recommendations: 「小是真的小」 (N12), the maths scenes are hard to watch (N16), 「只是我吃的那家店的问题」 (N17, outside core), 「仅代表个人体验」 (N28, on the image).
- Emoji. 15 of 26 bodies contain none. Among the 19 bodies with sentences, 9 have none and 10 have some. Where they appear they do one of three jobs:
  - tone, using the platform's own stickers written as `[笑哭R]`, `[派对R]`, `[doge]` (N4 has 11, N11 has 4, N10 has 1)
  - structure, as bullets and arrows: 1️⃣ (N5), ✅ ➡️ (N21), ➔ 🌟 (N27), 📚 (N29), 📍 (N17, outside core)
  - emoji used as commas or decoration inside a sentence, which is the rarest: N25, and one each in N16 and N21
- Three of the five opinion and story notes have no emoji at all, including the two with the most likes (N1 at 41.3K, N2 at 8,569, and N3). N4 and N5 use them.
- Absolute words are used freely in personal judgment: 11 of 26 bodies contain 「最」.

### 3.2 Structure

- **Body length falls into three groups with a gap between them.** 11 of 26 have under 40 characters before the topics (7 of those have no sentence at all). 6 of 26 have 90 to 250 (N11, N12, N15, N16, N21, N25). 9 of 26 have 600 to 950 (N1, N2, N3, N4, N5, N20, N23, N27, N29). No core note has between 250 and 590.
- Which group a note is in follows from where the content lives:
  - opinion and story notes (N1 to N5) are all in the long group
  - daily-life notes (N10 to N15) are all at 0 to 245 characters
  - guides whose content is on the images (N19, N21, N22, N26, N28) are short
  - lists whose items are in the body (N20, N27) are long
- **Opening line.** The first line is already content in all 19 bodies with sentences:
  - a verdict or reaction: 4 (N10, N11, N12, N16)
  - one line saying what this is: 4 (N5, N19, N23, N28)
  - a time marker that starts the story: 2 (N1 「两年前，…」, N2 「前些日子，…」)
  - the thesis or principle: 2 (N3, N14)
  - numbers straight away: 2 (N4, N15)
  - item 1 with no introduction: 2 (N20, N27)
  - a line to the reader naming the occasion: 1 (N21 「五一想去大连的姐妹，…」)
  - an anecdote about a famous person: 1 (N29)
  - a diary line: 1 (N25)
- **Body shapes** seen more than once:
  - paragraphs with a blank line between them (N1, N3, N4; N2 in blocks of short lines)
  - numbered items that all have the same slots (N5: who, what happened, what I learned. N20: feeling, 原因, 解法. N27: 为啥学, 跟谁学)
  - a handful of short reaction lines (N10, N11, N12, N14, N15, N16)
  - a route skeleton, one line per day (N21)
  - prose, then a dash list, then footnotes that point at image numbers written as p-numbers, 「可以看p3、6、11、15」 (N23 only)
- Blank lines separate paragraphs in 9 of the 19 bodies with sentences (N1, N2, N3, N4, N11, N12, N20, N23, N29). The two densest lists (N5, N27) use none and rely on numbering. N21 uses a line containing only 「-」.
- There are no headings or bold. The platform body is plain text. Structure comes from numbering, emoji bullets, 「：」 labels and line breaks.
- **Endings**, across the 19 bodies with sentences:
  - the note stops after its last item or last fact, with no closing line: 7 (N10, N14, N19, N20, N21, N23, N28)
  - a feeling or a line that closes the scene: 5 (N5, N11, N12, N15, N25), for example 「好了，明天开始这就是我的牛奶杯了」
  - an aphorism or encouragement: 3 (N1, N3, N27)
  - a joke or trailing off: 2 (N4, N16)
  - a rhetorical question about the story, not addressed to readers: 1 (N2)
  - an explicit question to readers: 1 (N29, which got 19 comments, the fewest of the long notes)
- One video puts its question to viewers in the author's pinned comment instead of the body (N18). In N25 the author answers method questions at length in the comments.
- **Topics.** All 26 have at least one. Median 7, range 1 to 18. 7 of 26 have exactly 10. 8 of 26 have 5 or fewer. The two videos that are personal stories have 2 each (N30, N31).
- Topic placement: 25 of 26 put all topics after the text. Of those 25, 10 put them after a blank line, 12 on a new line directly under the text (or as the whole body), and 3 attach them to the end of the last sentence (N11, N19, N25). Only N5 puts topics inside the text, one at the end of each section.
- What the topics are, in rough order of frequency:
  - the subject as plain keywords, often several near-synonyms in a row (N10 has #三文鱼 #三文鱼刺身 #三文鱼饭; N18 has five 山姆 topics; N21 has 18 「大连…」 phrases)
  - names: the show, the cast, the place, the shop (N1, N4, N16, N29, N32)
  - platform campaign topics, such as the 「…howto」 family and seasonal ones like #圣诞礼物指南 (at least N11, N13, N14, N19, N26)
  - a personal series or identity topic (N2: #一个80后独居大叔的日常)
  - a joke written as topics (N10: #我大言不惭地讲 #日料店未必有我做的好吃)
- 2 of 26 also @ an official category account at the end (N15 @装修薯; N18 @吃货薯 @视频薯).

### 3.3 Media

- **Cover ratio**: 3:4 in 19 of 26. Exceptions are listed in section 1.2.
- **Cover type**, by my reading of each cover image:
  - a photo with no added text: 12 of 26 (11 of the author's own photos, plus the official poster in N16)
  - a photo with a small caption in a corner: 1 (N14)
  - a photo or collage with large overlaid text: 7 (N18, N23, N26, N27, N29, N30, N31)
  - a text-only card: 4 (N1, N4, N21, N28)
  - a screenshot or reference card that is itself content: 2 (N19, N22)
- So 13 of 26 covers carry large text and 13 do not. The split follows the kind of note:
  - daily-life notes: 0 of 6 have large cover text (N10 to N15)
  - how-to and list notes: 8 of 9 do (N19, N21, N22, N23, N26, N27, N28, N29; the exception is N20, a mood photo)
  - opinion and story notes N1 to N5: 2 text cards, 3 plain photos
  - videos: 4 of 6 do
- When a cover has a headline, it is short: 2 to 4 lines, roughly 8 to 28 characters, in 10 of the 13. The other 3 are full pages of content (N19, N22, N28).
- **Cover text and title split the work.** In 5 notes the cover adds what the title leaves out:
  - N27: the title stops at 「…别浪费…」 and the cover supplies 「八个技能」
  - N30: the title is a feeling and the cover gives the facts (「30岁未婚独立女」, meeting a friend after ten years)
  - N4: the title gives the angle and the cover gives the claim (「现金流快拉爆了」)
  - N21: the cover tells a small story (planned the trip, could not go)
  - N26: the cover restates the outcome in the first person
  - In 5 others the cover repeats the title or its key phrase (N1, N18, N23, N29, N31).
- Overlaid cover text is large, white or yellow with a dark outline, in 2 to 3 lines (N23, N27, N29, N31). Designed covers with a face, stickers and several fonts appear only on videos (N18, N26).
- **Faces**: the author's face is on 5 of 26 covers (N2, N18, N26, N30, N31), and 4 of those are videos. No daily-life cover shows a face. Hands holding the object are common instead (N11, N12, N13).
- **Photos look like phone photos**: natural light, ordinary rooms and tables, several angles of the same thing (N10, N12, N15). No studio shots in the daily-life group.
- **Image count** for the 20 图文 notes: median 5, range 1 to 18.
  - 5 use one image (N3, N4, N20, N27, N28). In all five the words carry the note, in the body or on that one image.
  - daily-life notes use 2 to 6
  - travel guides use 9, 11 and 18 (N21, N22, N23)
- **Three ways to split the work between images and body**:
  - the body carries it and the image is a hook or a mood: 7 of 26 (N1, N2, N3, N4, N5, N20, N27). In N2, N5 and N20 the photos have no connection to the text.
  - the images or the video carry it and the body is a line or nothing: 12 of 26 (N10, N13, N14, N19, N21, N22, N28, and videos N18, N26, N30, N31, N32)
  - both carry part: 7 of 26 (N11, N12, N15, N16, N23, N25, N29)
- **Text on inner images** takes a few fixed forms:
  - screenshots of the phone's memo app used as guide pages (N21, N22)
  - tables and annotated maps (N23)
  - reference cards (N19; N24 outside core)
  - a short caption on a photo (N14, N16)
  - a screenshot as proof: the DM thread in N1, a rating page in N16, old posts in N29
- **Video**: 5 of 6 core videos have no sentence in the body. The title, the cover text and the topics do all the written work. The exception is N25, with one diary sentence.

### 3.4 What the numbers under a note suggest

These are correlations in 26 notes, not proof of cause.

- 收藏 is at least 90% of likes on 6 notes, all how-to or list: N19 (10.1K against 8,182), N21, N22, N23, N26, N27. It is 57% to 76% on N16, N20, N28, N29.
- 收藏 is about a third of likes or less on every opinion, story and daily-life note (N1 to N5, N10 to N15, N30, N31).
- Comments are highest relative to likes where readers can take a side or tell their own version: N2 (4,228 comments on 8,569 likes), N26 (978 on 3,223, a tutorial people ask questions about), N31 (1,187 on 5,217).

### 3.5 General creator advice, compared with the sample

This block is **general creator advice**: claims that circulate in creator guides and in the official e-commerce course. I list each next to what the sample shows. I did not test any of them.

| Advice | Where it comes from | What the 26 core notes show |
|---|---|---|
| Do not put text on the cover | Official e-commerce course, for product notes | 13 of 26 covers carry large text, and 8 of 9 how-to and list covers do |
| Keep 图文 bodies at 100 to 400 characters | Official e-commerce course | 4 of the 20 图文 bodies fall in that range (N11, N12, N16, N21). Most are far shorter or far longer |
| Use 4 to 8 topics (or more) | Official e-commerce course | Median 7. Personal story videos do well with 2 |
| End with a question to get comments | Common in creator guides | 1 of 26 does, and it has few comments. The most-commented notes end on the story itself |
| Break up text with emoji | Common in creator guides | 10 of 19 bodies with sentences use emoji. The two most-liked opinion notes (N1, N2) use none |
| Put a number in the title | Common in creator guides | 7 of 26, almost all how-to or list notes |
| Avoid 极限词 or the note is throttled | Common in creator guides | 11 of 26 bodies contain 「最」. The official rules I found target commercial promotion |
| Use a 3:4 cover | Official e-commerce course and publisher | 19 of 26 |

## 4. Template skeletons

Seven skeletons. Each is abstracted from the notes named in it, and the slot descriptions quote those notes. Lengths are the observed ranges of the source notes, not rules. Notes marked "below core" have fewer than 1,500 likes and are cited only for their shape.

Choosing between them: decide first where the content will live. If the words are the content, use T1, T2 or T4. If the pictures are the content, use T3, T5 or T6. If it is a video, use T7.

### T1. 亲历故事带立场 (a first-person story that takes a position)

- **Abstracted from**: N1 (41.3K likes), N2 (8,569 likes, 4,228 comments).
- **Suits**: something that happened to the writer that bears on an argument people are having, or a family or work scene where readers will take sides.
- **Cover**: one of two.
  - A text card with the claim in 2 or 3 large lines (N1: 「2年前，我也曾经给刘冲发过求职私信。」).
  - A plain photo of the writer or the setting, no text (N2).
- **Other images**: proof, such as screenshots with personal details blurred (N1), or unrelated photos from the same period (N2).
- **Title** (15 to 18): one sentence about the writer with a concrete fact and a turn. 「我也曾…」 (N1). 「40岁果然…，却…」 (N2).
- **Body** (700 to 950 characters, no emoji, blank lines between blocks):
  1. A time marker and the setting in the first sentence (「两年前，…」, 「前些日子，…」).
  2. What happened, in order. Short paragraphs (N1) or one line per turn of dialogue (N2).
  3. The turn or the reveal, placed late.
  4. What it meant, and the writer's position in plain words.
  5. A last line: an aphorism, a word to the person concerned (N1), or a rhetorical line (N2).
- **Topics**: 4 to 6 on the last line. The names involved (N1), or the writer's own series and identity topics (N2).

### T2. 单一角度的观后感 (one angle on a show, film, book or idea)

- **Abstracted from**: N4 (5,828 likes), N16 (1,715), N3 (4,023, the essay variant), N32 (title form only). Below core, for shape: N6, N8, N9.
- **Suits**: commentary on something the reader may also have watched or read, or a disagreement with a common view.
- **Cover**: one image is enough (N3, N4, N6). Options seen:
  - a text card with the work's name and the claim in one sentence (N4, N6)
  - the official poster (N16)
  - one quiet photo, for an essay (N3)
- **Title** (11 to 17): the angle or the reaction. The work's name can be left to the cover and the topics.
  - 「美食综被我看成职场综了」 (N4)
  - 「这么搞笑的韩剧 怎么没人推啊啊啊」 (N16)
  - 「我不想赋予solo trip太多意义。」 (N3)
  - 「看完X，才发现…」 (N32)
- **Body**, in one of two sizes: about 150 characters of reaction (N16), or 600 to 900 of argument (N3, N4, N6).
  1. Optional first line 「有剧透！」 (N9).
  2. The claim or the evidence at once. N4 opens with the numbers. N3 opens with the thesis.
  3. Two to four points, each tied to a specific episode, scene or figure.
  4. One reservation or concession (N16: some scenes are hard to watch. N6: answers the other viewers).
  5. The writer's own reaction, or what they will do next (N6: rewatch every autumn).
  6. An ending that is a joke, a wish or an aphorism. No question to readers.
- **Topics**: 6 to 10 at the end: the work, the season, cast names, genre words (N4, N16). An essay can carry one (N3).

### T3. 一图一句日常 (a daily moment or a find, led by photos)

- **Abstracted from**: N10 (4,536), N11 (11K), N12 (5,794), N13 (2,422), N14 (2,810), N15 (1,862).
- **Suits**: a meal, a purchase, a room, a small habit. Also a product verdict by an ordinary buyer (N11, N12).
- **Cover**: the writer's own phone photo of the thing, 3:4, no text. In hand or on the table. No face.
- **Other images**: 2 to 6 in total, the same subject from different angles. If detail is needed, put a small caption on each photo (N14).
- **Title** (7 to 15): a diary sentence or a reaction.
  - 「今年冬天吃了很多三文鱼饭」 (N10)
  - 「这个苹果杯也太圣诞了！」 (N11)
  - 「非典型极简宿舍」 (N14)
- **Body** (0 to 250 characters; N13 has none):
  1. A reaction or verdict line (N10: 「最好吃的还是最简单的」).
  2. One to three facts people will ask about: ingredients (N10), costs (N15), size (N12).
  3. Optional: an aside in brackets or an honest limit (N11, N12).
  4. Optional: a line that closes the scene (N11).
  - Short lines, usually no punctuation at line ends. Platform stickers are optional. The shop or brand does not have to be named (N11).
- **Topics**: 3 to 9, after the text. Subject keywords, plus a seasonal or campaign topic (N11, N13, N14). A joke can be written as topics (N10).

### T4. 同构编号清单 (a numbered list in the body, every item with the same slots)

- **Abstracted from**: N5 (6,274), N20 (5,320 likes, 4,047 收藏), N27 (10.5K likes, 9,626 收藏). Below core, for a variant: N17.
- **Suits**: lessons, fixes, skills, or people and things the writer can compare on the same two or three questions.
- **Cover**: a single image is enough.
  - a mood photo with no text (N20) or casual photos (N5)
  - a photo with three lines of large text giving the audience and the count (N27: 「…八个技能」)
- **Title** (10 to 19): who it is for, or a save cue, plus what the list is. A series number is optional.
  - 「大学生有电脑别浪费…」 (N27)
  - 「存一些…的解法(1)」 (N20)
  - 「惊觉遇到的每个男人都是命运的安排」 (N5, a reframing idea instead of a cue)
- **Body** (700 to 950 characters; N5 reaches exactly 1,000 with topics):
  1. Optional single line saying what this is (N5: 「记录一下…」). N20 and N27 start at item 1.
  2. Four to eight items. Each has a label line (number plus a name) and then the same two or three slots with the same labels every time: 「原因：」「解法：」 (N20), 「为啥学？」「跟谁学：」 (N27), who / what happened / what I learned (N5).
  3. Each item ends in something to do or a lesson.
  4. One closing line (N5, N27) or none (N20).
- **Topics**: 8 to 10 on the last line. N5 instead puts one topic at the end of each item.
- **Variant, a comparison with a verdict** (N17, below core): the title is the verdict (「滨寿司＞寿司郎＞争鲜」), each line is one criterion ending in a running score, and the last line declares the winner.

### T5. 备忘录截图攻略 (a guide carried by memo screenshots and maps)

- **Abstracted from**: N21 (1,666 likes, 1,939 收藏), N22 (1,804 / 1,633), N23 (2,566 / 3,326).
- **Suits**: trip plans, routes, any plan with days, places, times and prices.
- **Cover**, three options seen:
  - a text card with a small story (N21: planned the trip, could not go, sharing the plan)
  - the first memo page itself (N22)
  - a photo collage with the destination and number of days in large outlined text (N23)
- **Other images** (9 to 18 in total):
  - memo-app screenshots laid out by day: a day heading, a time range, 📍 the place with the price in brackets, one or two lines of advice, a row of small photos (N21, N22)
  - a map with each day's area boxed, and per-day tables of sight, transport and minutes (N23)
- **Title** (17 to 22):
  - place + 攻略 or 怎么玩 + 「｜」 + duration + a qualifier: 「…｜三天两夜不绕路版」 (N22), 「…｜6天5晚含地图路线版」 (N23)
  - or a first-person line about the effort: 「J 人花 72h 总结的…攻略…」 (N21)
- **Body**, in one of three sizes:
  - none, topics only (N22)
  - a skeleton of about 170 characters: one line to the reader naming the occasion, then a ✅ heading per day with the stops joined by ➡️ (N21)
  - full, about 660 characters: an update note, where the writer stayed and how the sights were grouped, pointers to image numbers (「可以看p3、6、11、15」), a dash list of sights, transport, one place to eat, footnotes (N23)
- **Topics**: 7 to 10 at the end, as "place + activity" search phrases. N21 has 18.

### T6. 一图即干货卡片 (the image is the reference, the body is one line)

- **Abstracted from**: N19 (8,182 likes, 10.1K 收藏), N28 (3,237 / 1,836). Below core, for shape: N24. N19 and N28 are content-style accounts, so treat the format as the evidence, not the account.
- **Suits**: a cheat sheet, a ranked or grouped list, a hobby guide that fits on one to five cards.
- **Cover and images** (1 to 5):
  - cards with a title at the top and a table or grid (N19, N24)
  - or one tall image of plain typed text: two lines of disclaimer, a heading, then numbered one-line items (N28: 34 lines of "kind of traveller：three or four cities")
- **Title** (14 to 18): what it is, plus a save cue.
  - 「这么多Excel快捷键，建议收藏」 (N19)
  - 「收藏!我心中的…TOP34」 (N28)
- **Body**: one sentence saying what the images cover (N19: 「五张图带你全部了解快捷键」), or the title repeated (N28).
- **Topics**: 7 to 10, subject keywords plus campaign topics.

### T7. 视频笔记：标题与封面分工 (a video note where title and cover share the writing)

- **Abstracted from**: N18 (2,522), N25 (9,196), N26 (3,223 likes, 3,824 收藏), N30 (19.9K), N31 (5,217 likes, 1,187 comments), N32 (1,821).
- **Suits**: a vlog, a talk to camera about an experience, a recipe, a software tutorial, a tasting or review, short commentary on a show.
- **Video**: vertical 9:16 (5 of 6), just under 2 minutes to 6.5 minutes. The one horizontal video is a software tutorial (N26).
- **Cover**: 3:4 in 4 of 6. Three options seen:
  - a frame with one or two lines of large text giving who and what (N30: 「30岁未婚独立女」 and what happens. N31: the title repeated as a caption)
  - a designed card with the creator's face and the outcome or the question (N18, N26)
  - a plain appetising frame with no text (N25)
- **Title** (17 to 20), one of:
  - a line of feeling, with the facts left to the cover (N30)
  - 「…是什么体验」 (N31)
  - 《series name》 + the subject + its selling point (N25)
  - 「超详细｜…」 + the outcome (N26)
  - the place + 「大测评」 + a question (N18)
  - 「看完X，才发现…」 (N32)
- **Body**: topics only (5 of 6). Or one diary sentence that says the method is in the video (N25).
- **Topics**: 2 for a personal story (N30, N31). 5 to 10 for a review, tutorial or commentary. Optional @ of an official category account (N18).
- **Comments**: the question to viewers goes in the author's pinned comment (N18). Method questions are answered there (N25).

## Not verified

**Format**

- How the phone app counts title characters. The half-count for ASCII comes from the web publisher's code. N23's title is 22 by that rule and was published.
- How the 1,000-character body limit is counted, and whether topics and @ mentions count toward it. Two tool vendors say they do. N29 displays 1,021 characters including topic names.
- The topic cap in the phone app. The web publisher enforces 10. N21 shows 18 linked topics. Which accounts get the 3-topic limit (`isTopicLimit`) is unknown.
- The maximum video file size. The number is filled in at run time and I did not see it.
- 文字配图: character limits, card styles, and whether the cards in N1, N4, N6 and N21 were made with it.
- 长文: whether it is open to all accounts in December 2026, and its real limits. Press reports from July 2025 say 6,000 characters. The web code's default is 10,000 characters and 48 pages.
- The two-column feed of the phone app and how it crops covers. My measurements are from the web feed, which showed four columns.
- I never saw the publisher's interface. Every "official code" fact comes from reading the JavaScript it loads, and the server can override defaults in that code.
- The title and cover course at https://school.xiaohongshu.com/lesson/normal/5929f2ca1d2947949de1fdb8e62287be returned no content without a login.

**Suppression**

- How much reach a note actually loses for contact details, undeclared AI content or undeclared ads, and whether detection is automatic.
- Whether ordinary personal notes are throttled for 极限词. I found official rules only for commercial promotion.
- The two 2026 statements on AI labelling (limited distribution for undeclared content, no traffic effect from the label itself) were read through press reports, not on Xiaohongshu's own pages.

**The notes**

- All 33 notes were read on the international web domain (rednote.com) without a login. The phone app may show different counts or layouts.
- The sample is a convenience sample of notes that already did well, taken on one day from the public web feed and one web search. It cannot show what unsuccessful notes look like, so no trait here is shown to cause engagement.
- Metrics are a snapshot from 2026-12-12 and are rounded by the site above 10,000. Share counts come from the page data. The web interface does not display them.
- Whether each account is a private individual. Five are flagged as content-style accounts (N19, N27, N28, N29, N32). That is a judgment from the note and the nickname, not from the profile. N29's prose may be AI-assisted.
- Whether any note was paid or boosted. I did not check for ad labels.
- N24 is recorded from my session log because its saved page data was lost. N33 was read through a page reader, and I did not see its cover or its post year.
- Cover descriptions and cover types are my reading of the images. Video notes are described from their page data and cover images only, so nothing here describes spoken script, subtitles or editing.
- I found no secondary source that quotes recent personal notes verbatim with metrics. The 爆款 breakdowns I found (opp2.com, 人人都是产品经理) were older, brand-led or paraphrased, so none is used as a note.
- Comments are described only for N18 and N25. I did not study comment sections in general.
