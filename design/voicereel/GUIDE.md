# Voiced story reels: how to write one (28 Dec 2026)

**Why this format.** Study of successful Facebook Pages, 28 Dec 2026: reels under 15 seconds get about 26% fewer views than a Page's average, 16-60 seconds more. The Pages that win in our fields tell ONE human story or ask ONE human question, with a voice or a face (Salary Transparent Street, Your Rich BFF, Cricket Anari, Hindi creator pages). News and score graphics do badly even on Pages with millions of followers. Our old reels were 8-9 seconds of silent text.

A reel is a card with a `voice` object. The renderer draws the scenes, speaks the lines, times the captions to the voice and adds our royalty-free music.

```json
{"kicker":"...","headline":"...","sub":"...","theme":"...",
 "voice":{"music":"calm|uplift|focus","scenes":[
   {"art":"kitchen","title":"She makes $78,000. She has *$41* left.","say":"She makes seventy-eight thousand dollars a year.","show":"She makes $78,000 a year."},
   {"art":"receipt","label":"Her paycheck","rows":[["Rent","$1,650"],["Car","$612"]],"say":"...","show":"..."}
 ]}}
```
Keep kicker, headline, sub and theme filled as before: if the voice fails, the old text reel is made from them, so no post is missed.

## The script
- **5 to 8 scenes, 60 to 110 spoken words, 25 to 45 seconds.** One sentence or two short ones per scene, at most about 14 words: a new picture every 3 to 5 seconds. One idea in the whole reel.
- **Scene 1 is the hook**: the person, the number or the moment, at once. No greeting, no "did you know", no "in this video".
- Then tension (what is odd, unfair, nearly lost), then the turn, then what it means for the viewer. **Last scene: one honest question or one line people would send to a friend.** The follow card comes by itself; never say "follow", "comment", "like", "share", "tag".
- Talk like a person to a friend. Short words. Say numbers the way people say them.
- `say` = what the voice speaks. `show` = the caption, **with the same number of words in the same order** when you can, so the captions follow the voice exactly (write "$41" in show for "forty-one dollars" in say only when needed; then the time is shared out).
- `title` = big words at the top, max about 40 characters, `*stars*` around the key word. Needed on scene 1, useful on 1 or 2 more scenes, not on all.
- **An example person is allowed only as an example**: "Say you make sixty thousand", "Picture a nurse in Ohio". Never present an invented person, quote, message or result as real. Real people and real events: only verified facts, no invented feelings or words.
- Every fact is checked at its source, as before.

## Scenes (`art`)
Use a different mix every time; never the same first scene twice in a row on a Page. Look at the newest files of the Page for what was used.
| art | shows | extra fields |
|---|---|---|
| gully, maidan, terrace | street, open ground and roof cricket | `mood`: dawn, day, dusk, night |
| stadium, sixer, crowd | night match, the ball in the air, fans | crowd: `"flag":"india"` ONLY when India plays; without it the flags are plain |
| stumps | bowled, bails flying | `mood` |
| tvroom, radio | family at the TV, commentary on the radio | |
| scoreboard | old board with one number | `big` (max 8 letters), `label` (max 28) |
| window | the ball breaks the neighbour's window | |
| kitbag, trophy, rain | bat and pads, cup, covers on | |
| kitchen, apartment, office, house | bills at night, windows at night, desk, an American home (the money Pages only) | house: `big`, `label`, `mood` |
| phone | phone screen with one number | `big`, `label`, `tone`: good or bad |
| receipt | a list that prints itself | `label`, `rows` (max 5 pairs) |
| payday | calendar being crossed out | `label` (max 20, never the same words as the title) |
| mailbox, grocery, car | letter, cart, gas sign | grocery and car: `big`; car: `label` |
| gauge | credit score dial, 300 to 850 | `big` = score, `from` = start, `label` |
| card, jar, number | credit card, savings jar, one huge number | `big`, `label` |

`car` always shows a price sign: use it only with a verified price in `big` and what it is in `label`.
**The picture must show what the words say**: `sixer` for a six, `stumps` only when a wicket falls, `crowd` and `stadium` only for a real ground (never for a gully story), `window` only when a window breaks. The same art at most twice in a reel, with another `mood`.
Never write a brand, team logo or a real person's face into a scene; the renderer has none.

## Check before you finish
The render prints the length and the path of a picture with every scene. **Open that picture with Read**: nothing cut off, the number right, captions readable, the scene fits the words. Run the build once and wait until it ends (it takes some minutes; give the command a long time limit), never start a second one beside it. If it says VOICE REEL FAILED, read why, fix the script and render again.

## Cricket Ki Baat
- Voice: Hindi, as people speak at home. `say` in Devanagari with cricket words in Latin letters or common Hindi spelling; `show` in Roman Hinglish, same word count. Always "aap", never "tu/tum".
- What works: feelings and moments, not score cards. Gully and roof cricket memories, a player's struggle or return, one over that changed a match, a record told through the person, a sound or a smell everyone knows.
## Paycheck Truths
- One person, one paycheck, one number. "How much do you need to...", "What is left after...", "Would you take...?"
## Credit Score Truths
- One credit fear or surprise explained through a small story: a letter, a card, a denied application, a 40-point drop. Calm and kind. Never promise a score.
