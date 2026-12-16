# Process: 1-luck-essay

## Inputs read
- skills/social-post-writer/SKILL.md, references/xiaohongshu.md, the brief.
- Not read: references/image-packages.md. SKILL.md says to read it only when the user asks for image cards or a carousel to be made; the brief asks for a note, and the cover plan is words only.
- No voice file or earlier posts by this author exist in the project, so "Learn the voice" had nothing to read. Register taken from the notes themselves: written register, full sentences, no emoji.

## Checker
`check_post.py --platform xiaohongshu --title-file title.txt --max-title 20 --body-file body.txt --max-body 1000`
Result: ok true, exit 0, title 15, body 611 (body.txt includes the topics line, since the 1,000 limit may count topics). The first run gave 614; I cut one invented word (see below) and re-ran.

## Rules followed
- Notes, not draft: kept facts, opinions and phrases ("运气和生活的开放程度有关", "给命运留点自由发挥的空间", "连许那个愿都不会", "可去可不去的约"), not the bullet order. Kept "我们" where the author used it.
- Exactly-one-post request: did steps 1-3 myself (7 angles, 3 drafts differing in angle and form, one from no template), delivered the strongest in full, others as title/cover/opening, named one other angle, questions after the package.
- Media first: one available photo, used as a no-text cover, following the 单一角度观后感 variant ("a short essay ... one quiet photo"). Offered a text-card cover as an option because the brief's photo has no subject tied to the text.
- No invented events: "某个不起眼的下午" stays generic, as in the notes; the friends' coffee is not given an outcome; the author's own practice is not claimed (written as "我的建议是", as the notes label it).
- Ends on the author's last line, no question to readers, no CTA. No headings, bold or emoji in the body. Topics after the text.
- Told the user to apply 「笔记含AI合成内容」.

## Judgment calls
- Argument lines I added (allowed by "an argument ... a draft may spell it out"): "这不是随便。"; "听起来很理性"; "如果那天先算一遍有没有用，那个下午可能就不会发生。" No new event, example or quote, but the third is a hypothetical I built from two of the author's bullets; the author should confirm it.
- Cut "越来越" from "所以我越来越觉得": it implied a change of mind over time the notes do not state. Also rejected an opening I first wrote, "一开始我以为这是随和", as an invented prior belief.
- Body is 611 by the script, below the 700-950 range the 亲历故事 template gives and inside the reference's observed 600-950 band for opinion notes. I did not pad to reach 700.
- Topic count 6: reference median 7, the essay variant used 1, 亲历故事 4-6. Chose plain keywords; left out 女性成长 because the post is not about gender even though the friends are women.
- Title register: written as something the author would say, with "朋友" as the concrete subject. No searchable proper noun exists in this material, so it breaks the "title names its subject" tendency.

## Rules unclear or conflicting
- SKILL.md says "put any remaining questions after the drafts" and "ask at most ... three per round, plus one post-level question"; the post-level example ("what they would tell a friend going next week") is trip-shaped. I adapted it to a friend who is stuck.
- The reference's template body lengths (700-950) and the skill's "size to the post"/"stop when the point lands" pull in different directions for a 611-character essay. I followed the latter.
- Cover text rule: daily-life covers carry no large text, how-to covers do; an opinion essay is neither. The essay variant (one quiet photo) and 亲历故事 (text card) templates disagree. I chose the photo and offered the card.
- Whether a photo unrelated to the text can be the only image is not addressed; the reference only says a note needs one. I kept the body silent about the photo ("A line talks about the layout or the photos ... cut it").
- "Revise once before delivering" and "check every sentence that says something happened" were done inline; the skill does not say whether to show that pass, so it is logged here only.
