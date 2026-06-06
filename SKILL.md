---
name: good-morning-card
description: Generate a formatted date block plus a matching 3:4 good-morning image from a single date input. Use when the user asks for 日期／星期／標籤／節日名稱／生活小語, a 早安圖, a daily greeting card, or says to just enter a date and generate the whole morning post.
---

# Good Morning Card

Generate the text first, then generate the image.

## Workflow

1. Run `scripts/build_morning_card.py YYYY-MM-DD`.
2. Use the JSON output to format the reply exactly as:
   - `日期：...`
   - `星期：...`
   - `標籤：...` (join with `／`)
   - `節日名稱：...`
   - `生活小語：...`
3. Read `image_quote` from the JSON output and treat it as mandatory image copy.
4. Generate one 3:4 image with `image_generate` using the script's `image_prompt` as the base prompt. Ensure the '早安' text is prominently displayed, larger than other text, and uses an elegant or artistic font. The script already provides `image_quote`, which must appear on the image as an 8-12 Traditional Chinese character short phrase with comfortable colors and artistic typography; the font size should be moderate and not too large. If any Chinese text appears in the image, it MUST be Traditional Chinese only; never allow Simplified Chinese.
5. The user-facing reply must always include the five formatted text lines first, then attach the image. Do not send image-only output unless the user explicitly asks for image only.
6. The background should use a globally famous landmark chosen at random. Add the landmark's place name in the bottom-right corner using small Traditional Chinese text. If the date falls on a national holiday or lunar festival, prefer a landmark that thematically matches the occasion. If the date falls on a Chinese solar term, force the landmark selection to use an appropriate China- or Taiwan-based scene, with China landmarks preferred and Taiwan used only as fallback.
7. Protagonists can be a single person, multiple people, or objects. Ensure the proportion of the subject within the background is appropriate and natural. Randomly vary the protagonist type daily: digital human, anime character, real person, or objects (no protagonist, just a background scene). If people are featured, randomly alternate between male and female genders. Keep greeting text minimal.

## Output quality bar

- Keep the life quote warm, natural, and shareable.
- Match the holiday or season when one exists.
- `image_quote` must be 8-12 Traditional Chinese characters and visibly present on the image.
- Landmark captions must be in Traditional Chinese and visually secondary to the main greeting.
- MUST use Traditional Chinese or English exclusively. Do not use Simplified Chinese.
- If the image contains Chinese characters, force Traditional Chinese only and prefer the exact text `早安` for the greeting.
- Do not dump raw JSON to the user.
- Do not add extra explanation unless the user asks.

## Resources

- Helper script: `scripts/build_morning_card.py`
- Coverage notes: read `references/calendar-scope.md` only if you need to check what holiday logic is built in.
