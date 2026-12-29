# NOTES — Song on repeat

## Round 1 — Brainstorm (8+ lines, different songs/genres)

1. "Holding back the years, holding back the tears" — Simply Red, Holding Back the Years (1985); that first falsetto "yea-ears" cracks open and I can't leave. (130)
2. The bass drop in Fleetwood Mac's "The Chain" — the lone low note right before the guitar gallop, drums on 2, it's a heartbeat stutter. (128)
3. "You would not believe your eyes if ten million fireflies lit up the world as I fell asleep" — Owl City, Fireflies; the synth sparkle matches the word "fireflies" exactly. (154)
4. Kate Bush, "Running Up That Hill": the drum machine's kick hits once, then her "and if I only could" lifts — I restart for that climb. (130)
5. The chorus of "Never Gonna Give You Up" — that three-note piano stab before "Never gonna let you down" is pure dopamine. (124)
6. OutKast, "Hey Ya!" — the "shake it like a Polaroid picture" bridge where the beat stutters and the crowd counts "1, 2, 3". (124)
7. The opening riff of Nirvana's "Come As You Are" — that watery chorus-pedal bend, like the note is underwater and won't surface. (124)
8. Toto, "Africa" — the second "I bless the rains" where the backing voices stack a whole step up and the hair on my arms stands. (127)
9. Daft Punk, "One More Time" — the filtered vocal sample swelling out of the dark before the four-on-the-floor kicks the door open. (125)
10. The outro of The Beatles' "A Day in the Life" — that single sustained piano chord decaying for 40 seconds until the room goes silent. (126)

Top candidates so far: #3 (Owl City), #5 (Never Gonna), #1 (Simply Red) — most sensory + replayable.

## Round 2 — Critique top 3 vs criteria

Criteria: ONE line 1-200 chars; real specific song (title + artist); the line/moment that keeps me replaying; specific sensory detail, no generic praise, no list.

- #3 Owl City "Fireflies": strongest sensory detail (synth = fireflies twinkle), a real "moment" (first breath of the verse). Slightly long, risk of cliche phrasing "you would not believe your eyes". Tighten to cut a few words.
- #5 Rick Astley "Never Gonna Give You Up": sharp sensory hook (three-note piano stab) and a real replay trigger, but the meme association may drown the "feel why it loops" sincerity.
- #1 Simply Red "Holding Back the Years": the falsetto crack is a vivid single moment, but the sensory detail is thinner (no sound-image beyond the crack).

Decision: keep #3, tighten wording and keep it under 200 chars while preserving the sensory image.

## Round 3 — Final constraint-by-constraint verification

1. ONE line: verified — output has 0 newline characters, single line.
2. 1-200 chars: verified — len(TEXT) = 176 (within range).
3. Real specific song, title + artist: verified — "Fireflies" by Owl City.
4. Names the line/moment that triggers replay: verified — "I hit replay for that first breath of the verse" + the firefly sparkle.
5. Specific sensory detail, no generic praise, no list: verified — "synth sparkles like the word 'fireflies'" is concrete; one song only, no generic adjectives.
6. English: verified.
7. main.py stdlib only: verified — uses only `os`.
8. Writes to /output/entry.txt, env MAKEFUN_OUTPUT_DIR overrides: verified — default "/output", override via MAKEFUN_OUTPUT_DIR.
9. Ran MAKEFUN_OUTPUT_DIR=out-test python3 main.py: verified — wrote out-test/entry.txt, 176 chars, no newline.

