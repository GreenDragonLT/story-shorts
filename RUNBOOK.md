# Daily run: 3 animated true-story Shorts → YouTube via Metricool

Each run makes **3 new videos** and schedules them in Metricool (brand/blogId **8502844**, timezone America/Los_Angeles)
for **9:00, 13:00 and 18:00 Pacific the same day**. Hard limit: about an hour per video.

## 0. Setup (every run starts from a fresh machine)
```
bash engine/setup.sh          # pip libs + Kokoro voice model from GitHub releases (~330 MB)
```

## 1. Pick 3 stories
- Read `STORIES.md`. Never repeat a story listed there.
- Each one: a surprising **true** story with a visual physical cause and effect, family-safe, English.
  Look up the facts (2-3 web searches) and keep the sources.
- Vary eras and places between the 3.

## 2. For each story: `stories/<slug>/`
Copy the structure of `stories/exploding-whale/` (the newest and cleanest example):
- `lines.txt`: ~230 words, one beat per line, using this formula:
  1. hook  2. setting  3-6. escalation  7. snap  8-9. consequences  10. "Luckily ..."  11. "Unluckily ..."
  12-13. everyday analogy explaining the physics  14. aftermath (quiet, no jokes if people died)  15. the rule it created  16. callback twist.
  Never narrate what the viewer already sees. No captions or labels in the video.
- `meta.json`: `{"title": ..., "pause_after": [0, <luckily idx>, <unluckily idx>, <sad idx if any>], "speed": 1.25}`
- Voice: `cd stories/<slug> && python3 ../../engine/tts.py am_michael 1.25`. Target 60-72 s. If longer, trim words, then raise the speed (max 1.3).
- `shots.py`: one shot function per line (see the examples). It defines `T`, `char_t`, `FLASH_AT`, `KICKS`, `RUMBLE`, `SHOTS`.
  Use the helpers in `engine/head.py`: `person()` (bean-head characters, hats cap/bowler/bonnet/top/topm/bowlerm/glasses,
  faces neutral/smile/scared/shock/bored/strain/stern/sniff, `run=`, `arms=`, `prop=`), `house()`, `street()`, `sky()`, `cloud()`,
  `layer()`, `rrect()`, `fill_ink()`. Make one reusable hero-element function per story with animatable parameters.
  Every shot creeps in (zoom +0.02-0.05/s); kicks on impacts; white flash after the hook.
- `sound.py`: `sections` (music moods: tense / light / sad / warm) and SFX calls timed to the lines
  (rumble, whoosh, pop, drip, crash, creak, knock, chirp).
- Check: `bash engine/build.sh <slug> stills` → look at `stories/<slug>/stills/sheet*.jpg` once; fix framing,
  crossed limbs, hidden props, things off-screen. One round, two at most.
- Render: `bash engine/build.sh <slug> render` → `out/<slug>.mp4` (1440x2560, -14 LUFS).
- **Slow review of every render (required, do it yourself, never skip or delegate the judgement):**
  `bash engine/review.sh <slug>` → `qa/<slug>/sheet_*.jpg` (every 0.5 s, timestamped, ~9 sheets per video).
  Read **every** sheet and write down each flaw with its timestamp. Check each shot against this list:
  1. Characters: nobody overlapping or merged with another person, nobody standing on water or in the air,
     limbs not crossed or reading as something else (arms that look like legs), faces not covered by props.
  2. Framing: no character, hero element or key prop (the "winner", the angel, the car) cut off by the frame
     edge at the start or end of a shot; zoom-ins must not crop the subject.
  3. Backgrounds: no sky or blank gaps between layers (parallax drift exposing sky under hills, ground strips
     that end mid-frame), no props or buildings popping in at the edges.
  4. Hero element reads correctly the whole time (e.g. a twisting deck must not turn into a grey blob),
     objects stay attached (car on its deck, water hitting the right target), falling things land on screen.
  5. Motion: smooth across consecutive frames, no jumps, no frozen shots, smoke/flames not flat polka dots.
  Fix every flaw in `shots.py`, re-render, re-run `review.sh` and read the sheets again.
  Repeat until a full pass finds nothing (max 3 render rounds). If a video still has a clear error after
  3 rounds, do not publish it: skip it and report what's wrong.
  In the final report list, per video, what the review caught and fixed.

## 3. Publish the files
- Commit the new `stories/<slug>/` source files to `main` and push.
- Put the 3 mp4s on the `media` branch so they have public links. Keep the branch small: make it an orphan commit
  with only today's videos and force-push it:
  ```
  git switch -f --orphan media-new && git rm -rfq --cached . ; mkdir -p videos && cp out/*.mp4 videos/
  git add -f videos/*.mp4 && git commit -m "Media for <date>" && git push -f origin media-new:media && git switch -f main && git branch -D media-new
  ```
  Link: `https://raw.githubusercontent.com/GreenDragonLT/story-shorts/media/videos/<slug>.mp4`
  (Metricool copies the file into its own storage when the post is created.)

## 4. Schedule in Metricool (createScheduledPost, blogId 8502844)
- `providers: [{"network":"youtube"}]`, `media: [<raw link>]`, `publicationDate: {dateTime, timezone:"America/Los_Angeles"}`
- `youtubeData: {"title": "<hooky title, under 70 chars> #shorts", "type":"short", "privacy":"public", "tags":[...],
  "category":"EDUCATION", "madeForKids": false, "isAiGeneratedContent": false}`
- `text`: 1-2 sentence description + `#shorts #history #truestory` + one topical tag.
- If a time slot today has already passed, use the next free slot.

## 5. Wrap up
- Add the 3 stories to `STORIES.md` (date, slug, title, one-line fact list, sources) and push `main`.
- Report: the 3 titles, scheduled times, Metricool planner links, anything that failed.
