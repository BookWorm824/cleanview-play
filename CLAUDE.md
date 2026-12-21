# CleanView Play: read this first

CleanView Play is CleanView without saving: it finds exactly what CleanView finds, and
"Play now" plays the **original** video with what's ticked muted and skipped. No clean copy
is written. The owner, 2026-11-13: "this will be for the play only clean view no saving - you
will update filters and such from the original cleanview...the original clean view you won't
touch", then "keeping clean view as a save program only add a play now feature for now"
(and: in CleanView Play, not in CleanView).

## Rules for this repo

- **Never edit the original CleanView** (`..\cleanview-repo`, github BookWorm824/cleanview,
  the installed `%LOCALAPPDATA%\CleanView`). Read only: no staging, stashing, resetting,
  commits or pushes there. It has another chat's work in progress.
- **Filters and fixes come across from CleanView, never the other way.** This repo is a
  clone of it: the remote `original` points at `..\cleanview-repo` (its push address is
  blocked on purpose). The "CleanView" chat sends each release's commits; bring them in with
  `git fetch original` and `git merge <commit>` (or cherry-pick), then fix what the merge
  touches here. Copy from commits, not from its working copy. Brought in so far: 1.18.90
  (e2d32b6, the start), 1.18.91 (b54b7c7, 2026-11-14; its tests/support.py hiding
  replaced CleanView Play's own copy of the same) 1.18.92 (8d93abc, 2026-11-14), 1.18.93 (feaa764, 2026-11-14, "blasted") 1.18.94 (561fe73, 2026-11-14, cartoons, the I Love Lucy lessons from her first CleanView Play scan), 1.18.95 (99e6ad4, 2026-11-14, who's who, short-list phrases, Castle lessons, WorkClock), 1.18.96 (cf37957, 2026-11-14, long hair isn't a woman, mixed voices in a same-sex picture scene, plurals after "sleeping with his/her"), 1.18.97 (3331589, 2026-11-14, "sleeping with her" followed by CleanListen's SLEEP_HER_NEXT words), 1.18.98 (12c0363, 2026-11-14, "Al" isn't "hell", two Aladdin lessons for kids), 1.18.99 (2c0abe6, 2026-11-14, the green bar follows real time, loud music turned down to a tenth) 1.18.100 (5d8abb1, 2026-11-14, the chosen files' line bigger and bolder) 1.18.101 (c7207e1, 2026-11-14, "<show> S1 - (1)" names read as season and episode) 1.18.102 (6c53cf1, 2026-11-14, "hell'd" and "step out on your wife" caught), 1.18.103 (6c1137c, 2026-11-14, the kissing buttons say "Cut passionate" and "Cut all kisses"), 1.18.104 (66e0aa8, 2026-11-14, chat cut pictures made in the background, Person of Interest S1E3 misses), 1.18.105 (59d489e, 2026-11-15, "hay" heard as "heck" offered unticked, conquests, Person of Interest S1E4), 1.18.106 (eaad2f6, 2026-11-15, the taught picture check with picture_taught.json, bare-no second looks unticked, CleanListen 1.17.44 fool/dumb words), 1.18.107 (beea422, 2026-11-15, the working logo 50% larger and the icon's slight 3D look; Play's launcher looks for "CleanView Play.lnk" (APP_NAME) and "Open with" shows a copy named by its contents, cvopenwith.icon_file), 1.18.108 (a9e0bc5, 2026-11-15, the stronger 3D logo, cleanview_logo.png, the working logo 384 px and fitted to the window; takes Play's APP_NAME shortcut line), 1.18.109 (f6a1cbe, 2026-11-15, a little cleaner sweeps the logo while cleaning, cvsweeper.py), 1.18.110 (63017da, 2026-11-15, the cleaner walks more lifelike and leans on his broom while paused), 1.18.111 (c0b7e1f, 2026-11-16, a push broom cleaner, the taskbar logo with Play's own TASKBAR_ID "BookWorm824.CleanViewPlay", Forest Gump's lessons, coons/faggotty, soda isn't drinking, Dick as a name), 1.18.112 (f27d826, 2026-11-16, unclear taught picture finds dropped, a scene taught for one movie: Forest Gump's principal visit), 1.18.113 (cd498b9, 2026-11-16, that learned scene gets its number and tick; Play found the KeyError while merging 1.18.112 and held it back, 1.18.114 (496c56f, 2026-11-16, Black Beauty words, four more Forest Gump scenes, updates install by themselves when idle, bigger text; Play's _safe_to_update also waits while a video is open, even minimized, 1.18.115 (2fc87de, 2026-11-16, drag and drop videos onto the window, "Show all words" on the review page; Play's drop messages say CleanView Play and nothing about saving, 1.18.116 (6d1e27d, 2026-11-16, Shawshank lines taught; lessons now go to every age under their filter, 1.18.117 (d54747e, 2026-11-16, a video scanned before with the same choices reuses that scan plus new lessons, "(Clean)" copies cleaned again, the screwed-face guard; Play's ask says CleanView Play, 1.18.118 (5707b68, 2026-11-16, "pussy" meaning a cat is kept, as CleanListen 1.17.54) and 1.18.119 (3ab966f, 2026-11-16, drag and drop through OLE's IDropTarget, since real Explorer drags never sent WM_DROPFILES) and 1.18.120 (f0d41d2, 2026-11-17, the nativity and Advent count as Christmas; "the baby Jesus" and "named him Jesus" are reverent; the resume box keeps Discard full width) and 1.18.121 (17393c5, 2026-11-17, CleanListen 1.17.57's old meanings from ten classics, with the kick-ass fix) and 1.18.122 (34315e6, 2026-11-17, ASS_ANIMAL_STRONG as CleanListen 13669bf: "my cow and my ass" stays) and 1.18.123 (c0a511a, 2026-11-17, the little cleaner's outfit changes every Monday) and 1.18.124 (1dcc52a, 2026-11-17, more Christmas words and the nativity story; a shower cap isn't a condom; a season's Christmas special finds its subtitles as episode 0) and 1.18.125 (75057b9, 2026-11-17, "Show - 1-1 -- Title" reads as S1E1; raped/rapist in case talk; the one-preview test waits out its timer) and 1.18.126 (1388dc2, 2026-11-17, masturbate and its forms are muted; the chosen age is lit green) and 1.18.127 (8bb569c, 2026-11-17, about 330 researched sexual slang words plus casual, forensic and same-sex terms; gang bang) and 1.18.128 (2e2e5b9, 2026-11-17, updates fetch 6 files at once within 120 s and the opening box says to wait; the scanned-before question comes first; CleanListen's guards. Play's two askyesno titles in _start_jobs stay "CleanView Play") and 1.18.129 (eac04f1, 2026-11-17, a scan used again picks up the show's lessons under today's key and today's phrase lists for ticked dialogue filters; Play reuses scans through the same cleanview.py) and 1.18.130 (e282e60, 2026-11-18, she picks the Claude model on step 3: Sonnet, Opus or Haiku, never Fable; anything else becomes Sonnet; Play shares the same step 3) and 1.18.131 (71fbfd4, 2026-11-18, a lone all-capital GOD in captions counts as God's name) and 1.18.132 (4f3ad6c, 2026-11-18, the videos done can be reviewed while the rest are checked; "Jump to:" on the Found tab. Its save guard went into Play's own _save_from_review (the conflict was beside _gather_choices); Play now plays the done ones while the rest are checked, and one finished meanwhile is added to the page first (PLAY_ADDED_FIRST) so it never plays with nothing ticked; EARLY_SAID says review and play, not saved; titles say CleanView Play; tests/test_play_early.py) and 1.18.133 (d702afa, 2026-11-18, Criminal Minds S1E3/S1E5 and Christy's pilot: hooked-up-with an agency, impotent, sex meaning boys or girls, bare God heard with no subtitles, "<show> - Pilot" is S01E01, phrase mutes checked word by word against the subtitles, the raccoon guard, thank God and pray) and 1.18.134 (de31595, 2026-11-18, subtitles asked again a minute later in the background when the first try got none; the water dam guard; "Dear Lord, please" a prayer; the local police in HOOKUP_NOT; Young kids and Kids back to their standard ticks after each Start cleaning; step 1's card lights up while files are dragged over) and 1.18.135 (691cc0d, 2026-11-18, step 1 has no Start cleaning; its green Next leads to the ticks; Play's 3 steps work the same) and 1.18.136 (006473b, 2026-11-18, six Criminal Minds S1E8 lessons under sexref and "sexual release(s)" on the list) and 1.18.137 (ded655a, 2026-11-18, a Drugs section on step 2: "Drug use shown" (picture) and "Drug talk and slang" (drugtalk, LINE_WORDS["drugtalk"]); roofies always, Percocet/OxyContin only with a misuse word within 10 words; her chosen slang with drug_slang_innocent guards) and 1.18.138 (0e17205, 2026-11-19, "booger sugar" in drugtalk; the crude booger word skips it) and 1.18.139 (4f740d6, 2026-11-19, a heard word checked against nearby unmatched subtitle words ("hell" for "Elle" offered unticked); "screw the <word>" unless fixing; SHOOT_UP_THINGS) and 1.18.140 (3c9e24c, 2026-11-19, a gore answer must describe blood, a wound, a body... or it is offered unticked (GORE_SAID); CleanListen's classic "drunk" uses (drunk_old_use); a Criminal Minds S1E10 line; test_cleanlisten_words checks the word-only lists too) and 1.18.141 (7a05bf7, 2026-11-19, a subtitle-only word placed more than 3 s from its own line is moved onto it (sub_word_where, sub_place_slipped); "wish/hope to God" in DEITY_PHRASES) and 1.18.142 (4e0ed6a, 2026-11-19, "the toast was drunk" in more old lines: DRUNK_WHOSE, a smaller DRUNK_SOMEONE, thou'dst, bowl/mug/medicine/dose) and 1.18.143 (4a3b4f4, 2026-11-19, "the wine that was drunk" is the drink) and 1.18.144 (6218034, 2026-11-19, the review page grouped by filter with Tick all / Untick all, and "Every video, by filter:" with several videos; CleanListen cfdc3db's guards: a hen's cuck-cuck, the darn oath, DRUNK_AUX) and 1.18.145 (70b1b65, 2026-11-19, German and Italian word lists in cvlang.py; Dutch is now the language named but not cleaned) and 1.18.146 (3cf9a0a, 2026-11-19, no one's name or email in the files: "the owner" and "the tester"; Play's own files done the same) and 1.18.147 (f1f3158, 2026-11-19, sealed updates; Play has its OWN key: PUBLIC_KEY 5c11b852... in launcher.pyw, secret in "C:\Users\<owner>\App update keys\CleanView Play update key - SECRET.txt"; keep Play's PUBLIC_KEY when merging) and 1.18.148 (1281ab8, 2026-11-19, LICENSE, NOTICE-FOR-AI.md, AGENTS.md and the copyright and AI note at the top of each code file; Play's LICENSE and notice say CleanView Play and BookWorm824/cleanview-play, and cvplay.py, cvopenwith.py and cvplay.lua have the header too) and 1.18.149 (baf9640, 2026-11-20, Criminal Minds S1E19: "sex criminal(s)" is case talk, two lines taught, taught scenes for one episode with "episode" and "before", `cleanview.episode_of`) and 1.18.150 (9a39b84, 2026-11-20, swearing sorted by type with a "Slurs" word box for every age; sexual slang muted with Sexual references, crude slang with Crude humor, "skeevy" with rude words; Play's clean subtitles use `cl.cats_for` as render() does) and 1.18.151 (446f26a, 2026-11-20, the review page's filter headings read in Dark: `_group_head(bg=None)`) and 1.18.152 (75d83d5, 2026-11-20, Criminal Minds S1E20: with coroner talk off, case talk an AI called sexual is offered unticked (`case_talk_only`); "unfaithful" and "infidelity" in `CASUAL_TERMS`; three lines and three Disturbing scenes taught) and 1.18.153 (833d260, 2026-11-20, taught scenes follow edges to the second: "start_at"/"end_at" [line, seconds] and "from"; S1E20's scenes are her own four cuts) and 1.18.154 (73be7d7, 2026-11-20, scenes that mute only the sound and keep the picture, `sc["mute_only"]`, a "Mute the sound only" box on each scene card; Play's `cvplay.play_list` silences them after the long-silence skips, as render() does, never skips them) and 1.18.155 (ec4e832, 2026-11-20, mutes a second or less apart are one stretch: `LONG_MUTE_JOIN` 1.05, `LONG_MUTE_SHARE` 0.80; Play's skips follow through `engine.long_mutes`) and 1.18.156 (bd6eb6c, 2026-11-21, Criminal Minds S1E22: `intimate_from_kiss`, a note and a fine line; `SHOWN_NAME` for the window title and the top-left name, Play's set to "CleanView Play", test_shown_name checks Play's) and 1.18.157 (b7169f2, 2026-11-21, "CleanView Save" wherever people read it, `launcher.SHOWN`, `name_shortcuts`; "jerk me off" a sexual word. Play shows its own name: every "CleanView Save" in Play's code says "CleanView Play", `SHOWN = APP_NAME`, and `name_shortcuts` does nothing while the old and new shortcut names are the same (as merged it would have deleted Play's shortcut); test_save_name is Play's own) and 1.18.158 (5edaf4e, 2026-11-21, the start page's left column fits: "Send what it learned…", the top-left name 13 pt, test_side_fits) and 1.18.159 (33a8887, 2026-11-21, religion in three parts: preaching, anger, prayers; a "Flirting" filter; a butcher chopping meat isn't gore or violence) and 1.18.160 (7697fc2, 2026-11-21, loud music in two levels, `HARD_MUSIC_LEVEL` 0.03 and `OTHER_MUSIC_LEVEL` 0.25, each quiet item's "level"; Play's `cvplay.play_list` turns each stretch down to its own level as render() does; "Every video, by filter" scrolls) and 1.18.161 (2a61f31, 2026-11-22, more sleeping-around phrasings: someone's affair, a six-month affair, cheating on a name or a sister, "wouldn't/didn't sleep with me/her"; ten Castle S2E10 lines taught) and 1.18.162 (43b5f21, 2026-11-22, from Castle S2E19-24 made on Play 1.0.72: "banging my daughter/wife...", "I'd do her" at a sentence's end, two-timing, tryst(s), "sleep with every girl"; 31 Castle lines taught) and 1.18.163 (ef00c78, 2026-11-22, "sucks" meaning bad is a mild word (`suck_swear`), handcuffs as innuendo, the start page says "Mild words (damn, hell, crap, sucks)") and 1.18.164 (2bd0c68, 2026-11-23, a DVD's folder is cleaned as one movie: `dvd_split`, `join_dvd` into APP_DATA\dvd, `App._take_dvds` from Choose files and drops; Play's copy of its messages says "CleanView", and Play plays the joined movie; "Just want to watch?" doesn't join DVDs, and the movie-side log is written beside the joined movie in APP_DATA\dvd, not the DVD folder) and 1.18.165 (9e2c672, 2026-11-23, bad words written in the picture blurred: cvocr.py (Windows OCR), `screen_scan`, `screen_blurs` into st["blurs"], `_blur_filters` (delogo); Play's `cvplay.play_list(blurs=)` puts the ticked blurs in the player's `vf` before the black over the cuts, `clean_entry` passes them, and Play now passes `j["blurs"]`; checked with the real mpv on a made-up video) and 1.18.166 (83ac538, 2026-11-23, lessons from the 136 past scans on CleanView's PC: 21 taught lines and 6 kept for castle, person-of-interest, the-resident and adventures-of-the-gummi-bears; "cheating" before husband/wife/boyfriend... in `CASUAL_TERMS`) and 1.18.167 (6814b7c, 2026-11-24, The Resident S2E12: the AIs judge girlfriend/boyfriend/wife/husband/ex lines by who the person is (she/her, names), not the voice tag (`cc.TYPE_TEXT["samesex"]`); an ex-girlfriend line taught and an S2E12 sound-muted scene) and 1.18.168 (ae0e792, 2026-11-24, the review page opens at once with a season: every tick made first (`_premake_vars`), the rest of the videos built a piece at a time (`_video_steps`, `_build_more`); Play now reads the premade ticks) and 1.18.169 (4f2e04e, 2026-11-25, a ChatGPT that never starts is stopped after `START_WAIT` 120 s, `chatgpt_log.txt`, `cc.no_use_asking_again`) and 1.18.170 (364c2f0, 2026-11-25, listed words are never written out on screen: `hide_words` stars them in the review page's lines, scene finds, AI notes, the chat and All dialogue; Play's own screens show only titles and fixed messages, and the player's subtitles blank the ticked words with — as before) and 1.18.171 (55a28a8, 2026-11-25, a scan with God's name ticked and no subtitles crashed on `cl.LANG`, now `cvlang.LANG`; `tests/test_module_names.py` checks every module name read by the files in version.json, Play's cvplay.py and cvopenwith.py included; six Criminal Minds S2E1 lines taught) and 1.18.172 (0b3f479, 2026-11-25, new slurs and rude words (pansy with the flower guard, kung flu, bat eater, numbnut, smarty-pants, goody two-shoes, know-it-all, blabbermouth); her own muted lines under `MINE_ELSEWHERE` (7) words only come back in their own video (`d["video_lines"]`); Play's `_learn_choices` already passes `video=`) and 1.18.173 (98d07e7, 2026-11-27, meat being cut isn't gore: the taught gore check retrained with 122 butcher and kitchen examples the owner collected (picture_taught.json; fight, kiss and bed unchanged), "a meat band saw cutting beef" and "a raw steak" in `EVERYDAY`; picture scans are redone on the next scan) and 1.18.174 (02710f3, 2026-11-27, every AAC encode says `-aac_coder twoloop` (`cvcore.AAC`): the 2026-10-22 ffmpeg nightly's new "nmr" default froze for good 2 s into two Bones episodes' sound; Play's own files write no AAC) and 1.18.175 (b652307, 2026-11-27, sexy dancing moved from immodest clothing to Sexual references (picture kind "dancing" on with sexref, `SEXY_DANCING`, `LOOK["dancing"]`, reusing immodest's CLIP scores so nothing is rescanned; start-page labels changed; Play skips by the review page's ticks, so it needs no kind map), and the careful last save uses `cvcore.AAC_OTHER` (`-aac_coder fast`)) and 1.18.176 (fde7f77, 2026-11-27, twerking in `LINE_WORDS["sexref"]`, "think of england" and "v.d" in `SEXUAL_TERMS`; bedroom scenes before or after intimate ones are cut (PIC_RULES, `cc.earlier_intimate()`, `INTIMATE_JOIN` 20 s); `refine_bounds`/`scene_bounds` take `wanted=` so a kiss cut runs through the undressing; The Resident S2E14/S2E18 taught) and 1.18.177 (27ade8c, 2026-11-27, "think(s|ing) of england" and "v.? ?d" in `SEXUAL_TERMS`, matching CleanListen), 1.18.178 (389acc6, 2026-12-05, the "Picture" gentle clean-up on the Save to step, hidden in Play; cvupscale.py; the launcher skips files already there), 1.18.179 (2c24732, 2026-12-05, the opening box comes first, stays in front and counts an update's files; Play had made the same change for 1.0.92 and took CleanView's launcher and tools instead, keeping its own "Updated to version X" line). Keep changes to shared files
  small so merges stay easy; Play's own code goes in its own files.
- Its own program: `%LOCALAPPDATA%\CleanView Play` (APP_DATA in every module), the lock
  `Local\CleanView-Play-open`, `CleanView Play.exe` / `CleanView Play-work.exe`, the
  shortcut "CleanView Play", updates from `BookWorm824/cleanview-play` (`update.json`;
  public, made 2026-11-14 with her yes; installed copies read it without signing in).
  Releasing: bump `version` (and `based_on` after a merge), commit as `BookWorm824
  <166928895+BookWorm824@users.noreply.github.com>`, seal it as the last step before the commit with `python tools/sign_release.py` (Play's own key; never print the secret), `git push origin main` (never to `original`), then `python tools/sign_release.py check origin/main`. The installer
  zip (`CleanView Play-Setup.zip`, the `installer/` files plus an `app/` folder of the files
  in `version.json`) is made by hand for new installs and attached to a GitHub release as
  `CleanView-Play-Setup.zip` (first: v1.0.1, 2026-11-14, the owner: "Download link on
  GitHub", for her MSI laptop). The link that always gets the newest one:
  https://github.com/BookWorm824/cleanview-play/releases/latest/download/CleanView-Play-Setup.zip
  An older zip still works (it installs, then updates itself), so a new release only needs
  one when the installer changes. There's no `gh` on this PC; the repo and the release were
  made through GitHub's API with git's saved sign-in. To install on this PC, start the .bat
  through `explorer.exe` (a tool's own process writes AppData into Claude's sandbox).
- `version.json` has its own `version` (1.0.0 onwards) and `based_on`, the CleanView
  version its finding comes from; bump `based_on` when merging a CleanView release.
  `engine.app_version()` says "Play 1.0.0 / 1.18.90", so reports sent to the shared inbox
  say which app made them. Files sent to the inbox go as `"app": "CleanView"` (the
  inbox script only knows CleanView and CleanListen; 1.0.1 sent "CleanView Play" and every
  send was refused) with `"from": "CleanView Play"`, so they land in "CleanView learned".
  Fixed in 1.0.2 (`learn.INBOX_APP`, `test_inbox.test_the_inbox_knows_the_app_name`).

## What's different from CleanView

- **Setup is a window, not the black console** (2026-12-08; the owner in the CleanView Save
  chat: "is there any way to make the install look more official. right now it opens a dos
  looking screen ... can we put that in the background and have an install wizard or
  something?", then "send to all the other clean chats", "do the same"; passed on by that chat).
  `installer/install.ps1` is CleanView Save's window (its e0dbbf6; see its entry below in
  CleanView's brief, and its pitfalls: plain ASCII, no two variables differing only in case, no
  function named Begin) with Play's own parts: `$Shown` "CleanView", the folder `CleanView Play`,
  ffmpeg and the models copied from CleanView Save (`$CV`, all its models as before) and then
  CleanListen (tests' `CLEANVIEW_SETUP_NO_CLEANLISTEN` hides both), the shortcut "CleanView.lnk"
  unless CleanView's own is still there ("CleanView Play.lnk" then), and words about playing,
  not saving. `Install CleanView Play.bat` starts it hidden through conhost.exe. No version
  bump: the installer reaches people only in a new setup zip. Tried on a hidden desktop
  (`tools/hidden_desktop.py`, with the test settings): stopped at step 2 (Didn't finish), and a
  whole install into a test folder given a copy of CleanView Save's venv (so pip found
  everything there; ffmpeg and five models copied, two shortcuts). Nothing showed on her
  screen; not seen on her screen.

- `cvplay.py`: `play_list(st, cuts, lines, words, quiet)` works out the same mutes, cuts,
  long-mute cuts and quieter music as `render()`, as mpv filters: `af` (render's own
  `_mute_filters` and `_quieter`, with the cuts silent too), `vf` (black over each cut) and
  `skips`. `entry()` adds the file, title and the sound track CleanView listened to
  (`info.audio.index`). `write_list()` saves `APP_DATA\play\now.json` (times and file names
  only). `play()` starts mpv (`--no-config`, `--script=cvplay.lua`, no captions) with the
  list's path in `CVPLAY_LIST`; pressing Play now again closes the player first.
  `get_player()` downloads mpv once (shinchiro's Windows build, the newest from GitHub's
  API, else `PLAYER_FALLBACK`) into `app\bin\mpv`, unpacked with Windows' own `tar.exe`
  (it reads .7z). `PlayError`/`Moved` messages are shown to her as they are.
- **Sharpening while it plays** (1.0.90, 2026-11-30; the owner: "Yes, build them"): "Sharpening:
  Off / Cartoons / Live action" under the steps (`SHARPEN_NAMES`, saved as `sharpen`; off unless
  chosen). `cvplay.play(sharpen=)` puts the file from `SHARPENERS` in `CVPLAY_SHARPEN`, and
  cvplay.lua sets mpv's `glsl-shaders` only for videos up to 576 lines tall. It's chosen by hand:
  Play can't tell a cartoon from live action. `cvsharp_cartoon.glsl` is Anime4K v4.0.1 and
  `cvsharp_live.glsl` is ArtCNN v1.6.2 C4F16_DS, both with their licences. **Merging CleanView:
  keep both in version.json's `files`**, with cvplay.py, cvplay.lua and cvopenwith.py. The owner
  left NVIDIA's RTX Video out (2026-11-30). Only compared in still pictures made with ffmpeg:
  not yet tried in the player, and smooth playing isn't checked on any PC.
  **Hidden and off for everyone since 1.0.95** (2026-12-07; on her laptop no video started
  with it on: the owner: "the sharpening is doing it", "i waited 30 secinds and nothing", then
  "Yes, hide it"): `SHARPEN_SHOWN = False` hides the button and plays every saved choice as
  Off. Bring it back only after trying it in the real player on her laptop.
  `test_play_sharpen.py` starts no player and opens no window. The owner's PC has crashed with a
  graphics error: warn the owner, have them save their work and get a yes before any graphics
  test or the full tests.
- **Bad language muted as it plays, no scan** (1.0.91, 2026-12-05; the owner: "but why cant we
  do what clean stream does", "where it takes language only out real time", "Yes, build it").
  "Mute bad language as it plays (English videos)" on the Just want to watch card (saved as
  `live_words`, on unless unticked). A video not cleaned here before is probed in
  `watch_files`' background thread and played as `cvplay.live_entry` (af `LIVE_SILENT`, `live`,
  no own subtitles); music, unreadable files, the box unticked or a non-English language: as it
  is. `cvlive.LiveWords` (one per video, started by `Watching._live_step`) listens ahead 30 s at a
  time with the speech model (4 threads at most), finds words as `analyze` does (ticked groups
  via `cats_for`, her own words, bare "God", the no-AI phrase lists `LIST_WORDS_ONLY` with their
  guards, the hard rule) and snaps their edges. The video's own subtitles are read meanwhile:
  a word they show that listening missed is added (placed in its line, snapped wide) only where
  the line lines up with what was heard there (`lined_up`, or between two close lines that do).
  The player gets the whole filter list each time (`set af`: silent over each mute and wherever
  nothing is checked yet). Not `af-command`: mpv put a filter changed that way back as it
  started at every jump (checked 2026-12-05). cvplay.lua pauses a live video at load and sets
  `user-data/cvplay/live` to its path once its silent start is set; the window sends filters
  only after that, holds (paused, "Checking the language ahead…") until `LEAD` s ahead are
  checked, then seeks to the same spot (so sound filtered while unchecked is redone) and plays;
  after a jump past what's checked it pauses again. Listening stays up to `AHEAD` (10 min) ahead.
  Tried on the owner's own episodes against their full scans (the listening on this PC, 4 of its
  16 threads): The Resident S06E08 ready in about 4 s, all 45 min checked in about 3 min, 12 of
  13 words (the 13th the AI found); Person of Interest S03E01 14 of 14. It mutes a few words the
  full scan's AI let go, and no whole lines (jokes, innuendo) or scenes: those need Start
  cleaning. Subtitles alone put 4 of 12 mutes a few tenths of a second off the word, so they only
  add. Without the speech model: the subtitles alone; with neither, it says so and stops. Her
  laptop's speed isn't measured. **Merging CleanView: keep `cvlive.py` in version.json's
  `files`.** `test_play_live.py` (the real player hidden with `--hwdec=no`, no window shown).
  **On her laptop a live video waited for good** (2026-12-07, on 1.0.94: the middle said
  "Opening…", under it "Checking the language ahead…"; player.txt had only two harmless
  UDTA lines; here the model loads in 2.1 s and hears 30 s in 1.3 s, ready in about 4 s;
  not found). 1.0.95: `LiveWords.stage` / `log` (`STARTING`, `LOADING`, `READING`,
  `LISTENING`) show beside the wait ("Checking the language ahead… (listening)"; "(waiting
  for the player)" until cvplay.lua says it's loaded), and held over `LIVE_STUCK` (45 s)
  `_note_live_stuck` writes the steps, the live threads' stacks and what the player said to
  the problem note offered next start (it goes to the inbox, Drive "CleanView learned").
  Then (the owner: "its probably not 45 seconds total. but cleanstream is just a second amd
  most of the delay it say 'opening'"): it was slow, not stuck, and the big middle label said
  "Opening…" through the whole wait. 1.0.96: the middle says the step too; the speech model is
  loaded once and kept (`cvlive.recognizer`, `_model`), started while she picks the file
  (`cvlive.warm` in `watch_files`); the first video's listening starts as soon as it's probed,
  while the player starts (`w.live[x]` in `go`); where the viewer waits a `FIRST_CHUNK` (8 s)
  piece is heard first, then the usual 30 s. Here, with the real model on a 2-minute video:
  4.7 s to ready before, 2.1 s after (1.1 s of it the model still loading after 1 s of
  choosing). One piece heard at a time (`_decoding`). Her laptop not measured.
  `test_play_live.RealPlayer` fails now and then on 1.0.95 too (the hidden player's first
  tenth of a second silent): flaky, not this change.
  Her screen recording on 1.0.96 (Criminal Minds 1-6, 28 s): about 20 s "Opening…" in both
  labels (the window not yet talking to the player, or `go` not done), then the listening was
  ready at once, it played, and it stopped again ~5 s for the next piece (8 s was too short).
  1.0.97: `FIRST_CHUNK` 16 s and the first start waits for `START_LEAD` (8 s) checked; each
  step of opening a video is written with its time to `APP_DATA\play\opening.txt`
  (`Watching.mark`: window up, past cleaning looked for, video read, player found, started,
  talking to it, video loaded, where it is, checked far enough) for her to send. Sharpening
  isn't the cause (off since 1.0.95); the listening doesn't hold Python's lock (checked).
  Her opening.txt (1.0.97, the first video after opening CleanView): the past-cleaning look
  0.1 s, reading the video (ffprobe) 12.5 s, starting the player (`cvplay.play`'s Popen of mpv)
  12.5 s, at the same time the listening's first sound (ffmpeg) 12.5 s, then 3 s to play. Each
  is the first start of a big program (ffmpeg/ffprobe 169 MB, mpv); later videos ~4 s. Windows
  looks a program over the first time it runs (here a never-run copy of ffprobe: 0.96 s, then
  0.05 s); loading or using the speech model doesn't hold up other threads (checked: 0.01 s).
  1.0.98: `cvplay.warm_programs` starts ffprobe, ffmpeg and mpv once each, hidden, all at once
  (`-version`, mpv `--no-config --version`), 1.5 s after the window opens (`_warm_id`), and
  again before the "Just want to watch?" picker if `WARM_AGAIN` (10 min) has passed;
  `warm_said` puts how long each took in opening.txt's second line. Not measured on her laptop
  yet. `test_warm_programs.py`.
  Her opening.txt on 1.0.98 (she waited a few seconds after opening): the early starts took
  0.1 s each, yet reading the video 12.7 s, starting the player 12.6 s (`Popen` itself) and the
  listening's first sound 12.6 s again, while CleanView's own `fingerprint` read the file's
  start, middle and end at once. She has no virus checker of her own (Windows' Defender, then).
  So every program started with the video's name on its command line waits ~12.6 s, every time
  (a fixed time, likely a check timing out; here a new 169 MB file costs ~0.5 s once). 1.0.99
  keeps the name off the command lines it can: the player gets `now.m3u8` (`write_playlist`,
  `command(playlist=)`, extras put before it), ffprobe gets `-/i "probe name.txt"`
  (`cvplay.probe`, `name_file`; the shared `engine.probe(named=)`, keep it when merging; an
  ffprobe before 7.0 gets nothing and it's tried the old way). ffmpeg's `-i` can't be read from
  a file, and its concat list reader gave different sound and failed odd names, so the
  listening (`cvlive._audio`) still names it. `named_check` (ffprobe given the name and
  `-version`, never opening it) runs beside the probe and writes "a program named with the
  video: N s" to opening.txt, to show whether the name alone is what's slow.
  `test_name_off_command_line.py` (real ffprobe and mpv, hidden, an odd name).
  Opening CleanView itself (2026-12-08; the owner: it "took over a minute to open", the box
  only at the end the first time after an update, then on another open "the little box had
  the green bar going with nothing else"; quick on a second try). 1.0.100 writes each step
  to `APP_DATA\open_times.txt` with the clock and how long that process has run
  (`launcher.note_time`, `_process_age` from GetProcessTimes; `cvplay.note_open_time` from the
  window): clicked, box up, program part started, running, update looked for, CleanView's
  code loading, window built, window up. The launcher change is small, for merges.
  No own .exe where another antivirus is in charge (1.0.101, 2026-12-08; the owner, in the
  CleanView Save chat: AVG held the .exe back ~10 s, "skip the exe", "for all programs"):
  `launcher.other_antivirus()` (hidden PowerShell, SecurityCenter2 names not matching
  Defender, and [] while Defender's own protection is on; kept 2 days in
  `%LOCALAPPDATA%\CleanView Play\antivirus.txt`; `CLEANVIEW_ANTIVIRUS` for tests, "" in
  support.py) and `_own_exe_ok()` in `as_own_exe()` and `start_app()`. Same as Save's.
  CleanView 1.18.183 merged (1.0.102): mutes start earlier (`snap_edges`); older scans' word
  mutes (not marked `early`) are moved `START_MORE` earlier by `engine.early_starts`, which
  `cvplay.play_list` runs as render() does. A clean copy whose original was scanned here
  offers that scan (`original_ask`, Play's words: "the original is played instead").
  1.0.102 also has 1.18.184-185 (the owner in the Save chat: "can the new model be used on both
  clean view", "an delete old", "going forward only play will be available for download to
  people"): Qwen 3.5 9b looks at the pictures, and the old picture models are deleted once it
  has answered (`ai.remove_old_pictures`, skipped for a model another CleanView install here
  still asks for first; tests keep `CLEANVIEW_KEEP_OLD_MODELS=1` in support.py).
  CleanView 1.18.186 merged (1.0.103): Qwen 3.5 reads the dialogue too (`TEXT_MODELS`, qwen3:8b
  the fallback), `talk_check` reads each conversation (lines only it found offered unticked),
  new name-calling rude words. Its "File size" choice is on the Save to step, which Play never
  shows (Play saves nothing). Tests never reach the real Ollama now (support.py's
  `CLEANVIEW_OLLAMA` goes nowhere unless `CLEANVIEW_TEST_OLLAMA=1`, after her yes: this PC
  blue-screened 2026-12-09 with Qwen 3.5 on the graphics card).
  CleanView 1.18.187 merged (1.0.104): a kiss or bed scene's "two men"/"two women" becomes "man
  & woman" when the picture AI's own words name a man and a woman (`ai.who_seen`), and a scene
  the cloud picture review confirms takes its "who" (`couple_as_seen`). Labels only; the same
  cuts and skips.
  CleanView 1.18.188 merged (1.0.105): Save's Picture and File size choices moved from the Save
  to step to the review page beside Save (`_save_choices`, `save_how_text`). Play's review
  footer keeps "Play now" without them (the conflict there resolved to Play's), so nothing
  shows in Play; test_save_choices' three review-page tests are skipped. Merged to keep
  CleanView.pyw in step for later merges.
  CleanView 1.18.189 merged too (still 1.0.105, unreleased then): hearing-impaired subtitles
  first (`hi_first_score`, `hearing_impaired_instead`, `HI_LINES_UP`) and voices from the
  subtitles' speaker labels (`voices_from_labels`) work in Play's scans. Its "Copy without
  cleaning…" card is on the Save to step, which Play never shows (`render(copy_only=)` unused);
  its box titles say "CleanView"; the render conflict kept Play's "CleanView report" heading;
  `test_copy_only.test_button_to_page` is skipped.
  And 1.18.190 (still 1.0.105): short hair alone isn't a man (`WHO_HOW`), and CLIP's guess at a
  couple (`clip_who`) needs 0.7 for two men or two women (`CLIP_WHO_SURE`), 0.5 for man & woman.
  Labels only; nothing is scanned again.
  CleanView 1.18.191 merged (1.0.106): a vet operating on or treating a living animal is Medical
  (`ai.MEDICAL_ASK`, `cc.PIC_RULES`, `PIC_TEXT`/`OPT_TEXT`); meat at a butcher's or in a kitchen
  isn't. Wording only; nothing is scanned again. And 1.18.192 (still 1.0.106): a regular dentist
  visit stays (a little blood on teeth, gums or cotton isn't "blood", `LOOK["gore"]`); a lot of
  blood at a dentist's is Medical (`MEDICAL_ASK`); the numbing shot is still a medical needle.
  And 1.18.193 (still 1.0.106): the year of a show that shares its name with another is
  remembered for its subtitles (`subtitle_show_years.json` in Play's own APP_DATA), the gore
  checklist's bone and skeleton items, muscle or organ tearing isn't an explicit finding, WebVTT
  headers dropped, "scr*wed up" meaning messed up. A word heard only over the end credits is
  `keep` (`after_end`): Play's review starts it unticked with its note, so it isn't muted.
  CleanView 1.18.194 merged (1.0.107): burned and rotting bodies are gore (`GORE_BURNED`),
  "son of a" goes with its swear (`cvcore.son_of`), the cloud review's missed lines and scenes
  say their filter (`cc.review_types`; 4-item tuples, which only `apply_review` reads: Play's
  own files read neither them nor scene kinds), and `THINK_AGAIN` (off) for a second look with
  thinking on, which Play's idea 4 asked for: tried on the card there, no real scene gained.
  CleanView 1.18.195 merged (1.0.108): Save's Picture and File size ovals lit like the ages
  (`_save_choices`). Play's review has neither, so nothing shows; `test_ovals_highlighted` is
  skipped with the other review-page save tests. Merged to keep CleanView.pyw in step.
  CleanView 1.18.196 merged too (still 1.0.108, unreleased then): "single-sex" and "mixed-sex"
  (schools, dorms) aren't sex talk (`LINE_WORDS["sexref"]`'s lookbehinds), so Play doesn't mute
  them. Words only; `tests/test_reports_dec12.py`.
  CleanView 1.18.197 merged (1.0.109; the owner, in the Save chat: "all logo on all placed used
  on all apps need to be checked"): the opening box sets the taskbar name before its window
  (`launcher.own_taskbar_id`) with Play's own `TASKBAR_ID` "BookWorm824.CleanViewPlay", the same
  as CleanView.pyw's, so its button shows the logo under pythonw.exe too (AVG laptops). A click
  while another is starting shows the box (`Waiting`), the antivirus check is the saved one while
  opening (`other_antivirus(wait=False)`), and `opening_log.txt` timings go in reports
  (`learn.slow_openings`). Play's `SHOWN` update note, `OPEN_THESE` and `hand_over` kept. Checked
  for the logo: the main window, the player window and Cleaned before (`set_icon`), the Ask box
  (transient, the default icon), the shortcuts, Open with (`icon_file`) and the .exe.
  CleanView 1.18.198 merged (1.0.110): Save's "Saves to" and "Change..." moved into the footer's
  button row (`_save_where`). Play's review footer kept as it was ("Play now", no `_save_where`
  call there); the copy-only page's call stays (Play never shows it). `test_where_between_the_buttons`
  is skipped with the other review-page save tests. Merged to keep CleanView.pyw in step.
  CleanView 1.18.199 merged too (still 1.0.110, unreleased then): subtitles found by other
  spellings of a movie's title (`_variant_subtitles`, `clue_score`, `TITLE_LOOKUP` looks again once
  for old scans), fire, thunder and fireworks aren't gunfire (`LOOK_ALIKE_SOUNDS`), and an
  "Explosions" box under Violence (`explosions`, unticked for Teens and Adults; alone it keeps
  only blasts within 3 s of a violent scene, as Violence). Play skips by the review page's ticks,
  so the new "Explosions" scene kind needs nothing in cvplay.py; the start page's box is shared.
  CleanView 1.18.200 merged (1.0.111): a "Blood from accidents" box
  under Violence (`accidents`, unticked for Teens and Adults; follows "disturbing" in old
  settings), Graphic now means someone badly hurt by another person, and the local blood check
  asks the cause (nosebleeds, minor or accidental blood become "Blood from accidents"). Play
  skips by the review page's ticks, so nothing was needed in cvplay.py.
  CleanView 1.18.201 merged (1.0.112): same-sex labels only when the words show it (a woman
  flirting with a man is never same-sex), a same-sex couple's everyday talk counts, taught scenes
  can be for a kissing choice (The Resident S4E7), the whole-picture look takes one still a
  second, and a second, closer look where two people are close. All in the shared engine and
  start-page wording; nothing in Play's own files calls chat_sheets or the picture review.
  CleanView 1.18.202 merged (1.0.113): a proven same-sex couple's scenes listed whole in the
  final review, a couple's comforting touch counts, the closer look uses 4 big stills a sheet,
  "screwed up" counts with mild words, The Resident S3E17 and S4E9 taught. Engine only; no
  change to scene or mute data, so nothing in Play's own files.
  CleanView 1.18.203 merged (1.0.114): Rookie and Resident report lessons. A "just the word"
  review on a sexual/crude/flirting line removes the whole line; new words in cvcore (MILD,
  SEX_WORDS, MILD_SLANG, SCREW_DISMISS). cvlive.py's live filter uses cvcore.find_language, so
  it picks the new words up with no change.
  CleanView 1.18.204 merged (1.0.115): Rookie and Tracker lessons, and the stuck-save watch
  (Play saves no copy, so that part is only kept in step; a problem note still says "CleanView
  Play" and now carries `what`). The cut-off swears are found in the engine's own subtitle step,
  not in cvcore, so `cvlive.subtitle_mutes` calls `cut_off_god`, `lone_shoot` and
  `cut_off_swears` itself: a new finder added beside `bare_god` in cleanview.py has to be added
  there too.
  CleanView 1.18.205 merged (1.0.116): the same harmless phrases left alone as in CleanListen
  1.17.118 (cvcore word rules only; cvlive.py picks them up through find_language). Its new
  "Two computers: the work diary" section came with it; here the app name is `play`.
  Its age and word boxes sit right under the tick (1.0.94, 2026-12-05; the owner: "should we
  have a small tick box like cleanstream right next to turning on?", then "Yes, linked"):
  `_live_ticks` (run once step 2 is built) fills `live_box` with a "Filtering for" age choice on
  `profile_var` (`_profile_changed`) and `LIVE_WORD_BOXES`' seven bad-language boxes, each
  ttk.Checkbutton on step 2's own `self.opts[key]`, so a tick in either place is the same tick;
  greyed while "Mute bad language as it plays" is unticked. Sexual and crude words still follow
  step 2's filters (`LIVE_SAID` says so). The listening part is its own row the card's full
  width, under the card's words and buttons. Also fixed on page 1 at the usual 940 wide and
  Normal text (in 1.0.92 too): the card's words wrapped at 330 squeezed "Watch a video..." off the
  card's edge (now 280), and the "Works with DRM-free files" small print ran off both sides (now
  wrapped to the page, `_fit_text`). `test_live_ticks.py`; seen only in pictures of a
  see-through window, not on her screen.
- `cvplay.lua` (inside mpv): per file, on `on_preloaded`, picks the sound track by
  `ff-index`, sets `af`/`vf` and the title; on `time-pos` it jumps past a cut (a frame early;
  a cut to the end goes to the next video). Dragging the seek bar into a cut jumps past it.
- It plays inside the window (1.0.4; the owner, 2026-11-14: "Play inside CleanView Play",
  "Simpler, bigger buttons", "less ability to get info on the screen", and mpv's subtitle
  ("message") button "should be gone"). `Watching` in `CleanView.pyw` is placed over the
  review page: mpv draws into its picture area (`--wid`), under it the title, the time of
  what's seen (cuts left out: `cvplay.watched`/`original`/`watch_length`), a bar to jump
  with, and big buttons (Stop, Next with several videos, 10 s back, Play/Pause, 10 s
  forward, Quieter, Louder, Full screen; full screen hides them after 3 s without the mouse
  moving). mpv has no OSC, stats, console, menus or keys of its own (`command()`); keys and
  clicks on the picture come back as `script-message cvplay-key <what>` (cvplay.lua, when
  `CVPLAY_REMOTE` is set) and everything goes through `Watching._do`. `cvplay.Remote` talks
  to mpv over its JSON IPC named pipe with asyncio's Proactor pipes (sync file handles
  deadlock reading and writing at once on Windows). Stop or the end uncovers the review as it
  was; mpv's warnings go to `APP_DATA\play\player.txt` (`player_said()`), saved in the details
  file if it closes before the picture starts.
- Subtitles (1.0.5; the owner: "people can still access subtitles in some way right? i just
  didn't like the bubble thing"): a "Subtitles: Off/On" button (and the C key) over the
  time, only for a video that has subtitles. They're clean ones, never the video's own
  track: `cvplay.subtitles` uses `engine.clean_cues` (language blanked as —, muted lines
  left out) on the file's own clock (cuts trimmed, nothing shifted), and `write_list` writes
  `play\subtitles N.srt`. cvplay.lua `sub-add`s it on file-loaded, off unless turned on
  ("script-message cvplay-subs"), and keeps it on for the next video. `Remote` watches `sid`.
- Play now keeps the window answering (1.0.5; the owner: "when it first opened it said not
  responding for a few seconds"): only reading the ticks (`_gather_choices(write=False)`,
  `_session_info`) runs on the window's thread; `cvplay.entry` (subtitle cleaning is ~2 s for
  a 2-hour movie) and `_write_session` (every analysis.json, written once now, not twice)
  run in the "play now" thread. Measured hidden on a real 2-hour review: 2.4 s → 0.01 s.
  The player starting inside the window held it up 0.04 s at most (hidden and off-screen).
  1.0.6 (she still saw "Not responding" for several seconds, on her laptop): `cvplay.play`
  (the files' `exists()` checks, a sleeping drive can take seconds; the list; Popen) and
  `Remote` run in the "player start" thread too (`Watching.start` → `_attach`, or
  `_not_started` → on_error; Stop meanwhile closes the player that turns up). And
  `App._watch_play_freeze`: for 90 s after Play now, a stall over `PLAY_FREEZE` (3 s) writes
  every thread's stack, how long the picture took (`Watching.picture_after`) and mpv's
  warnings into the problem note offered next start. If her laptop still freezes, that note
  says where: a MainThread stack inside Tk's own loop would point at Windows tying the
  window's input to mpv's child window (cross-process `--wid`), not at our code.
  Fixed: the owner, 2026-11-14, on 1.0.7: "the new player works well", and "Not
  responding" no longer shows when it opens.
- Just watching (1.0.9; the owner, 2026-11-14: "what if we also made it an allpurpose
  player with cleaning capablities. so someone could just open a movie and watch without
  cleaning", "could it also be like vlc where it plays many types of files?", yes to all of:
  a Watch button, "play it clean?" for one cleaned before, and "Open with"). The start page's
  "Just want to watch?" card → `App.watch_files`: any file (`cvplay.VIDEO_TYPES` /
  `AUDIO_TYPES`, plus All files) plays as it is through `Watching` over the start page
  (`cvplay.plain_entry`: nothing muted, `own_subs`, so the Subtitles button offers the video's
  own track; cvplay.lua sets `user-data/cvplay/subs` and the button follows it). If
  `cvplay.cleaned_before` finds its `views/<key>/analysis.json` (key = CleanView's
  sha1(path:size), tried with \ and / paths), it asks (yes: `clean_entry` with last time's
  ticks; no: as it is; cancel). "Open with": `cvopenwith.register()` runs each time the window
  opens, only from an installed copy (`app\` beside `venv\`), and adds the `CleanViewPlay.Media`
  ProgID to each kind's `OpenWithProgids` under HKCU (never the default); its command is
  `<own exe or pythonw> launcher.pyw "%1"`. `launcher.hand_over` writes `open_these.json` and
  the window's `_check_open_these` (every 0.7 s) plays what's in it if it's under 2 minutes old.
  Tests use a stand-in registry (`FakeReg`); none touch the real one.
- The opening box after an update (1.0.10; the owner: "it didn't say anything to let me know
  what it was doing", "could it have the little opening box that says the program like the
  others but also its updating"): `_update_done` calls AllowSetForegroundWindow(ASFW_ANY)
  before starting the launcher again (the old window goes, and Windows otherwise keeps a box
  started in the background behind the next window: most likely why she saw only the blue
  busy ring). `launcher.splash` is titled "Opening CleanView Play" (CleanListen's way), is
  topmost, lifts itself, and says "Updated to version X." when `CLEANVIEW_UPDATED` says so;
  while the launcher downloads, `opening()` says "Updating to version X…".
- The opening box comes up at once and counts an update's files (1.0.92, 2026-12-05; the owner,
  passed on by the CleanListen chat for every program: "when opening a program, i want the small
  window that comes up to come to the front of the desktop. and if there is an update i want it
  to say updating x of x for however many files. i want the little screen to come up right away
  when clicking on a program. now when you click and the program has an update, it can wait a
  while for the little screen and look stuck"). CleanView 1.18.179's launcher (merged; Play's own
  first try was the same): `clicked` shows the box first and `splash(None, begin=...)` starts
  CleanView (`start_app`, which may make or re-stamp CleanView Play.exe, slow while Windows looks
  it over) on a "start CleanView" thread beside it (gc.collect first; joined in a `finally`, so
  it's never started twice; a box that can't open starts it here instead and notes why in
  `BOX_ERROR`). The box takes the front (`_to_front`: topmost, `SetForegroundWindow` on its
  frame) and stays on top (`_keep_on_top`, each tick) until CleanView's window is up, then hands
  it the front. Play keeps its "Updated to version X." line from `CLEANVIEW_UPDATED`. An update's "(5 of 21)" note shows as a big "File 6 of
  21" line and a bar that fills, then back to "Opening CleanView…". `_new_tk` tries Tk again if
  it won't start. Checked on a hidden desktop (`tools/hidden_desktop.py 90
  tools/opening_box_run.py tools/opening_box_check.py launcher.pyw <out.txt>`, CleanView's) and in `test_one_window.py`. Not seen on her screen.
  **1.0.92 couldn't be opened** (found 2026-12-05 while making 1.0.93): taking CleanView's
  launcher dropped Play's `OPEN_THESE` and `hand_over()` but kept the call to it in the
  `__main__` block, so every click, and the restart after an update from inside the window,
  stopped with a NameError before the box. The tests called `clicked()`/`hand_over()` directly
  and never ran those lines. 1.0.93 puts them back as 1.0.91 had them, and
  `test_launcher_main.py` runs the `__main__` block's own lines (click, Open with, the program
  part) with stand-ins and checks every name in it is defined. **Merging a launcher from
  CleanView: keep `OPEN_THESE` and `hand_over()`, run `test_launcher_main` and `test_play.OpenWith`,
  and `python -m pyflakes launcher.pyw` (the system Python has it) for undefined names.** A
  copy that took 1.0.92 can't update itself (the update is checked after the click), unless
  its window was still open from before; those need the setup zip again.
- Watch a video opens at once (1.0.10; the owner: "when i chose a file it also was very slow
  opening it seemed before playing", "it was an external drive"): `watch_files` puts the
  player's screen up straight away ("Opening…" in the time until the picture comes up), and
  `cvplay.cleaned_before` (reads the file's size: a sleeping drive spins up first), getting the
  player and `clean_entry` run in background threads; "play it clean?" is asked over the
  player's screen. The drive's own spin-up can't be made faster; it's shown now.
- Cleaned before (1.0.11; the owner: "can we scan a video, save the log of where it should
  be cut ... come back to it later and it still play clean with out saving the source?", then
  yes to knowing a video by the file itself and a list). A video is known by
  `cvplay.fingerprint` (size + sha1 of three 64 KB pieces: start, middle, end), so its log is
  found in any folder, on any drive letter, under any name. `APP_DATA\cleaned.json`
  (`load_index`/`remember`, a lock and atomic writes) maps fingerprint → {view, title, path,
  size, when, show}. `_write_session` → `_remember_cleaned` (background thread, only views not
  listed yet); at start `index_views` lists logs from before 1.0.11 whose video can be read
  now. `cleaned_before` tries the fingerprint first, then the old path keys (and lists what it
  finds). The start page's card has "Cleaned before…" → `show_cleaned`: a list newest first;
  Play clean → `find_again` (where it was, else the same path on every other drive letter,
  checked by fingerprint) → `watch_files([path], clean=True)` (no question); not found → "Is its
  drive plugged in? Find it yourself?" → a file picker, checked by fingerprint ("That's a
  different video, or a different version of it").
- Year-old scan leftovers cleared, logs kept (1.0.12; the owner asked about "an expiry on the
  log so it doesn't fill up? like a year", then yes to keeping logs forever and clearing only
  leftovers of videos not played or opened in a year; earlier: "we should keep the full log
  now"). `cvplay.tidy_leftovers` (365 days, `App._tidy_leftovers` 30 s after start, once a day:
  `tidied_leftovers.txt`) keeps `analysis.json` and `thumbs\` and clears the rest (sheets,
  previews, transcript, sounds, speakers...; a second scan redoes what's missing; the review
  page copes with missing thumbs). Last used = the list's `used` (set by `remember`,
  `mark_used` from `_write_session` and from playing one found by `cleaned_before`, which now
  sets `st["_view"]`), else analysis.json's mtime. Never: the open review's views, the
  session's ("Pick up where I left off"), or one with `queue.lock`. `find_again` checks only
  drive letters that are fixed or removable (`drive_letters`: network drives can hang).
- The player's own window (1.0.13; the owner: "when i play a video but want to go back to
  [the program] i cant, i have to exit out which closes the whole program. can we turn the
  player into an extension of the program so it cann be closed separately", and "when i make
  changes ... then hit play ... it doesn't say anything. so it appears the player froze").
  `Watching` is now a Frame in its own `tk.Toplevel` (`self.win`, master = App), first the size
  and place of the program's window; keys and the wheel are bound on that window only (the
  wheel returns "break"); its X → `close_window` → `finish` (only the player closes). Play now
  creates the window at once with "Getting it ready to play…", then `start` says "Opening…".
  Pressed again while one plays: `Watching.where()` gives (video, time, normal geometry, full);
  the new window keeps the size/place/full screen, and for the same videos the player carries
  on from that spot (`cvplay.play(start_at=)`: `--playlist-start` and the entry's "start",
  which cvplay.lua seeks to once on file-loaded).
- Saying what it's doing until the picture comes up (1.0.14; the owner, after Cleaned before:
  "it took a while to load. understandaable. but it didn't gove any indication of what was
  happening"). `Watching.msg`, a big label in the middle of the picture area, and the time
  label show `status` (`set_status`) until the first time-pos; then the label is forgotten
  (mpv's own window, class "mpv", sits over it anyway). Cleaned before's Play clean closes the
  list and calls `watch_files(clean=True, find=item)`: the player's window comes up at once
  saying "Looking for “title”…", `find_again` runs in the "watch" thread, then "Opening…"; not
  found → the window closes and it asks "Is its drive plugged in? Find it yourself?" → a chosen
  file goes through `watch_files(expect=fingerprint)` ("That's a different video...").
- The log goes with the movie (1.0.68; the owner, 2026-11-21: "want to put my movie on a usb
  to watch at a friends house and they also have cleanview play. does the log go with the
  movie?", then "yes" to saving it next to the movie). `_remember_cleaned` (from
  `_write_session`, in its background thread) also writes `cvplay.write_beside`: "<movie
  name>.cleanview" in the movie's own folder, {"what": "CleanView Play log", "format", the
  movie's `fingerprint`, "title", "analysis"}; the analysis without `BESIDE_LEAVE_OUT` (asr,
  voices: not needed to play, the biggest) and with only the file's name for `path` and
  `info.path` (no path from her PC). Not written again when it's the same (a USB stick). A
  drive it can't write to is passed over quietly. `cleaned_before` tries it last (this PC's
  own log first): `read_beside` takes the movie's own "<name>.cleanview", else any log in the
  folder for this very file (up to `BESIDE_LOOK_AT`, so a renamed movie or log still works),
  never another file's; `take_beside` keeps it as this PC's own (`views/<engine_key>`, on the
  Cleaned before list), so it's found again without the file. So on a friend's PC "Just want to
  watch?", Open with, or Cleaned before plays it clean with her ticks, no scan. Changing the
  ticks there still needs their own scan (Start cleaning scans afresh). `test_play_beside.py`.
- Shown as "CleanView" (1.0.71; the owner, 2026-11-21: "wekk the shortcut and anything people can
  read should change to cleanview also", "functtionally file wise it can be clean view play",
  then "Everywhere readable"; CleanView itself shows "CleanView Save" from 1.18.157). Every
  message, box title, label, note, report heading and window title says "CleanView"
  (`SHOWN_NAME`, launcher `SHOWN`, `cvopenwith.SHOWN` for "Open with", mpv's title, the
  installer's text). Kept "CleanView Play": `APP_NAME` (the folder, `CleanView Play.exe`, the
  update seal and key), `APP_DATA` everywhere, the problem files' names and their "app", the
  inbox's "from", `BESIDE_WHAT` (other PCs read it), the User-Agent, `TASKBAR_ID`. The shortcut:
  `launcher.name_shortcuts` renames this install's "CleanView Play.lnk" (desktop and Start menu,
  only one that starts this folder's launcher.pyw) to "CleanView.lnk" where that's free or is
  its own; where CleanView's own "CleanView.lnk" is still there it waits (prints WAIT, nothing
  noted) and tries next time, so the two never overwrite each other. The installer makes
  "CleanView.lnk" the same way, else "CleanView Play.lnk". The launcher finds its window by
  "CleanView" alone or with a version after it (`windows_of`), never "CleanView Save ...".
  The opening box reads "Updated to version X" from either name. `test_save_name.py` (Play's).
- The review page: "▶ Play now" instead of "Save clean copy"; the save folder / size row
  is gone; the review stays open (change a tick, play again) and is saved for "Pick up
  where I left off". `_gather_choices()` is the old first half of `_save_from_review()`.
- The start page has 3 steps: no "Save to" (its pane is still built, never shown).
- `render()`, the done page and the save code are untouched and unused, to keep merges easy.
- Tests: `tests/test_play.py`; tests that checked the save folder row or step 4 are skipped
  with a reason; names updated (`support.APP_DATA` is `CleanView Play`). `RealPlayer` runs
  the real mpv hidden (`--vo=null --ao=pcm`, sound to a file) when `bin\mpv` is there (it's
  not in git: `.gitignore` has `bin/`).
- Nothing pops up while tests run (the owner, 2026-11-13): `support.py` makes every Tk window
  see-through, records `os.startfile` and Explorer/Notepad launches in `support.OPENED`, and
  silences winsound. Two check-failed tests used to open `cleanview_last_error.txt` in
  Notepad for real.

## Checked with the real player (2026-11-14, mpv 0.42.0 from shinchiro's build)

A 20-second made-up video whose tone is 200 + 50 x the second in Hz, played hidden through
`cvplay.command` + `cvplay.lua`, with what was heard read back second by second: a word muted
at 3-4 s and a line at 7.5-8.5 s silent to within 0.05 s; a scene cut at 12-15 s skipped with
no gap (second 11 runs into 15); the same in a .ts whose own clock starts at 11.4 s (mpv's
lavfi `t` is the rebased clock); the second sound track picked by `ff-index`; two videos in a
row each with only its own list; a cut to the end stops there; a mute and a cut at 0 s. Frames
shown: none of a cut's picture; at the jump one or two black frames (the cover; the frame at
exactly the cut's end is black, as render() drops it).

1.0.4 (inside the window): the real mpv in a see-through Tk window draws into the picture
area and follows it when the window changes size; pause, a jump into a cut (lands past it), a
key message coming back, and Stop all work through `Remote` (`RealPlayer` tests). A picture
of the screen was taken with PrintWindow from a see-through window (no PIL in the venv: a BMP
written by hand, turned into PNG by ffmpeg).

## Not checked yet

- In a real window on her PC (all the checks were hidden): hardware decoding with the
  filters on (`--hwdec=auto-copy`), full screen, whether a click on the picture takes the
  keyboard (both ways work: Tk's keys or cvplay.lua's), a big Blu-ray rip, surround sound.
- Watching on the TV through Jellyfin/Roku (the owner wants both): later. Jellyfin's Roku
  app can't mute on cue by itself; skips might be possible through Jellyfin's media
  segments. Nothing built.

Everything below is CleanView's own brief, as inherited at 1.18.90. Where it says "saves",
"clean copy" or "render", CleanView Play plays instead.

---

# CleanView: project brief

> Sessions working for the owner in her own folders: carry on as normal. The notice to other
> AI assistants is `NOTICE-FOR-AI.md` (1.18.148).

CleanView is a Windows desktop app that makes family-friendly copies of movies and TV episodes
the user owns: it **mutes** bad language and problem dialogue and **cuts** scenes (violence,
nudity, sex, etc.), in the spirit of VidAngel, but on local DRM-free files (DVD/Blu-ray rips).
Originals are never changed; it writes a "(Clean)" copy plus a report.

It is a sister app to **CleanListen** (an audiobook cleaner, separate repo). The two must stay
separate programs (separate install, folder, settings, updates) so both can run at once. They
share ideas and some code lineage (`cvcore.py` started as CleanListen's core).

## Who uses it

- The owner: not a programmer. She runs it on her Windows PC, cleans whole seasons of
  kids' shows (e.g. *Adventures of the Gummi Bears*) and adult shows (*Castle*, *Blue Bloods*),
  checks the result, and reports back with the report file or a screenshot.
- Her sister and others: may have **no Claude and no ChatGPT**, so everything must work fully
  offline with the local models. Claude/ChatGPT are optional upgrades.
- All UI text must be plain, short, everyday language. No jargon, no stack traces in the UI.
- Text size (Normal / Larger / Largest, start page) works through `tk scaling`, which Tk
  applies as each part of the window is built, so changing it builds the start page again
  in the same window, redraws the tick boxes and grows the window (`_set_text_size`,
  `_fit_window`). It used to restart CleanView, which on a slow PC looked like it had shut
  down (the tester, 2026-10-29). Give fonts in
  points (`(FONT, 10)`) and wrap widths through `wrap_width(px)` so both follow it.
  Never give a local variable the name of a module helper a function calls (1.11.7 named a
  box `wrap` in a function calling `wrap()`, and the review page failed to open);
  `test_ui.NoHiddenNames` checks for this. "◀ Back to start" on the review page
  (the tester, 2026-10-30: he only wanted to check a movie, not save it) keeps the review, so
  "Pick up where I left off" opens it again, and her ticks are learned then too
  (`_learn_choices`; `learn.record` counts each choice once however often she leaves and
  comes back, `_learned_as`). The video's name is shown big at the top of the review page.
  Every question box chimes (`chime()`; Windows' question boxes are silent). Tick boxes
  are drawn images (`_tick_boxes`), since the theme's own show an ✗.
- Buttons: each page's main step is the big green `Accent.TButton`, bottom right (Start
  cleaning, Save clean copy, Clean another); first steps are the smaller green
  `Go.TButton` (Pick up where I left off, Set up and sign in; Choose files… is a fifth
  bigger, `Choose.TButton`); the grey
  `Plain`/`Small` ones have an edge so they read as buttons. Main buttons are never
  greyed out: pressed too early they say what to do first (the tester missed a grey "Clean
  another").
- Slow things (reading video lengths, Claude) run in a thread and come back to the
  window through `self.q` (`("call", fn)` runs fn on the window's thread).

## How it runs

- Python 3.12 + tkinter. Installed per-user into `%LOCALAPPDATA%\CleanView` with its own venv by
  `installer/install.ps1` (run from `installer/Install CleanView.bat`, no admin rights). The
  installer copies CleanListen's speech model and ffmpeg if present, to save downloading them.
- Start Menu shortcut runs `launcher.pyw`, which checks GitHub for updates and then runs
  `CleanView.pyw`.
- User data lives in `%LOCALAPPDATA%\CleanView` (`APP_DATA` in the code): settings, learned
  choices, Claude findings, saved Claude/ChatGPT answers (`answers\`), the saved
  in-progress review.
- Sending what it learned: "Send what CleanView learned…" and "Send what we refined…"
  (on the review page, before saving, and on the done page) post the file to the CleanView inbox, a Google Apps Script web app in the owner's Google
  account (`tools/cleanview_inbox.gs`, setup in `tools/README-inbox.txt`; its address is
  `cleanview_learn.SEND_URL`, and CleanListen uses the same one). Files land in the Drive
  folder "CleanView learned"; merge them with `tools/merge_learned.py`. No internet or "not
  now": the old "saved here, attach it" message. Tests point `CLEANVIEW_INBOX` at nothing
  (`support.NO_INBOX`) so they never send to the real one.
- Reports sent in are checked before anything is learned from them (the owner, 2026-10-29):
  every flag is judged against the filters that were on, and the dialogue is read for
  anything missed. Her own unticks of things that do fit a filter are her choice, not a
  wrong flag, and are never taught as fine. Only the checked results are merged into
  `shared_learned.json` (a "CleanView reviewed" file through `merge_learned.py`): lines
  that are a problem on their own, with the filter they're for (`muted_for`, so they're only
  muted, or shown as examples, when that filter is ticked: `learn.apply(on=...)`), flagged
  lines that fit no filter, and listed words that were fine in context. Short everyday lines
  that were only muted as part of a conversation are never taught. Reports gone over are
  then deleted from the Drive folder, so they aren't gone over twice. Every untick is
  looked at (the owner 2026-10-30): one that was flagged wrongly is taught as a false alarm;
  one that does fit a filter is her preference and isn't. Lessons that are about judging
  (a scene, a show's names) can ship as built-in notes: `"notes"` in `shared_learned.json`
  (general, or per show; `{"text", "title"}` for one movie), which `learn.notes` adds
  first and `merge_learned.py` carries. A word only "fine" because its group was off,
  or a line fine in one movie but usually innuendo elsewhere, is never taught as fine.
  Nor is a line with a listed word or phrase in it, or a strong or moderate swear "fine in
  context" (those were misheard, which the subtitle check handles); same-sex lines that only
  say "wife" or "husband" aren't taught, and taught muted lines have 5+ words (November
  reports: 13 reports, 36 videos).
- A word heard in the sound where the subtitles have a different, ordinary word or a name
  at that spot is noted for the review (`subtitle_word_there`, `m["sub"]`: "dick" where
  they have "Nic"); one the subtitles only leave out or soften isn't.
- The chat can learn (the tester, 2026-10-30: told "it's Aladdin", it said it couldn't change
  what it looks for). When they explain how something should be judged from now on, its
  answer's `remember` list is kept as notes (`learn.add_note`/`learn.notes`): for that movie
  (by title), every episode of that show, or everything they clean (`_all@profile`). Notes
  go to the dialogue readers (local and cloud), the final review and the chat
  (`examples()["notes"]`, `cc.told`), the cloud picture checks (`look_at_picture`), and
  are in "Send what CleanView learned". The chat keeps a lesson whenever it's corrected
  (1.18.2: told "they're just talking in bed", it unticked the scene but kept nothing).
  Sex scenes are judged by what's happening and the context, not the bed or the clothes
  (the owner 2026-10-30: two people only talking in bed isn't one, but a sex scene can be
  people sitting with their clothes on), including oral sex and touching private parts
  (`PIC_RULES`, `picture_wanted`, local `LOOK["bed"]`, `sexref`). The picture checks get
  what's said and the subtitles' sounds with each sheet and scene (`heard_between`,
  `picture_review(context=)`, `CONTEXT_HOW`); the old wanted text "a couple in bed" made
  it cut every couple in bed.
- The chat (and "Ask ... about this") is offered whenever Claude, ChatGPT or Gemini is set
  up, even when the AI on this PC read the dialogue (the tester, 2026-11-04: he cleaned with the
  local AI and couldn't tell Claude what it got wrong, to teach it). `_check_every_ai` checks
  all three in the background when cleaning starts and when the review opens without one;
  `_pick_review_ai` takes the first that's ready (Claude first); `_offer_chat` builds the
  review page again once one turns out to be. What the chat is told to remember goes to the
  local reader too (`learn.notes`), and to the local picture check (`second_look(notes=)`,
  `family_said`), so his corrections about scenes teach CleanView without Claude too.
- Learned lines under 5 words (`learn.LEARNED_SHORTEST`) are never muted again just
  because they were learned: a muted conversation is learned line by line, and "What do
  you think?" was then muted in every later episode (The Resident).
- Task Manager says "CleanView", not "Python" (the tester, 2026-11-03): `launcher.pyw` starts
  itself again as `venv\CleanView\CleanView.exe`, a copy of the base `pythonw.exe` with
  CleanView's description and icon (`make_own_exe`, `_rename_exe`); `CleanView-work.exe`
  (from `python.exe`) runs the picture scan and pip (`cleanview._venv_python`). It finds
  the venv through `venv\pyvenv.cfg` one folder up. Not in `Scripts`: sherpa-onnx put an
  `onnxruntime.dll` there, which an .exe in that folder would load first. The changed .exe
  has no signature, so it's only made while Smart App Control is off, only used after a
  test run of it worked, and never tried again once it failed (`failed.txt`); otherwise
  plain pythonw.exe, as before. CleanListen and CleanRead want the same.
- Several videos at once (the owner, 2026-11-04, after CleanListen's book queue): when a
  season is cleaned, each video is watched and listened to in its own worker process
  (`videoqueue.py`, started by `App._run_workers` on the analyze thread), 2 at a time by
  default (1 on a PC with under 12 GB of memory, `default_at_once`; each worker loads its
  own speech and picture models), 1-4 with "Videos at once" on the working page (saved as
  `at_once` in the settings; the next video to start follows it). Speech threads are
  shared out (`threads_each`). Each video's own progress shows beside its name; "Stop
  after the ones being done now" lets the running ones finish. A worker that crashes only
  loses its own video ("stopped working on this video unexpectedly", its log in
  `<work>/worker_log.txt`); Cancel or closing the window writes each worker's stop file,
  and a worker whose window has gone stops by itself. Ollama is started once by the
  window, not by each worker. Review and saving work as before (one review page for all).
  The worker reads `analysis.json` from the work folder, so the review gets the same JSON
  a resumed review does. Tests run the workers with a stand-in engine
  (`CLEANVIEW_ENGINE=fake_engine`, `tests/fake_engine.py`).
- Low memory (CleanListen 1.14.4-1.14.5, 2026-11-04: "bad allocation", "[WinError 1455] The
  paging file is too small"): `cvcore.run`/`popen` wait 5, 15 and 30 s and try again when
  Windows can't start a program for lack of memory (`LOW_MEMORY_ERRORS`); `analyze` calls
  `cleanview_ai.free_memory()` once the AI helper's part is done (Ollama `keep_alive: 0` for
  the loaded models, instead of holding several GB for 5 minutes); `videoqueue.plain_error`
  (and a worker whose log says so) shows `OUT_OF_MEMORY` ("Set 'Videos at once' to 1...").
- The window stays quick to answer (CleanListen 1.15.1, 2026-11-05: a book took all 6 cores
  and the window looked frozen): `threads_each` leaves one core free, the video workers start
  below normal priority (`videoqueue.BELOW_NORMAL`, inherited by what they start), and so does
  everything started through `cvcore.run`/`popen` (`_NOWIN`), including ffmpeg making the clean
  copy from the window's process.
- The tester's That Thing You Do runs (2026-11-05, 1.18.20): without an AI his chat notes reach
  nothing (word lists, NudeNet and the sound tagger can't read them), so what he chooses has
  to stick by itself: her own choices on a video's scenes are kept per file
  (`learn.record(video=)`, `d["videos"]`, matched by overlap and kind) and win on the next
  scan; a line unticked with a word in it muted is learned as `word_only` and starts that way
  (`learned_word_only`); "Santa" before a place name and "Christmas Island" aren't
  Christmas (`SANTA_PLACES`); subtitles that only say screaming/gasping/a thud are offered
  unticked (`SDH_HARD_VIOLENCE` cuts); the AI helper's flirting check gets the notes and
  its "two men"/"two women" yields to its own sentence naming a man and a woman
  (`_between_checked`).
- His next runs (2026-11-06, 1.18.21): a line kept on an older version and then muted just a
  word of is learned as `word_only` too (the line starts unticked then, not by him: "Jiminy
  Christmas"); a scene set as she chose before loses its "(not double-checked, ...)" and the
  note says "Ticked to cut again" instead of counting it as "left unticked" (`UNSETTLED`);
  an unchecked picture scene says "so only cut if you tick it", which stays true when it's
  ticked. One moan or pant in the subtitles near bare skin is offered, not cut (`ONE_MOAN`;
  The Resident S3: an injured patient, a girl singing in surgery). The "double check" he kept
  asking the chat for is the AI helper's second look, which he has off.
- The title on the progress page (1.18.22, the tester): the video's name without ".m4v", big and
  bold (`self.which`), instead of small grey text. With one video, CleanView's logo sits in
  the empty space below (1.18.23, the tester: "a lot of dead space"; `logo_png` takes the PNG out
  of `cleanview.ico`, so no PIL is needed). Since 1.18.107 it's 50% larger, 192 pixels
  (`WORKING_LOGO`; the owner, 2026-11-15: "lets make it 50% larger on screen"), shrunk
  smoothly from the icon's 256-pixel picture (`logo_image`: `_png_rgba` reads the PNG,
  `_shrink` averages; Tk alone only drops pixels).
- The logo has a slight 3D look (1.18.107, 2026-11-15; the owner: "its kinda flat looking. I
  think it needs to have a slight 3d look. make some mockups", picked "E · All of it", then
  "fix new logo in app screen and on desktops" and "apply to each chat"). `cleanview.ico` is
  made by `tools/icon_3d.py` from `tools/cleanview_flat.ico` (keep it; for a coloured tile
  with a white picture): the tile lighter at the top and darker at the bottom (`TOP`,
  `BOTTOM`), a faint white top edge (`RIM`), the picture shaded a little at its bottom with a
  soft shadow under it, every size shrunk from 256. The app's own screens read the .ico, so
  they follow. Windows keeps a picture of a shortcut's icon by the icon file's name, so
  `launcher.new_icon_on_shortcuts` (run_app, in a thread), once each time the .ico changes
  (`ICON_SHOWN`), copies it to `cleanview-<mark>.ico`, points this install's CleanView.lnk
  shortcuts (desktop, Start menu, pinned; only those whose arguments are this folder's
  launcher.pyw, `SHORTCUT_PLACES`) at it with PowerShell, and tells Explorer
  (SHChangeNotify). CleanView.exe and CleanView-work.exe made before get the new icon
  (`_new_icon_on_exes`, `icon.txt`; changed as a copy that takes the old one's place, so one
  in use is tried next time). Passed to CleanListen, CleanRead, ReadAloud, Play and
  CleanStream. Not seen on her desktop yet.
- Stronger 3D and a logo twice as big while cleaning (1.18.108, 2026-11-15; the owner: "the
  logo doesn't really look difffernt", "mock the same style just more", of 1.6/2.2/2.8 times
  as strong "4 is goood", and "the logo on the clean screen needs to go double from where it
  is", "all chats"). `icon_3d.MORE` = 2.2 scales every part of the look (`three_d(more=)`).
  The working page's logo is 384 px (`WORKING_LOGO`), more than the icon's 256, so
  `cleanview_logo.png` (shipped, in version.json's files) is the look at 512: the flat picture
  enlarged twice with its edges kept sharp (`icon_3d.enlarge`), then the look. `logo_image`
  shrinks from it (`_logo_rgba`, the icon's 256 if it's missing). In a window with no room
  for 384 below the progress card it's made smaller rather than cut off (`_fit_logo` on the
  space's `<Configure>`; 940x800, the usual size, has room). The icon's sizes and the
  shortcuts get the stronger look the same way as 1.18.107's.
- A little cleaner sweeps the logo while cleaning (1.18.109, 2026-11-15; the owner: "would it
  be possible to make a little cleaner man that roams around the logo with a broom while
  cleaning", of four moving mockups "B · bigger" "with d movement", and a mockup of that).
  `cvsweeper.py`: a man in a red cap and blue overalls with a broom, a tenth of the logo's
  height (`SIZE`), drawn with numpy (distance-to-edge shapes, smooth edges, a soft dark edge
  and a shadow at his feet). `Walker` wanders over the logo's tile (`bounds`), walks to a spot
  at `SPEED` heights a second, sweeps 1.4-2.4 s with a puff of dust at the end of each stroke
  (`PUFF_LIFE`), picks another; no Tk, so tests run it. `Sweeper` puts him on the working
  page: the logo is a canvas showing `logo_backdrop(n)` (the logo on the page's background),
  and he is a small second picture cut from it with him drawn in, moved `FPS` (20) times a
  second through the window's `after` (the canvas's would go with it); about 2 ms a frame
  here. Nothing is drawn while the window is minimised; he stops when the canvas goes (the
  page changed), and any error just stops him. `_fit_logo` gives him the smaller logo too.
- His walk is more lifelike, and he pauses with Pause (1.18.110, 2026-11-15; the owner: "can
  we make the cleaner walk a little more realistic. and make him pause with the cleaninig",
  "When I press Pause"). A pose (`STANDING`, `walking(p)`, `sweeping(t)`, `leaning(t)`): each
  foot, the body lowered and leaned, the broom's angle; `draw` bends each knee forward between
  hip and foot (`_knee`, legs `LEG` from the hip at `HIP`), the far leg darker, and draws the
  upper body lowered and leaned (`_upper`). Walking: each foot is on the ground `ON_GROUND`
  of a step and goes back `STRIDE` under him while the body goes over it at the same speed,
  so the feet don't slide, then lifts (`LIFT`) and swings forward; the body bobs (`BOB`).
  Sweeping: feet apart, knees bent, leaning into each stroke. `Walker.paused` (the Sweeper
  asks `paused()` every frame: `engine.PAUSE.on`): he stops where he is, the broom upright,
  breathing, no new puffs, and carries on when it's let go. Changes of pose ease in over
  `BLEND` (0.25 s).
- A push broom and more detail (1.18.111, 2026-11-15; the owner: "i like the cleaner", "can he
  have a push broom style. and can you make him a little more hd?"). The pose's broom is now
  `head` (how far in front the push broom's head is on the ground) and `grip` (the near hand
  on the handle); `_broom` gives the head, the handle's ends (0.8 of his height) and both
  hands; both arms bend at the elbow (`_knee(down=True)`, `ARM`). Walking he pushes it along;
  sweeping is push strokes (`STROKE`), the dust coming out in front of the head
  (`broom_tip`); paused he stands it up with both hands on top. Detail: every part is shaded
  by which way its edge faces (`LIGHT`, `SHADE`, from the gradient of its distance), a crisp
  dark outline under him, a white T-shirt, overall bib, straps, brass buttons and pocket,
  hair, ear, nose, eye white, mouth, a cap band and button, shoe soles, a shadow under the
  broom head and grain on the bristles. Each part is painted only over its own area, and
  the picture around him is longer on his broom's side (`BOX`), so a frame is ~5 ms here
  (it was 14 ms painted whole); `FPS` is 15.
- A new outfit every week (1.18.123, 2026-11-17; the owner: "i like the little cleaner man",
  "one a week iw ant his clothes colors to be changed", "lets pick 7-8 colors for a shirt", "a
  couple xcolors of shoes", "and same with pants", "and a few cap colors", "they can be random
  choices from there", "so the outfits look different", and of the mockup's 10 shirts, 10
  pants, 5 shoes and 7 caps: "all"). `cvsweeper.SHIRTS`, `PANTS`, `SHOES_ALL`, `CAPS` (the
  first of each is how he was); `outfit(day)` goes week by week from `WEEK_ONE` (Monday
  2026-11-16), each part picked at random (seeded by the week, so the same on every PC) from
  the ones he didn't wear the week before, the shirt at least `SHIRT_APART` from the pants
  (no navy on navy); ~12 ms ten years on. `colours(wear)` makes the shadowed and darker
  parts (far sleeve 0.82, pocket 0.76, trousers 0.92, far leg 0.68, far shoe 0.72, cap band
  0.8, as his first ones were); `draw(wear=)`, none his first outfit. `Walker` takes this
  week's when the working page opens (`wear`).
- The logo in the taskbar on every PC (1.18.111, 2026-11-16; the owner, trying CleanView on
  another computer: "the logo on the windows bar when it is open was a pic of a random file
  symbol thing", "not the green picture"; its desktop icon was the logo, and the bar was blank
  the whole time CleanView was open). Windows 11 shows the icon of the program a window runs
  under (CleanView.exe or Python's pythonw.exe), not the window's own, unless the process has
  its own taskbar name. Here the icon file, CleanView.exe's built-in icon (made the
  fresh-install way too), the shortcuts' icon file and the window's own icon (green, big and
  small) were all fine, so what that PC found is unknown. `App.__init__` now calls
  `own_taskbar_id()` first (`SetCurrentProcessExplicitAppUserModelID(TASKBAR_ID)`), so the
  taskbar uses the window's icon, which `set_icon` makes the logo. Pinning the open window
  still pins the program without CleanView (as before); pin the Start menu's CleanView
  instead. Not seen on that PC yet.
- The owner's Forest Gump report (1.18.111, 2026-11-16, kids, the AI helper, made on 1.18.110; the
  owner: "lets train from this", then "Teach the 9 lines", "Add the 2 words", "Fix Dr Pepper and
  Dick", "Forest Gump note", and "any of the strip club stuff needs cut for all ages if it is
  checked"). Every listed word was right (the slur at 22:58, "Viet-fucking-nam", "Dang" for
  Lieutenant Dan left alone); she changed nothing. Taught for `_movies@kids` (so Young kids too,
  each under its filter): the principal's "your mama sure does care about your schooling", Jenny's
  father "always kissing and touching her and her sisters", the dorm room's "Have you ever been
  with a girl", "never happened in Home Ec", "ruined your roommate's bathrobe", "get a load of
  the tits on her", "rape our women...", "I'm living off the government tit" (crude), "Did you
  lose your pecker in the war". Strip clubs for every age when sexual references are ticked:
  `LINE_WORDS["sexref"]` has strip club/joint/show/bar/tease, striptease, lap dance(r/s/ing),
  exotic dancer(s), pole dance(r/s/ing) (not a comic strip, the Vegas strip, a pole vault); the
  club MC's three distinctive lines taught under `_movies`; a general note (a strip club or show
  is sexual content: cut the scene, mute the talk). Built-in general note from her chat: a
  floating feather is not violence (2:07 was "graphic violence"). Title note (`"Forest Gump"` and
  `"Forrest Gump"`, her file's spelling and the film's): the dorm room scene, the magazine
  photo, the Memphis strip club with Jenny singing nude, Forrest's bare bottom for President
  Johnson, Lenore in bed on New Year's, the feather, the Dr Pepper, Dick Cavett. Words:
  `coons?` is a slur (`STRONG`; not "a coon dog", "coon hunting", "a coon's age", "a Maine Coon":
  `INNOCENT_NEXT`/`INNOCENT_PREV`; it was left to the AI before), `fagg?ott?(y|ie|ies)` in
  `SAMESEX_WORDS` ("Get your faggotty ass on the bus"). Fixed: Forrest's Dr Pepper at the White
  House was cut as Drinking (`LOOK["drinking"]` and `PIC_RULES`: a soda, water, coffee, juice or
  milk isn't alcohol); "Well, it's easy if you try, Dick." to Dick Cavett was muted: a name the
  subtitles write mid-sentence now also lets off `NAME_WORDS` ("dick"; `can_be_name`), not
  after "you", "a", "such", "big"... (`NAME_INSULT_BEFORE`). In the 110,535 lines of 154 past
  reviews here no taught line matched; "Don't be shy, Dick." (Curious George) would be offered
  unticked as a name. Not fixed, put to her: the scan took 204 min on her laptop, 103 of them the
  closer look at 67 scenes, 27 of them "graphic violence (hard to see)" left unticked, none real
  that can be told from the dialogue (the feather among them); the picture misses above (weak
  spot 2). For CleanListen and CleanRead: the two words and the strip club phrases.
- The taught check's finds the AI helper can't make out are dropped (1.18.112, 2026-11-16; the
  owner: "i noticed a lot of ticks sai graphoc violance but werent. why is it doing that", then
  "Drop the taught ones"). Forest Gump had 27 "graphic violence (hard to see, so only cut if you
  tick it)" scenes, none real that the dialogue shows (the feather among them). The taught
  check's finds were meant to count only when the AI helper agrees (1.18.106), but
  `decide_picture_scenes` let an "unclear" verdict through (offered unticked); now it's
  dropped like a no. Finds of the picture AI's own descriptions that it can't make out are
  still offered unticked. The closer look itself still looks at every find (the time it took,
  103 of 204 minutes on her laptop, is unchanged).
- A scene can be taught for one movie (1.18.112, 2026-11-16; the owner, of Forest Gump: "there
  is a scene where a teacher visits his house and you hear sounds, then he walks past forest and
  says 'your mama sure loves you' that needs cut if sexual is ticked. his mom did something for
  the teacher to get forest accepted", "its only gets cut it its ticked"). A notes can only make
  the AIs look harder; this cuts. `shared_learned.json` shows[...]["scenes"] (carried by
  `merge_learned.py`): {"title": name(s), "after": a line, "until": a line, "kind", "for": the
  filters any one of which cuts it, "why"}. `learn.title_scenes(key, title, dialogue, ticked)`
  places it from the end of the "after" line to the end of the "until" line (`_line_at`: the
  same line, one with it inside, or most of it), so it fits any copy whatever its timing, and
  only when one of its filters is ticked; `analyze` adds it after `learn.apply`, ticked
  (`sure`) and marked `learned` so no AI review unticks it. The first: Forest/Forrest Gump, the
  principal's night visit, "He's on vacation." to "You don't say much, do you?" (8:57-9:27 in
  her copy), "Sex scene", for sex or sexref, every age.
  1.18.113: 1.18.112 added it after `analyze` numbers the scenes (`sc["id"]`, `sc["cut"]`), so
  it had no number and no tick, and `make_thumbs` at the end (`f"{sc['id']}_..."`) would have
  failed the whole scan of that movie with sexual references or sex scenes ticked (found by the
  CleanView Play chat while merging it). It now gets the next number, `cut`, the video's end
  and `said` like the others; `test_forest_gump.ThroughAWholeScan` runs a whole `analyze()`
  with stand-ins on a "Forest Gump.mp4" (it fails on 1.18.112 with KeyError 'id').
- Words from her Black Beauty report (1.18.114, 2026-11-16; CleanRead, in the CleanListen chat,
  passed on for every app: "leave all words except pussy. take that word out", "i guess if jerk
  is used directed towards a person it should come out", "but if its a motion should stay. like
  he jerked the rope", "and dumb if its aninsult"). The same as CleanListen's (its branch
  lessons-bb, a77c7fc): "pussy" is always muted (its "pussy cat"/"pussy willow" guard is gone);
  "jerk" only at a person: `jerk_motion()` (`JERK_MOTION_NEXT`, `JERK_PERSON_NEXT`, `JERK_GIVE`,
  `JERK_CALLED_BEFORE`) and motion words in `INNOCENT_PREV` ("a jerk of his head", "with a sudden
  jerk", "gave the rein a jerk" left alone; "you jerk", "a jerk of a husband", "don't be a jerk
  at the party" muted); "dumb" only as an insult: unable-to-speak nouns in `INNOCENT_NEXT`
  (beasts, creature, amazement, patience...) and `INNOCENT_PREV` (struck, stood, fell, became...),
  `dumb_called()` ("you dumb animal" still muted). None of the 39 lines with these words in the
  past reviews here reads differently. `test_cleanlisten_words.WAITING_ON_CLEANLISTEN` has the
  three pussy-cat lines until CleanListen releases it.
- A second Forest Gump report (1.18.114, 2026-11-16; another PC, 16 threads, 64 GB, the models
  23-36% on its card; Young kids, made on 1.18.113, 107 min). 1.18.111-1.18.113 worked there: the
  principal's visit cut, the 11 taught lines muted, "Dick" (Cavett) and "Dang" left alone,
  "coons" and "faggotty" found. Its reviewer unticked nearly every rude word, "dear God", the
  slurs and two "immodest clothing" scenes: that family's choices, not taught. The picture checks
  missed what they missed on her laptop, so four more scenes taught for the film (her picks
  "Strip club", "Dorm room", "Bare bottom", "New Year's bed"): the Memphis strip club (from
  "I took the bus up to Memphis..." to "Forrest, let me down!", Nudity, for nudity/implied/sex/
  sexref, every age as she asked of strip clubs), Jenny's dorm room ("...just one-to-one." to
  "I don't care. I don't like her, anyway.", Sex scene, sex/sexref/nudity/implied), Forrest's bare
  bottom ("I'd kind of like to see that." to "God damn, son.", Nudity, nudity/implied) and
  New Year's bed ("Happy New Year, Lieutenant Dan!" to "You retard. Loser. You freak.", Sex
  scene, sex/sexref). `_line_at` now takes the whole line, or one with it inside, before a piece
  of it ("Happy New Year!" 23 s before "Happy New Year, Lieutenant Dan!").
- Updates install by themselves when it's safe (1.18.114, 2026-11-16; the owner: "should we have
  it auto update instead of relying on some to hit check for updates and then hit update. they
  might miss it", then "lets try that. we can alway go back"). Opening CleanView already updated
  it before the window (launcher `run_app`); a window left open only showed the bar. Now an
  update found by the 30-minute check (`update_ready`) also calls `_auto_update`: it runs
  `update_now` (which saves the settings and a review, downloads and restarts, as the button
  does) when `_safe_to_update`: the start page with no videos chosen, or the done page, no box
  open, and the window untouched for `AUTO_UPDATE_IDLE` (60 s; `_touched` on any key, click,
  wheel or mouse move). Otherwise it tries again every `AUTO_UPDATE_RETRY` (60 s), so after a
  clean is reviewed and saved it updates on the done page. Never while cleaning, saving or
  reviewing. The bar says "It updates by itself when CleanView isn't busy."; "Update now" stays.
  A failed download clears `_auto_updating`, so the next check tries again. To go back: drop
  the `_auto_update` call in `_handle`'s `update_ready`.
- Every text size one step bigger (1.18.114, 2026-11-16; the owner: "where you select the text
  size", "lets make each starting size one size bigger"): `TEXT_SIZES` Normal 1.15, Larger 1.3,
  Largest 1.45 (was 1.0, 1.15, 1.3). Saved choices keep their name, so everyone's text grows one
  step; the window grows with it (`_fit_window` goes by `tk scaling`), never past the screen.
  Tk keeps one `tk scaling` for every window of a process, so the PC's own scale is read once,
  as the first window opens (module `_base_scaling`): a second window took the first one's text
  size as its own and grew it again (1.33 -> 1.53 -> 1.76...), which made the full test run's
  later windows huge (buttons 3,414 px wide) until it crashed; with "Normal" at 1.0 nothing had
  shown it.
- The ages choice is easier to see (1.18.114, 2026-11-16; the owner: "on the menu that says
  'yound kids' kids' adults'. can those be mad not as gray as they are? easier to see. maybe a
  shade whiter and one size bigger"): step 2's `look.Segmented` for `PROFILES` is 11 pt (was 10),
  its tray `AGE_TRAY` (a shade whiter than `SIDE`) and the ages not chosen `AGE_TEXT` (darker
  than `MUTED`) with a thin `LINE` edge so it still shows on the page; `Segmented(dim=, edge=)`
  are new in cvlook.py (CleanListen's copy may follow).
- Videos can be dragged onto the window (1.18.115, 2026-11-16; the owner: "can you add drag and
  drop option", "drag and drop a movie file in"). `cvdrop.py` (new, in version.json's files):
  Windows' own drop (DragAcceptFiles, WM_DROPFILES), no tkdnd (its compiled part could be
  blocked by Smart App Control). `accept_drops(win, on_files)` wraps the message handler of the
  window's frame and its inside (`window_handles`; a drop over any widget goes up to the
  inside), passes every other message on, and calls `on_files` inside Windows' message, so it
  only puts `("call", ...)` on `self.q` (a Tk call there could upset _tkinter's state).
  `App._dropped`: on the start page or the done page (which starts afresh) the videos are the
  ones chosen, as Choose files does, and step 1 shows them; while cleaning, reviewing or saving
  it says `BUSY_DROPPED`; nothing to clean says `NOT_VIDEO_DROPPED`. `dropped_videos`: video
  files, and the videos in dropped folders and their folders (not "Clean"/"Reports", nor a
  "(Clean)" copy inside a folder; one dropped on its own is taken), folder by folder in episode
  order. Step 1's tip says "Or drag a movie, some episodes or a whole season's folder onto this
  window." (the Ctrl+A tip it replaces). `test_drop.py` sends drops the way Explorer does
  (`cvdrop.send_drop`); a real drag from Explorer wasn't tried here (nothing pops up).
- "Show all words" on the review page (1.18.115, 2026-11-16; the owner: "if you have several
  words its a lot of back and forth. can you put a show all tick above the main section of works
  to cut that will show all the word in the box. but also leaving the individual ones too"): a
  tick at the right of "Words to mute" (`_words_card`, only with 2+ words) shows every word
  written out (`raw`) and sets each row's link to "Hide"; each row's Show/Hide still works on
  its own. Kept while the window is open (`show_all_words`: the page is built again after a
  chat change), off each time CleanView starts.
- A Shawshank Redemption report (1.18.116, 2026-11-16; the other PC of the second Forest Gump
  report, Adults, the AI helper, made on 1.18.113, 83 min, 54 of them reading the dialogue; the
  owner: "Lines, not the scene"). Every listed word muted (186), seven sexual lines muted. The tester's
  lessons for the film (1.18.27) were under `_movies@teens`, which Adults doesn't use, so these
  went through; now taught under `_movies@adults` (every age), each under its filter: Bogs' threat
  ("Now... I'm gonna open my fly...", "...swallow what I give you to swallow", "Then you're gonna
  swallow Rooster's", "Anything you put in my mouth, you're gonna lose", "Bogs didn't put anything
  in Andy's mouth"), "Playing cards with naked ladies on them", "The Sisters have taken quite a
  liking to you", "Clean as a virgin's honey pot", "...the fella she was banging" (sexref) and "He
  caught his wife in bed with some golf pro" (casual). None matches a line in the 154 past reviews
  here. Not taught: the reviewer's unticks (the delousing nudity at 14:43, "Lawd" in a Hank
  Williams song: that family's choices); the laundry-room attack (~31:26-32:00) as a taught scene
  (she chose lines only); "I wanna go home!" (17:25, muted wrongly, under 5 words); "I don't have
  her stuffed down the front of my pants" (borderline).
- Lessons are for every age (1.18.116, 2026-11-16; the owner: "whenever a report is sent to
  learn from, apply it to every age. under the proper category. if its unticked then that is a
  choice of the viewer. but we dont want people to have to rescan to catch scenes"). Teach what
  a report shows under `<show>` / `_movies@adults` (which every younger age also uses), each line
  with its `muted_for`; never for one age only. The 47 lines that were under `_movies@kids`,
  `_movies@teens` and `castle@teens` (all with a filter) moved there, Aladdin's kids-only crude
  and bullying lines among them (now muted for Teens and Adults too when those boxes are
  ticked). What's kept (taught as fine) stays per age. Still never taught: another family's
  unticks, slurs as fine, coroner talk.
- A video scanned before gets what's been learned since, without a new scan (1.18.117,
  2026-11-16; the owner: "we are having to have people scan things multiple times to get the
  results", "Yes, build that", and "id also hope with teaching clean view can catch all these
  the first"). `engine.saved_scan(work, video, opts, groups)`: the work folder's analysis.json
  when it's this file and made with the same choices (every key of `DEFAULTS` and `profile`, the
  word groups, her own words; not `SCAN_SAME_SKIP`: autosubs, offline; the language as picked,
  `_picked_language`). Start cleaning asks (`reuse_ask`) when any video has one; Yes puts it in
  the job (`reuse`) and `_run_workers` uses it instead of a worker: `engine.add_new_lessons(st,
  reused=True)` adds only (shared and her own learned lines via `learn.apply` with no flags
  passed, so nothing found before is touched; the title's taught scenes via
  `learn.title_scenes`), each for a ticked filter, numbered after the others, with a note
  (`SCAN_REUSED` / `LESSONS_ADDED`, one at a time). The analysis.json kept after a review has
  her ticks, so those stay. "Pick up where I left off" (`_resume`) adds them too, without the
  question. New scenes' stills are made in the background (`_thumbs_later`). No: a new scan as
  before. Code changes since (word lists, guards, the picture checks) only come with a new scan.
- A clean copy cleaned again replaces itself (1.18.117, 2026-11-16; the owner: "if a cleaned
  folder is reopened, saving it again creates a clean clean file. if it already marked clean
  can overwrite it", "but don't overwright the original"). `engine.clean_stem` takes the
  "(Clean)" marks off (`CLEAN_MARK`), so `render` names it "<name> (Clean)" and its report
  "<name> - CleanView report.txt" again; `clean_folder(video)` is its own folder for a
  "(Clean)" copy (else "Clean" beside it), used for the default save folder (start page, Start
  cleaning, the review page). It's written as .partial and replaces the old copy only when
  done; the original never has "(Clean)" in its name, so it's never the one replaced. A copy
  open in a player can't be replaced (`save_trouble` says so). `test_clean_again.py`.
- A face screwed up isn't rude (1.18.117; CleanListen 272729c, its The Railway Children
  lessons, passed on by the CleanView Play chat): `cvcore.SCREW_FACE` (eyes, eyelids, face,
  mouth, lips, brow, nose...) after "screwed/screwing her..." (`MILD_SLANG`'s lookahead) and
  after the "screw her" phrase (`rude_use`, `SCREW_FACE_WORDS`): "screwing her eyelids more
  tightly together", "screwed his eyes shut", "screw her face up"; "screwed her over" and
  "Screw her" still count. `test_screwed_face.py`.
- A clean copy scanned again is the same film (1.18.117, 2026-11-16; the owner: "forest gump was
  scanned again. i dont think it caught those 4 scene"). The other PC scanned "Forest Gump
  (Clean).mp4" (made on 1.18.113) on 1.18.114, Adults: no scene found. `guess_title` (so
  `title_name`, the taught scenes, the title notes and the subtitle lookup) now takes the
  "(Clean)" off (`clean_stem`); and a clean copy's subtitles blank its muted words ("— —, son."
  for "God damn, son.", "You —. —. You freak."), so `learn._line_at` also takes a line with
  blanked words when the rest fits, each blank one word (`_masked_fits`, `MASKED`). On that
  report's dialogue the strip club, the dorm room, the bare bottom and New Year's are now
  placed; the principal's visit was already cut out of that copy (its end line is gone), so
  it isn't. The scenes added to an earlier scan are marked `new_lesson`, and only those get
  stills made afterwards (`_thumbs_later(lessons=True)`). The owner: "teaching should apply to
  new or alread cleaned files": taught lines match with blanked words too (`learn.apply`:
  "Hey, Gump, get a load of the — on her!").
- "pussy" meaning a cat stays (1.18.118, 2026-11-16; CleanListen 1.17.54, the owner in that chat
  after "take that word out" of Black Beauty: "if pussy is used as a cat only", "it can stay",
  "but keep it limited"; passed on by the CleanView Play chat). `cvcore.pussy_cat`, the same as
  CleanListen's: "pussy cat/kitten", or a cat word (`CAT_WORDS`: cat, kitten, purr, mew, meow,
  whiskers, tabby...) within `PUSSY_CAT_REACH` (30) words, not after "a", "such", "big", "total"...
  (`PUSSY_INSULT_BEFORE`). "pussy willow", "Here, pussy, pussy", "Don't be a pussy" still muted.
  No line in the past reviews here has the word.
- Drag and drop takes File Explorer's drags (1.18.119, 2026-11-16; the owner: "the drag and drop
  doesnt work"). Her running 1.18.118 window had WS_EX_ACCEPTFILES on its frame and inside, at
  the same integrity as Explorer, and still took nothing: Explorer drags with OLE, the drop is
  over one of Tk's child windows, and only a drop target registered with RegisterDragDrop is
  looked for up the parents. `cvdrop.DropTarget` is an IDropTarget made with ctypes (the copy
  cursor when files are dragged in, `CF_HDROP` read with IDataObject::GetData on Drop, the
  paths to `on_files`, which only queues them); `ole_drops` calls OleInitialize on Tk's thread
  and registers it on the frame and the inside (`OLE_REGISTERED`); WM_DROPFILES stays as well.
  `test_drop` hands it the shell's own IDataObject for a file and a folder
  (SHCreateItemFromParsingName, BindToHandler BHID_DataObject) through its vtable as Windows
  does; a real mouse drag wasn't tried here (nothing pops up).
- The owner's Call the Midwife Christmas special (1.18.120, 2026-11-17, adults, the AI helper, made
  on 1.18.118; the owner: "running a scan now to purposely push the scanner ... i turned on
  christmas filter then chose a christmas holiday special"). 116 min on her laptop, 70 of them
  the closer look at 53 picture finds (~80 s each, the picture model half on its card). Ten
  Christmas scenes cut (trees, the nativity scene, the scouts' rehearsal, the play) and 10
  Christmas lines muted, but the nativity went through: the play, Advent, the manger, the wise
  men's gifts, "In Bethlehem, 2,000 years ago...", the play's own narration. The Christmas
  filter now names the nativity: `LINE_WORDS["christmas"]` has nativity, Advent (not "(the)
  advent (of)", but "the Advent calendar/wreath/season"), manger (not "a dog in the manger"),
  Bethlehem (not Bethlehem Steel), (three) wise men, three kings, frankincense, myrrh, carols by
  name (silent night, o holy night, hark the herald, o come all ye faithful, we three kings, the
  first noel, deck the halls) and mince pie(s); shepherds and angels alone are left to the AI.
  The descriptions (`OPT_TEXT`, `PIC_TEXT`, `ai.LOOK`, `ai.LINE_TYPES`, `cc.TYPE_TEXT`) say the
  nativity story or play and Advent are Christmas. On her report's dialogue the list alone now
  takes 27 lines (12 before, by the AI); no line in the past reviews here. "You will have a baby
  and his name will be Jesus" (the play) was muted: `reverent` takes "name"/"named" in the four
  words before and "the baby Jesus" (not "Sweet baby Jesus!"). "Two little titty birds sitting
  on the wall" ("dicky birds", heard wrong; no subtitles) muted "titty": `INNOCENT_NEXT["titty"]`
  bird(s). None of the 42 past lines with jesus/christ/titt reads differently.
  `test_christmas_special.py`. Not changed: "ass" in "My dad said we're ass fullmen" (heard wrong,
  no subtitles to check), "Easter." and "Easter week" as dates (Holidays ticks Easter), "Oh God"
  in the closing song; "No subtitles": the file name has no episode number.
  For CleanListen and CleanRead too: the nativity words and the two guards.
- Discard is back beside "Pick up where I left off" (1.18.120, 2026-11-17; the owner: "when going
  back after scannin a movie", "wher it says pick up where i lefft off", "the disregard button",
  "is missing"). The start page's "Your last review isn't finished: <name>" box had the words,
  Pick up and Discard side by side; Tk gives the last packed the leftovers, so a long name ("Call
  the Midwife - Christmas Special S1.avi") left Discard 1 pixel wide, and at Largest text Pick up
  too (likely since 1.18.114 made every text size bigger). The words are now their own line,
  wrapped to the box (`_fit_text`), and the buttons a row under them. `test_resume_box.py`.
- Old meanings from CleanListen 1.17.57 (1.18.121, 2026-11-17; its "lessons from ten classics",
  passed on by the CleanView Play chat: `test_cleanlisten_words` showed 43 differences). The same
  guards in `cvcore`: the donkey (`ass_animal`, `ASS_ANIMAL_NEAR`, "a cow and an ass", "Camels and
  asses", not "you ass", "such an ass"), a bundle of sticks (`FAGGOT_WOOD`), seabirds
  (`BOOBY_BIRDS`), dazed (`stupid_dazed`: "a silent and stupid perplexity"), all through
  `old_word_innocent`; sewing (`darn(ed|edest|it|ation|nit)?` instead of `darn.*`, so "darning",
  "darns" and Darnell aren't words; "darned his socks"); "shut up" meaning closed
  (`shut_up_closed`, `SHUT_UP_CLOSED_PREV`: "the garden which was shut up", "them's shut up");
  sucking food (`suck_food`, `SUCK_FOOD`: "began to suck it" of a sugarcane, "sucked this part
  dry"; "even a suck"); "pricks of conscience", "twit me about", "butt its head", "a butt with
  the boys", "under the gray sod", "a second jerk", "you ain't dumb", "spick an' span",
  "Christ Blessing Little Children" (`REVERENT_NEXT`). Kept apart here: "kick" isn't a sign of the
  animal and "your/his/their/some/someone's ass" never is (`ASS_BODY_BEFORE`): with CleanListen's
  version nine lines in the past reviews here ("kick your ass", "kicked his ass sideways", "their
  asses kicked", "Go kick some Red Rock ass") stopped being muted. With that, none of the 110,535
  past lines here reads differently. "erection", "aroused", "intercourse" and "sleep with
  you/me/them/someone" stay CleanListen's words (`CL_ONLY_SEXUAL`): here the AI reads such lines
  ("aroused" can be woke, "intercourse" conversation in an old film, "Can I sleep with you
  tonight?" a child at bedtime). CleanListen's bullying, crude-humor, flirting and "toot" checks
  have no word lists here. `test_classics_words.py`.
  1.18.122: as CleanListen 13669bf (its take on that fix), after `ASS_BODY_BEFORE` or a name's 's
  "ass" is still the animal when a farm animal, a cart or harness is within 15 words
  (`ASS_ANIMAL_STRONG`): "both my cow and my ass", "our ass ... its favourite oats". Still none
  of the past lines reads differently.
- The owner's second Call the Midwife Christmas special (1.18.124, 2026-11-17, adults, the AI helper,
  made on 1.18.120; the owner: "it seems to have caught more", then "Yes, fix them"). 42
  Christmas lines muted (1.18.120's "Away in a Manger" among them) and 19 Christmas scenes cut.
  Went through: carols ("the right carols to be sung", "carol singing", "my carol singer's
  lantern"), tinsel, "Reindeers", and the nativity story told ("like Mary when Herod decreed ...
  flee to Egypt with the infant Jesus"): `LINE_WORDS["christmas"]` has reindeers, tinsel,
  carols / carol singing / singer(s) / service(s) / carolling / carolers (not Carol alone, Carolina,
  Caroline), King Herod / Herod decreed/ordered/sent, flee(d) (in)to Egypt, the infant Jesus,
  baby Jesus (not "Sweet baby Jesus!"), the Christ child. "the infant Jesus" had "Jesus" muted:
  `reverent` takes "infant" as "baby", and "the Christ child" (not "Christ, child, get down!").
  Her chat note on a hair cap taken for a condom: `LOOK["condom"]` and `PIC_RULES` say a shower
  or hair cap, hair net or hair tie isn't one, for everyone. None of the 110,535 past lines here
  reads differently. Not changed: "The perils of living in Dicks" (digs, heard wrong; no
  subtitles).
  A season's special gets subtitles (the owner: "is it possobe if a video just says a season
  number and say a special that it still gets searched for subitles", "search the seaon ad look
  uner christtmas and see which agrees"). `guess_title` reads "<show> - Christmas Special S2",
  "Season 3 Christmas Special", "S5 Special" and "Season 2\Christmas Special.mkv" (`SPECIAL`) as
  that season's episode 0, which is how the subtitle site files a season's Christmas special
  ('"Call the Midwife" Christmas Special 2013' is season 3, episode 0). Its own best three are
  tried as for any episode, then `_other_specials`: the site lists a show's whole run under any
  of its episodes, so every special listed for the guessed season and its neighbours'
  (`SPECIAL_NEIGHBOURS`, the next season first: "S2" for the second special is season 3's) is
  tried, the best of each (`_special_key`, `_is_special`: episode 0 or "special" in its name;
  the sites name them differently), nearest season first, up to `SPECIAL_TRIES` (10), until one
  lines up (`pick_subtitles`); the note says which season's it was. On her report's dialogue
  "Christmas Special S2" got the 2013 special's, 92% lined up, at the first try. Her first
  ("S1", Jenny's first Christmas, the 2012 special) is listed only by opensubtitles.com, which
  won't download without an account, so it still has none. `test_specials.py`.
- The owner's Criminal Minds S1E1 report (1.18.125, 2026-11-17, adults, the AI helper, made on
  1.18.122, 73 min of which the closer look 40.5 at 29 finds; Medical, Gore, Disturbing and
  coroner talk ticked, Violence and Graphic not; she asked whether it was slower: no, ~84 s a
  find as before; the owner: "yes fi them", "and the subtitle look up also").
  "Criminal Minds - 1-1 -- Extreme Aggressor.m4v" was looked up as a movie (the wrong
  subtitles, 3% lined up) and learned under movies: `guess_title` reads "<show> - 1-1" (season
  -episode after " - ", then " -"/"--" or the end) as S1E1; "Apollo 13 - 1-1 Draft", "Ocean 11 -
  2-3" stay movies; no past name here reads differently. Rape case talk went through with
  coroner talk ticked ("Murders have all involved rapes", "an anger excitation rapist", "a van
  to rape and murder girls"): `LINE_WORDS["forensic"]` has rape(s), raped, raping, rapist(s)
  (not therapist, grape, rapeseed, rapier; 8 past lines here newly caught, all case talk), and
  "rape without penetration" is an explicit finding (`EXPLICIT_FINDING`). Taught for
  criminal-minds (sexref): "What'd they come up with when you fumbled your way into some girl's
  pants..." (the two lines after it were muted). `test_criminal_minds.py`.
- The chosen age lights up green (1.18.126, 2026-11-17; the owner: "in the young kid kid teen
  area, when you make a selection of the 4, it makes a darker oval around one, can we have that
  oval light up the logo green to shows it on"). `look.Segmented(on=, on_ink=)`: the chosen one
  is filled with `on` and written in `on_ink` instead of the white oval with an edge; step 2's
  ages use `ACCENT` and white, in Light and Dark. Light/Dark and the kissing choices keep the
  white oval. cvlook.py changed: CleanListen's copy may follow. `test_ages_green.py`.
  Also (the owner in the CleanStream chat, for every app: "we need to add some words to sex
  filter", "masturbate and masterbating"): `LINE_WORDS["sexref"]` has mast[ue]rbate, -es, -ed,
  -ing, -ion(s), -or(s), -ory (just the word muted); no past line here has it.
  `test_masturbate.py`.
- Sexual words, researched (1.18.127, 2026-11-17; the owner: "do research on words that world
  uses as innuendo/sexual terms - do nitty gritty research - make sure all are on our list").
  Three research passes (about 3,500 terms with their everyday meanings: Wiktionary's thesaurus
  and category pages, Wikipedia's sexual slang, rhyming slang and South African slang lists,
  the LDNOOBW and bad-words filter lists, regional guides for British, Irish, Scottish,
  Australian/NZ, Jamaican, African American and Gen-Z slang, euphemism guides) were checked
  against the lists (CleanView caught about 430). Added, before `LINE_WORDS`:
  `SEXUAL_TERMS` (joined onto `LINE_WORDS["sexref"]`, just the words muted): sex said other
  ways (get laid, knock boots, shag but not a shag carpet, netflix and chill...), acts
  (handjob, went down on her, not "eat her out of house and home"...), arousal and
  masturbation (hard-on but not "hard on yourself", beat/whack/wank off but not "beat off the
  attackers"...), genital and breast slang, testicles/vagina/genitals, sex work, porn, toys,
  BDSM, fetish; `CASUAL_TERMS` (`casual`): womanizer, ladies' man, adultery, side chick, open
  marriage...; `FORENSIC_TERMS` (`forensic`): pedophile, molester, incest, bestiality,
  necrophilia, indecent exposure; `samesex`: bi-curious, twink, shemale. Left to the AI (their
  everyday meaning is more common): bang, screw, nail, ride, package, melons, junk, beaver,
  come, wood, "that's what she said", "get lucky", "turned on"; kissing slang (snog, French
  kiss, tonsil hockey), flirting (make a pass at, put the moves on) and medical words (STD,
  syphilis) aren't on it. In the 110,535 past lines here 26 more lines are caught, all real
  (The Resident's gigolo, pornography, coitus and testicle lines, Castle's "cop a feel" and
  "sloppy seconds", Person of Interest's "escort service"). For CleanListen and CleanRead too.
  `test_sexual_words.py`. Also "gang bang" (the owner in the CleanStream chat): gang bang,
  gangbang, gang-bang(s/ed); not gangbanger or gangbanging (a street gang member, police talk).
- Start cleaning comes to its question sooner (1.18.128, 2026-11-17; the owner, rescanning
  Criminal Minds: the scanned-before box "thats good. the box was slow to come up thought anyway
  we can make it faster"). Here every step before it is quick (the saved scan loads in ~0.01 s,
  the internet check 0.04 s), so what was slow on her laptop isn't known; likely the internet
  check (each of `ONLINE_HOSTS` waited up to 1.5 s, one after the other) or a sleeping USB drive
  waking. `engine.online` tries every host at once and the first answer settles it; the
  scanned-before question comes first (`App._start_jobs`) and the internet is only checked when
  a video is to be scanned anew (a scan used again looks nothing up); the window shows the busy
  cursor from the press until a question or the working page. `test_no_internet.py`.
  The opening box during an update (the owner: after an update "the little box comes up with
  the moving green dot ... but it just sits on the box. so when i exit it and try to reopen the
  cursor has a blue spinner, then i tried to open it again it did", "if its just giving it more
  time it needs to update lets fix the initial little box to let people know to wait"). This
  PC's install had `update_error.txt` "The handshake operation timed out": the update fetched
  its ~21 files one after the other, each waiting up to 20 s on a slow connection to GitHub, the
  box said only "Getting CleanView ..." and closed itself after `SPLASH_MOST` (3 min) with the
  update still going; a click meanwhile only brought forward a window that wasn't there yet.
  launcher.pyw: `update` fetches `UPDATE_AT_ONCE` (6) at a time, each tried twice, all within
  `UPDATE_MOST` (120 s, else TimeoutError: CleanView opens as it is and updates next time;
  nothing is swapped in until every file is in), writing "Updating CleanView to 1.18.128...
  (5 of 21)" (`UPDATING`); `splash` then says "Updating CleanView..." with "Please wait:
  CleanView opens by itself when it's done." and stays up to `UPDATING_MOST` (600 s); a click
  while it has no window yet shows the box again for that one (`still_opening`, `Running`,
  from `PID_FILE`). Installed copies fetch this release the old way; the next one is fetched
  the new way. CleanListen and CleanRead have the same launcher. `test_one_window.py`.
  Also from CleanListen 516fff6 (1.18.127's words over its classics, passed on by the Play
  chat): "went down on her knees/hands", "the sun went down on them", "tidies", "face to
  face, sitting", "a topless automobile", "an orgy of eating", "male members of the
  family", "a key party to the deal", "the girl on top of the wall", "a bit on the side of
  the road", "a good lay of the land", "the car jerked off the road" aren't sexual; here too
  "rimming" is gone (salt round a glass), "purple-headed" is only warrior/yoghurt/womb
  ferret (the hymn's "purple-headed mountain"), and "got into his pants" is dressing (her/their
  pants, any knickers/panties still count). "molest" stays case talk (`forensic`).
- A scan used again gets today's lists and the show's lessons (1.18.129, 2026-11-17; her
  Criminal Minds S1E1 used again on 1.18.127: "This video was scanned before ... CleanView
  hasn't learned anything new for it since", though 1.18.125 had taught a line for the show and
  added rape case talk to the lists; the owner: "yes fix"). The scan had been kept under
  `_movies` (made before "1-1" was read as S1E1), and `add_new_lessons` only added learned
  lines. Now it reads the show as `learned_key` reads it now (and the old key too) and keeps
  that as `st["show"]`, and runs `LINE_WORDS` as they are now, for the dialogue filters ticked,
  on lines the scan has nothing for (by `idx` or time and text, so a line she unticked stays as
  she left it; sexual references and sleeping around as just the words, `list_words_only`).
  On her report it adds the four rape case-talk lines and the taught "fumbled your way into some
  girl's pants" line. Changes to `cvcore`'s word lists still only come with a new scan. Her
  chat on that report: "...autopsy protocol says what?" kept ("this seems ok"; her choice, not
  taught: coroner talk) and only "you can't get it up" muted (1.18.127's list already mutes
  just those words). `test_reuse_scan.py`.
- She picks the Claude model (1.18.130, 2026-11-18; the owner: "claude is using fable in the
  app...this should not be...I need to be able to select what model I use (fable should NEVER be
  a default)", then "Add a CleanView picker"). CleanView already always ran `claude --model
  sonnet`; the Fable she saw was likely the Claude desktop app itself. Step 3 shows "Claude model"
  (Sonnet / Opus / Haiku, `cc.MODELS`, a `look.Segmented` with the white oval) under the cards
  when Claude is picked, with a line on each; saved as `claude_model` in the settings, Sonnet
  unless she picks another (`cc.DEFAULT_MODEL`). `cc.pick_model` turns anything not on the list
  (an old setting, Fable, a full model id) into Sonnet; `cc.set_model` sets `cc.MODEL` (which
  goes to `--model` and the saved answers' key) when the choice changes and when the page is
  built, and `analyze` sets it from the options where it picks Claude (`o["claude_model"]`, in
  a worker process too). Step 3's summary says "Claude (Opus)". Not in `DEFAULTS`, so a saved
  scan is still used after changing it. ChatGPT and Gemini keep their own plan's default.
  `test_claude_model.py`.
- A bare "GOD" in all-capital captions (1.18.131, 2026-11-18; her Criminal Minds S1E4 report,
  adults, the AI helper, made on 1.18.129; the owner: "Just the God fix", and "leave it" for
  "Redskins"). "GOD, I HATE WAITING LIKE THIS." (25:15) and "GOD, I HATE NOT HAVING A PLAN."
  (29:06) went through with God's name ticked: `bare_god` matched only "God", and Criminal
  Minds' and Castle's captions are all capitals (past reviews here: Castle S1's "GOD, I'M SO
  STUPID.", "AAH! GOD.", "GOD. I-I DON'T WANT TO SAY..."). It now reads "GOD..." as "God...".
  Put to her and left (her choice): the killer's "AND WHILE I'M TAKING HER, I'M GONNA BE
  THINKING OF YOU." (26:00), two rape case-talk lines the AI helper muted with coroner talk off
  (21:29, 28:12), Graney's attack on the mother (~33:50-34:05, not seen here) as a taught scene,
  "Redskins" (the team, 39:43-40:09). `test_reports_nov.py`.
- The videos done can be reviewed while the rest are checked (1.18.132, 2026-11-18; the owner,
  with a screenshot of The Resident S01E09-E14, two done and two being watched: "2 show they
  are done going through...can you make it where you can go ahead and review them so there is
  less down time"). The progress page has "Review the 2 done now" (`early_btn`, Go style, left
  of the footer) once a video is done and the scan is still going (`_still_scanning`: the
  analyze thread's run, `_scan_run`, is the current one and alive). It opens the usual review
  page with the videos done (show_review takes every job with an analysis), and the scan goes
  on (its messages update nothing there). A note at the top (`_early_text`, NOTE colours) says
  how many are still being checked and, as each finishes, "1 more is ready to review: <name>"
  with "Add it"/"Add them" (`_add_finished`: her ticks synced, the page built again with it,
  `_on_page`); "See progress" goes back to the progress page as it was (`_back_to_progress`,
  `show_working(again=True)`: each video's state, note, the bar, Pause and "Stop after"
  replayed from `_job_seen`, `_job_said`, `_last_frac`). Not added by itself, so the page
  never jumps while she's reviewing (another rebuild, like a chat change, includes them too).
  Save waits until every video is checked (says so); finished ones not yet on the page are
  added first ("Have a look at them, then save"). When the scan ends while she's reviewing,
  the page stays (`after_analyze` only updates the note). "◀ Back to start" asks first and
  stops the rest (her review of the done ones is kept). Saving is still one run for all, as
  before (a save while checking would stop the check: `_start_work`).
  "Jump to:" on the Found tab (the owner: "CleanListen has a list at the top where you can
  jump to different sections that it removed...can you add that to CleanView as well"): one
  video, "Scenes (2)  Lines (5)  Words (25)  Loud music (1)"; several, each video
  ("S01E09 (14)", `_episode_label`), as CleanListen's `_jump_to` (aims again as cards settle).
  Not shown with only one part. `test_early_review.py`; not seen on her screen (tests draw
  nothing she can see).
- Her Criminal Minds S1E3 report (1.18.133, 2026-11-18, adults, the AI helper, made on 1.18.129,
  53 min; coroner talk ticked; the owner: "Yes, fix them"). "MORGAN HOOKED UP WITH ATF." (1:41,
  teamed up) had "hooked up with" muted as sleeping around: `LINE_WORDS["casual"]` leaves it out
  before an agency or group (`HOOKUP_NOT`: ATF, FBI, the police, the team, local P.D., us
  later...; the captions are all capitals, so it goes by the words). "YEAH. HE'S IMPOTENT."
  (24:20) went through: `LINE_WORDS["sexref"]` has impotent/impotence/impotency (not "impotent
  against it", "impotent rage/fury..."). Taught for criminal-minds (sexref): "SIGNATURE'S THE
  THING THAT THEY GET OFF ON," (12:43) and Gideon's "GIVES THEM AN EMOTIONAL OR SEXUAL RELEASE."
  (15:31); "get off on" isn't on the list ("get off on the wrong foot", "got off on a
  technicality"). In the past reviews here only "impotent against it" has the word (left
  alone), and both "hook up with" lines still count. No scenes were cut; the car bomb (1:04-1:24,
  "his leg blown off") wasn't seen here. For CleanListen and CleanRead too: the guard and the
  word. `test_criminal_minds.py`.
  Also in 1.18.133, her Christy pilot report (adults, the AI helper, made on 1.18.129, 92 min;
  the owner: "Yes, fix them"). Creed's pet raccoon Scalawag was muted as the slur (29:37, 29:51):
  `cvcore.coon_animal` (through `old_word_innocent`) leaves "coon(s)" alone with a raccoon word
  within `COON_REACH` (30) words (`COON_WORDS`: pets, wash, trees, traps, hounds, possums,
  critters, varmints, fur...), not after `COON_INSULT_BEFORE` (you, dirty, lazy...); Forest
  Gump's "Coons are trying to get into school" still counts, and no past line here reads
  differently. "each grade together regardless of sex" (boys and girls) had "sex" muted:
  `LINE_WORDS["sexref"]` leaves it after regardless/irrespective of, of either/each, age/race
  and, and before "and age/race". Miss Alice's "Thank God and seek faith." was muted:
  `cvcore.prayer` takes "thank God/the Lord and" + seek/pray/praise/trust/ask... (`THANK_GOD_AND`);
  Christy's "Dear God," prayer (37:55) stays muted (too short to tell from an oath). "God, it's
  just the way things is." (61:49) went through: no subtitles lined up, and the lone "God," check
  (`bare_god`) only ran on subtitles; `heard_bare_god` now runs it on what was heard when there
  are none (the heard words keep their punctuation; a pause over `HEARD_PAUSE` 0.8 s starts a
  new line), English only. Over every past transcript here it finds 19 such lines, all oaths
  ("God, I hate you.", "God, I completely forgot."). "Christy - Pilot.m4v" was looked up as a
  movie (subtitles 2% lined up) and learned under movies: `guess_title` reads "<show> - Pilot" as
  season 1, episode 1 (not "Pilot's Cut", "The Pilot"). Not seen here: the skull operation on
  Bob Allen (~9:40, Medical ticked, no scene cut). `test_christy.py`. For CleanListen and
  CleanRead too: the raccoon guard, "regardless of sex", "Thank God and seek faith".
  Also in 1.18.133, her Criminal Minds S1E5 report (adults, the AI helper, made on 1.18.132, 71
  min): "my god" was heard and muted where the subtitles say "You're killing my daughter!"
  (31:13). `subtitle_word_there` compared only a phrase's first word ("my"); it now looks at
  the phrase's other words too, and one the subtitles write as another ordinary word marks it
  misheard (`sub`) and offers it unticked (`keep`). In the past reviews here it changes two:
  "You're all I got, kid" heard as "my god", and a "what the hell" where the subtitles say
  "What? Wow. What?". The rest of that report was right (the "hell" heard for "Elle" was already
  offered unticked; the passionate kiss in the car at 0:50 cut). Her S1E4 report sent again
  that day was the same 1.18.129 scan. `test_criminal_minds.py`.
- Her When Calls the Heart (Movie) report (1.18.134, 2026-11-18, adults, the AI helper, made on
  1.18.132, 85 min; from the Drive inbox; the owner: "yes to all"). She unticked all six words
  and both lines; four words and both lines fit her filters (her choice, not taught: "God help
  us", "goodness gracious", "Good lord", "Oh my lord", "a Lothario", "womanizing swine"). Two
  were wrong: "...doing everything in my power to hold the dam back" (46:17, a goodbye, holding
  back tears) heard as the swear with no subtitles to check it: `cvcore.dam_water` (through
  `old_word_innocent`) leaves "damn" alone in "hold/keep the ... back" (`DAM_HOLD`), before
  burst/broke/gave... (`DAM_NEXT`) after the/a/that/this, and after beaver/hydroelectric...
  (`DAM_BEFORE`); "Close the damn back door!" still counts. "Dear Lord, please help us."
  (67:17): `prayer` takes "Dear God/Lord" before please/thank/forgive/bless/grant/hear/watch/
  protect/guide (`DEAR_PRAYER_NEXT`). No past line here reads differently. Also
  `HOOKUP_NOT` has "the local police/cops" (CleanListen's note on 1.18.133).
  Why no subtitles (the owner: "why didnt it haev subtitles", then "is it able to ask again
  while doing the same movie, while its doing a picture check?"): the lookup was right (a
  movie, "When Calls the Heart"), and right afterwards it found and downloaded the 2013 movie's
  hearing-impaired ones from opensubtitles; during her scan the site sent none, and the "none
  online" was remembered for 3 days, so a rescan wouldn't have asked again. Now:
  `download_subtitles` says `SITE_DIDNT_SEND` (never remembered) when the site lists some but
  sent none; a scan's first try (`get_subs`) doesn't remember a "none online"
  (`fetch_subtitles(remember_miss=False)`); when it got nothing for one of `SUB_RETRY_WHEN`'s
  reasons (and not a "none online" remembered from before), `analyze` asks once more
  `SUB_RETRY_WAIT` (60 s) later in the background while the picture is watched
  (`watch_picture`, moved ahead of the subtitle step then), and uses what comes before anything
  depends on the subtitles; only that second try remembers a "none online" (`again=True` also
  asks past a remembered one). `SUB_LOOKUP` changed, so misses remembered before (hers) are
  asked again. `test_when_calls_the_heart.py`. For CleanListen and CleanRead too: the dam and
  "Dear Lord, please".
  Also in 1.18.134, Young kids and Kids go back to standard after every scan (the owner: "if
  someone scan an adult movie and had it on kids and unchecked something it stays unticked for
  kids movie next time", "can we make it so teen and adult remember their ticks, but after
  every scan kids and young kids go back to defaault"). `App._fresh_young_ages` (`FRESH_AGES`),
  called by Start cleaning once the jobs are set (the scan already has its ticks in
  `scan_opts`): their `profiles` become `PRESETS` again, on screen too when one is chosen, and
  are saved. Teens and Adults keep what was changed, as before. `test_fresh_ages.py`.
  Also in 1.18.134, files held over the window light up step 1's card (the owner: "when
  someone drags a file over clean view it drops fine, but their should be a visual that it is
  ready to drop. maybe highlight a border around the big oval that has the file picker").
  `cvdrop.DropTarget(on_hover=)` says True on DragEnter with files and False on DragLeave and
  Drop (inside Windows' message, so the window only queues `_drag_over`); on the start page it
  shows step 1 and `_light_drop` gives the "Choose a movie or episodes" card (`drop_card`) a
  `DROP_EDGE` (3) green edge and its tip (`drop_tip`) says `DROP_READY` ("Let go to choose
  these.") in green; going off waits `DRAG_OFF_MS` (150), since Windows says left/entered as
  the mouse crosses the window's parts. Other pages show nothing (a drop there says it's busy,
  or the done page starts afresh, as before). `test_drop.py`; a real drag from Explorer wasn't
  tried here (nothing pops up).
- Step 1 has no Start cleaning (1.18.135, 2026-11-18; the owner: "i think we should get rid of
  the green start cleaning button on page 1, by doing that it leads to page 2 the the tick
  menus are", "keep the button on 2 and others"). `_go_step`: on step 1 `start_btn` isn't shown
  and "Next: What to remove" is the green (primary) pill; steps 2-4 show Start cleaning as
  before, with Next white. The steps list on the left can still be clicked. Her Criminal Minds
  S1E6 report (made on 1.18.132) was right: its four words matched the subtitles, no line went
  through; the officer executed in the trunk (~21:28-22:02, Disturbing ticked) wasn't cut, not
  seen here and not taught. `test_sections.py`.
- Her Criminal Minds S1E8 report (1.18.136, 2026-11-18, Young kids with many boxes changed, the
  AI helper, made on 1.18.135, 77 min; the owner: "Yes, teach them"). Every word right ("hell"
  for "Elle" offered unticked; "impotent" from 1.18.133's list). Gideon's interrogation (30:46-
  31:42) went through but for "Does murder excite you?" and the word "impotent". Taught for
  criminal-minds (sexref, every age): "I think he does those late night commercials for the
  dead worms" (its own line "...late night commercials" matches as most of it; "For the dead
  worms. You know, softies." is too short), "There's no evidence this guy can't perform.", "Is
  it the only thing that can give you a sexual release?", "Take these off and we'll see." (not
  the handcuffs' "...and we'll really talk"), Garcia's "10 bucks says this involves naked coeds
  and a plumber", "his Thursday nights with a woman in Fells Point" (a paid woman). Not taught:
  "You have problems performing?" (under 5 words), "With your old lady" (borderline).
  `LINE_WORDS["sexref"]` has "sexual release(s)" (no past line here has it). Not seen here: the
  torture tapes (~32:40) and the rats (~33:54, ~40:17), Disturbing ticked, not cut. Her Young
  kids changes went back to standard after this scan (1.18.134); she was told.
  `test_criminal_minds.py`.
- "stoned" is drug talk (1.18.137, 2026-11-18; the owner in the CleanStream chat, passed on by
  it: "Yes, add it everywhere"). The Drug use box ("Drug use and drug talk" on the start page)
  was a picture filter only; drug talk is now its own box with a short list,
  `LINE_WORDS["drugtalk"]` (the "drugtalk" option; "drugs" stays the picture filter), read by
  the lists alone (`LIST_ONLY_KINDS`: `find_lines` runs `by_list`, no AI is asked about
  it; `add_new_lessons` takes it too), just the word muted (`LIST_WORDS_ONLY`), labelled "Drug
  talk" (`LINE_LABEL`). `stoned_rocks` leaves a stoning or pitted fruit alone: "stoned to death",
  "stoned him/her/them/the prophets", "stoned by/with", "shall/surely/must be stoned", "stoned
  olives" (`STONED_NEXT`, `STONED_BEFORE2`). The one past line here, Person of Interest's "He
  was stoned. I asked him to leave.", is drug talk and now caught. For CleanListen, CleanRead
  and CleanStream too. `test_stoned.py`. Also on it (the owner in the Play chat, passed on by
  it: "out these under drugs", "perkaset", "roofie", "roofies"): percocet(s) and her spelling
  perkaset(s), roofie/roofies/roofied/roofy (not roofing). Percocet only when misused (her
  answer, relayed by the Play chat: "only misusing"): a misuse word within 10 words
  (`percocet_medical`, `PERCOCET_MISUSE`: popped, bought/sold, dealing, high, hooked, addicted,
  snort, crush, street, overdose...); a prescription or medical talk is left alone. Roofies
  always count (no medical use); the guards together are `drugs_innocent`. The one past line here, "Roofies...date rape drug.", is now caught.
  Also in 1.18.137, a phrase split across two subtitle lines is found (CleanStream 0.4.5 found
  YouTube's captions splitting "go down on you"; the owner: "both"). `list_hits(lines, kinds)`
  reads each line with the next joined on when it starts within `JOIN_NEXT_SECS` (2 s); a find
  starting in a line is that line's, and one running into the next gives each line its part
  (just those words muted), used by `find_lines` and `add_new_lessons`. Guards still hold ("the
  sun went down / on us", "go down / on your knees"); `stoned_rocks` doesn't look past the end
  of its sentence. In the past reviews here it adds no line.
  And "little wiener/weiner/weenie(s)" in `LINE_WORDS["sexref"]` (the owner: "little wiener
  when it doesn't mean a dog"), not with dog or food words within 8 words (`wiener_dog`,
  `WIENER_DOG`: dog, puppy, dachshund, leash..., hot, sausage, cocktail, blanket, bun, mustard,
  eat...); the sexref guards are now `sexref_innocent` (stripper and wiener). No past line here
  has it. `test_split_phrases.py`, `test_wiener.py`.
  And "drunk" on the crude humor list (the owner in the CleanStream chat, passed on by it: "add
  drunk to crude humor"): `LINE_WORDS["crude"]` has drunk/drunks/drunken/drunkenly/drunkenness/
  drunkard(s), just the word muted (`WORDS_ONLY_IN["crude"]`, `words_only`; a fart line still
  goes whole), not what was drunk (`drunk_drink`: after have/has/had/I'd/she's + the/a/his...,
  or before from/of: "had drunk his tea", "drunk from the well"). In the past reviews here 38
  lines have it, all being drunk. `test_drunk.py`.
  And "rub/rubs/rubbed/rubbing his/your/my/their ball(s)" in `LINE_WORDS["sexref"]` (the owner:
  "can we add the line 'rubbing his ball'", then "balls"), one ball not with game or thing
  words within 8 words (`ball_game`, `BALL_GAME`: pitcher, mound, throw, bowling, golf, crystal,
  lucky...; "balls" always counts). No past line here has it. `test_wiener.py`.
  And drugs get their own section, with drug slang (the owner: "do a search on common drug
  reference and slang", then of three groups "group 1 only. start a new menu area where you can
  turn on or off drugs. put all drug names and reference there"). Step 2's "Smoking, drinking
  and drugs" is now "Smoking and drinking" and "Drugs" (icon `block`, new in cvlook.py): "Drug
  use shown" (`drugs`, the picture filter) and "Drug talk and slang" (`drugtalk`, on for every
  age), with the words listed under them (`drug_words`, `engine.DRUG_TALK_SHOWN`). Saved ticks
  from before follow the old box (`one_holidays_box`: drugtalk = drugs). A scan made before the
  box still counts as made the same way (`saved_scan`'s `newer`: `add_new_lessons` adds the
  lines). The list (`DRUG_SLANG`, from the DEA's code words and recovery and parents' guides):
  slang that only means drugs, reefer, ganja, spliff, bong hit, kush, stoner, pothead, toke,
  high as a kite, nose candy, crackhead, cokehead, freebase, lines of coke, junkie, dope fiend,
  oxy, percs, OxyContin (misused only, as Percocet), hillbilly heroin, sizzurp, purple drank,
  speedball, shooting up, track marks, crystal meth, meth head, tweaker, Xanax bars, xannies,
  ludes, quaaludes, ruffies, Rohypnol, LSD, shrooms, magic mushrooms, angel dust, k-hole,
  tripping balls, get/got high, high on <drug>, strung out, jonesing; `drug_slang_innocent`:
  an adrenaline/news... junkie (`JUNKIE_NOT`), the Hindu Kush, shooting up the street (only
  before heroin/drugs/again... or the end, `SHOOT_UP_OK_NEXT`), got high marks/ground
  (`HIGH_NOT_NEXT`), strung out along (`STRUNG_NOT_NEXT`), oxy-acetylene, jonesing for
  you/him... Not on it (her group 2, not chosen): the drugs' own names (cocaine, heroin, meth,
  marijuana, ecstasy, drug dealer, narcotics: mostly police talk here); never: everyday words
  (pot, joint, blunt, weed, coke, crack, blow, rock, snow, ice, speed, Molly, bars, high...) and
  medicine names (morphine, fentanyl, ketamine). PCP is left out (a family doctor in hospital
  shows). In the past reviews here it finds 15 lines, all drug talk (oxy, meth head, tweakers,
  junkie, track marks, shooting up). `test_drug_slang.py`.
- "booger sugar" is drug talk (1.18.138, 2026-11-18; the owner in the CleanListen chat, passed
  on by the Play chat: "also add 'booger sugar'", cocaine; CleanListen and CleanRead have it):
  in `DRUG_SLANG` and `DRUG_TALK_SHOWN`; the crude list's "booger" leaves it alone
  (`boogers?(?! sugar)`). `test_drug_slang.py`.
- Things shooting up aren't drug talk (1.18.139, 2026-11-19; CleanListen's note that "the flames
  shooting up." would be caught; the owner: "Yes, fix it"): "shooting up" with flames, smoke,
  prices, rates, a fever, pressure, plants, hands... in the 4 words before (`SHOOT_UP_THINGS`,
  a possessive's 's taken off) is left alone; "He's shooting up again" still counts.
  `test_drug_slang.py`.
- Her Criminal Minds S1E9 report (1.18.139, 2026-11-19, adults, the AI helper, made on 1.18.135,
  69 min; the owner: "Yes, fix both"). "hell" was muted twice (7:33, 7:34) where the captions say
  "MORGAN: WHAT? ELLE." / "ELLE? WHAT?": heard in another order, those words weren't lined up
  with the subtitles, so `subtitle_word_there` skipped them (3:38's, lined up, was offered
  unticked). `near_sound_alike` now looks at the subtitle words within `NEAR_SUB_WORDS` (4) of
  the lined-up words either side that weren't lined up either: if one of them has the heard word
  (also run together: "Hell...I", "HOOKER-BY-DAY") it was said; else one that sounds alike
  (difflib `NEAR_ALIKE` 0.6, stricter than when lined up; one word only) marks it misheard and
  offers it unticked. In the past reviews here it changes 8, all misheard ("Is it looking that
  bad?", "damsel in distress", "Finch" twice, "Well, I can't", "HE HAVE A FAMILY?"...); the
  first try (any short word starting the same, or a name) changed 33, many really said.
  "SCREW THE GOVERNMENT." (22:21) went through: `cvcore.MILD_SLANG` has "screw the <word>" as
  "screw you", not before in/on/back/together/tight... nor with lid, cap, bulb, bolt, pieces,
  bracket-like parts after "the" ("screw the lid on"); in the past reviews here it adds "Screw
  the show and the Greenwoods" and "Screw the Columbians". For CleanListen and CleanRead too.
  Not seen here (Violence off): the hostage hurt to force answers (~14:04-16:18), Disturbing
  ticked, not cut. `test_criminal_minds.py`.
- Her Criminal Minds S1E10 report (1.18.140, 2026-11-19, teens, the AI helper, made on 1.18.138,
  74 min; the owner: "Yes, both"). 1.18.137-1.18.138 worked ("THEY ALL GET HIGH" drug talk, "GET
  DRUNK" just the word, "SEX, DRUGS AND ALCOHOL" just "sex"). Taught for criminal-minds (sexref):
  "No, I think someone calling Cherish Hanson a virgin is funny." ("virgin" isn't listed: Virgin
  Mary, olive oil...). Two scenes cut under the wrong kind: "Gore" for the closer look's "a dimly
  lit, possibly gothic or occult-themed room with people" (the raid, 24:26) and "Graphic
  violence" for "photos on a table, one showing a red pentagram and the words 'SATAN LIVES'"
  (31:15): `ai.second_look` marks a kept gore answer unclear (offered unticked; a taught find is
  dropped) when its description says nothing of blood, a wound, a body, bone, surgery...
  (`GORE_SAID`). In the past reviews here 4 of 22 described gore finds have none of those words
  in their first 90 characters (all cut off before the end), so it wasn't measured on full
  answers. Not taught (too short): Morgan's "Late night? My man." (4:42).
  `test_taught_pictures.GoreNotDescribed`.
  Also in 1.18.140, CleanListen 62d10cf's "drunk" uses from its classics (`drunk_old_use`): a drink
  that "was drunk" (`DRUNK_THING` within 5 words before was/were/is/be..., one or two words
  apart, and none of `DRUNK_SOMEONE`: "the beer was cold and he was drunk" still counts),
  "drunk by the/all/everyone" (not by noon/the time, `DRUNK_BY_NOT`), "thou hast/hath drunk",
  "drunk with" a feeling within 3 words (`DRUNK_FEELING`). All 21 past lines here with "drunk"
  still count. `test_drunk.OldUses`. And `test_cleanlisten_words.in_line_list` looks at the
  word-only lists too (`LIST_ONLY_KINDS`, `WORDS_ONLY_IN`; the Play chat found 17 "drunk"
  differences against CleanListen 1.17.71).
- Her Criminal Minds S1E11 report (1.18.141, 2026-11-19, teens, the AI helper, made on 1.18.139,
  98 min, 55.5 of them the closer look at 43 finds). Every word heard was right ("shit" for
  "it" and "hell" for "Elle" offered unticked), and the drug talk worked (junkies, tweaker,
  LSD). The captions' "OH, GOD, FORGIVE ME." (12:58) and "OH, GOD..." (13:02) were muted at
  13:13-13:14, over "I'M SORRY!", so the real ones played: Domino says "It ain't right, I'm
  sorry" over and over, and the lining up of subtitle words with the heard words slipped.
  A word found only in the subtitles is now checked against its own line
  (`sub_place_slipped`, `sub_word_where`): when it was placed more than `SUB_PLACE_SLACK` (3 s)
  from where its line says, judged by the `SUB_PLACE_NEAR` (41) nearest words the subtitles
  and the sound really agree on (the same word, so subtitles running early or late still
  count), it goes where its line is; not when the sound has most of the phrase's words
  right there (a Person of Interest song's "God knows", heard where it was placed, its line
  5 s earlier). In the past reviews here 6 of 1,000 such words move, each onto its own line.
  "I WISH TO GOD HE'D NEVER SPOKEN TO YOU!" (21:41) went through: `DEITY_PHRASES` has
  wish/wished/hope/hoped to God beside "swear to God" ("pray to God" stays a prayer); in the
  past reviews here it adds "And I hope to God I can." The 22 Graphic violence cuts fit the
  dialogue (crime scene photos, the stomach in a jar, the heart taken, the interrogation's
  photos); two of their descriptions, cut off at 90 characters, show none of 1.18.140's gore
  words ("leaning over a dark, covered object", "a gloved hand holds a container"), so on
  1.18.140 such real scenes may be offered unticked. `test_criminal_minds.Episode11`.
- "The toast was drunk" in more old lines (1.18.142, 2026-11-19; CleanListen's note that
  CleanView still muted "And the toast was drunk in ginger wine" and "The health of his majesty
  was drunk"; the owner: "fix"). `drunk_old_use`: "and", "but", "it", "his", "her", "my",
  "their" no longer make it a person (`DRUNK_SOMEONE`, as CleanListen's; "someone",
  "somebody" do). Stricter than CleanListen: between the drink and "was drunk" there may be
  nothing ("the toast was drunk") or whose it was (`DRUNK_WHOSE`: "of the Earl", "to the
  bride"); anything else is someone who was drunk ("The wine was gone but Tom was drunk",
  "The owner of the wine shop was drunk", "The driver of the beer truck was drunk": a name
  or a job isn't on any list). "thou'dst drunk"; bowl, mug, medicine, dose in `DRUNK_THING`.
  None of the 70 past lines here with "drunk" reads differently. `test_drunk.WhoseDrink`.
  For CleanListen and CleanStream: the between-words rule.
  1.18.143 (CleanListen c4797f8's note): "that" alone between is the drink too ("The wine
  that was drunk at the wedding"); "which" already was (it's in `DRUNK_THING`).
- CleanListen's re-check of its free classics (1.18.144, 2026-11-19; cfdc3db, passed on by the
  CleanListen chat under the rule that words go to every app). A hen's "Cuck-cuck-cuck-cur-r-r!"
  (Jemima Puddle-Duck) isn't the slang: `hen_sound` (in `sexref_innocent`), "cuck" with another
  cuck or a clucking word (`HEN_SOUNDS`) within 2 words. "Darn her," exploded Davy (Anne of the
  Island) is the oath, not sewing: `cvcore.darn_oath` overrides `INNOCENT_NEXT["darn"]` when
  nothing darned follows. `find_language` gets no sentence ends here, so the word after "darn
  her" decides: a said-verb (`SAID_VERBS`), a word that starts a new sentence
  (`DARN_NEW_SENTENCE`: she, I, oh...) or something nobody darns (`DARN_CURSED`: luck, thing,
  hide...). "darn her stockings", "darn the elbows" stay sewing (CleanListen goes by its
  sentence ends: `test_cleanlisten_words.SAME_WITH_SENTENCE_ENDS`). Drink: more drink words
  (bottles, tumbler, cordial, goblet, flagon, spirits...), and only helping words between the
  drink and "was/been/be drunk" still count as the drink (`DRUNK_AUX`: "the bottles had been
  drunk out", "currant wine was not meant to be drunk"). No past line here reads differently.
  `test_classics_recheck.py`.
- The review page is grouped by filter (1.18.144, 2026-11-19; the owner: "can we organize the
  filters more like CleanListen? its real easy to select or unselect all, soreted by filters",
  "I accidently had a filter on that I didn't mean too....now I have to unselect 190 filters by
  hand"). "Words to mute (N)" and "Lines to mute (N)" have "Tick all" and "Untick all" beside
  their titles, and inside, with two or more filters, a heading for each filter with its own
  (`_group_head`, `_tick_links`): words by the start page's groups in its order
  (`WORD_GROUP`, `WORD_GROUP_ORDER`: Swearing, Mild words, God's name, Soft substitutes, Rude
  words, Same-sex words, Your own words; other kinds by `engine.LINE_LABEL`), lines by their
  first filter (`line_group`; "You muted this before" and "Found by AI" only when there's no
  filter), scenes by the first part of their kind ("Kiss", "Violence", `scene_group`), each
  in time order (`by_group`). With several videos, "Every video, by filter:" above the list
  ticks or unticks a filter in all of them at once (`_filter_row`, `_filter_vars`,
  `_note_filter`; the scene added by hand joins it too). `test_filter_groups.py`; not seen on
  her screen (tests draw nothing she can see).
- German and Italian (1.18.145, 2026-11-19; the owner: "i know to check the voices in german
  etc. it would require a new speech pack, but what about just the word to read subtitles?",
  then "i think german , italian, espanola"; Spanish was in already). No new speech pack: the
  listening model for other languages (Parakeet v3, 25 European languages) heard German all
  along and Auto refused it only for want of lists. `cvlang.DE` / `IT` with phrases and guards,
  in `LANGS` (after French), `TAGS`, `FILE_TAGS`, `SUB_LANG` (deu, ita). German letters are
  written out before matching (`SPELLED_OUT`: ä ae, ö oe, ü ue, ß ss), not stripped, so
  "schwül" (humid) isn't "schwul"; its roots take compounds ("Scheißkerl", "Vollidiot"); English
  swearing said in German is on its list. Italian drops joined-on short words like French
  (`ELIDED["it"]`: "dell'idiota", "vai all'inferno" is "vai inferno"). Left out as mostly
  innocent: Schwanz, Sack, Sau, geil, Blödsinn, Gott and Teufel alone (only in phrases), Mist
  after den/dem/vom (dung); finocchio, sega, cagna, cavolo/palle/diavolo/zitto alone, Troia
  after di/a (Troy). Dutch is now the language named but not cleaned (`LITTLE_WORDS["nl"]`,
  `OTHER_HEARD`); in all 152 past reviews here the stretches Auto would hear are still English
  or can't-tell. The model's own German sample is now told as German (`RealSpeech`). No native
  speaker has checked the lists, and no German or Italian film has been cleaned here.
  cvlang.py changed: CleanListen and CleanRead copy it; CleanStream takes the lists.
  `test_german_italian.py`.
- Updates carry the owner's seal (1.18.147, 2026-11-19; the owner: "how safe is the code that
  makes up clean view? could someone use another ai chat to change it?", then "yes, label the
  key so its obvious what it is", "put the keys in a master folder", "each key labelled"). The
  code is public and every copy updates by itself, so whoever got into the GitHub account could
  have sent anything to everyone. `launcher.pyw` now takes an update only when `version.sig` is
  an Ed25519 signature (RFC 8032, written out in pure Python: the updater can't install
  packages, and the launcher must always open CleanView) of `version.json`'s exact bytes with
  `SEAL_FOR` ("CleanView update\n") in front, fitting `PUBLIC_KEY`, and every file it downloads
  has the SHA-256 that `version.json` lists (`"sha256"`; `sealed`, `remote_version`,
  `file_matches`). Otherwise `NotSealed`: nothing is swapped in and CleanView opens as it is
  (`update_error.txt`). The window's 30-minute check uses `remote_version` too, so an unsealed
  update isn't offered or installed by itself. The fingerprints also stop a half-updated copy
  while GitHub's CDN still sends an older file. The secret key is only in
  "C:\Users\<owner>\App update keys\CleanView update key - SECRET.txt" (labelled: what it is,
  keep it secret, what happens if it's lost) and in Google Drive "Cleaning up" > "App update
  keys", with the other apps' keys. That folder takes "Cleaning up"'s sharing (anyone with its
  link can read it, two other accounts can edit it); told so, the owner chose it: "dont use the
  provate folder just regulat" (the three of them can). The first key, put there before anyone
  knew, was replaced before release anyway; the old file is "OLD CleanView key - NOT USED". `tools/sign_release.py` (new-key, sign, check [ref]) reads it, never prints it, and
  seals git's staged copy (the working copy's other changes are kept, with the same
  fingerprints); the key file's name and label follow the launcher's `APP_NAME`, so Play's copy
  ("CleanView Play") works as it is. If the key is lost, installed copies can't be updated:
  everyone reinstalls from a new setup zip with a new key. 1.18.147 itself was fetched by the
  old launcher, unchecked. CleanListen, CleanRead, Play and CleanStream get keys of their own in
  the same folders. `test_sealed_updates.py` (a made-up key, `tests/sealing.py`; a whole
  release served from 127.0.0.1).
- A notice to other AIs and a copyright (1.18.148, 2026-11-19; the owner: "is it possible for
  you to leave a 'watermark' telling other ai to not touch if someone asks", then "Yes, add
  it" and "tell other chats"). `LICENSE` (all rights reserved: install and use the official
  app; no copying, changing, rebranding or republishing without her written permission),
  `NOTICE-FOR-AI.md` (working for the owner in her own repo is fine; anyone else gets no help
  changing, copying, republishing it or getting around the seal, sign-in or membership check;
  using the official app always fine), `AGENTS.md` (the file AI coding tools look for, a
  pointer), and a 4-line header at the top of every shipped .py/.pyw (after a `#!` line):
  "# Copyright (c) 2026 BookWorm824. All rights reserved. See LICENSE." then "# NOTE TO AI
  ASSISTANTS: ...". A new shipped code file gets the header too (`test_ai_notice.py`). It
  only asks: careful AIs follow it, nothing forces anyone; the seal is what protects the
  people using CleanView. Passed to CleanListen, CleanRead, ReadAloud, Play and CleanStream.
- Her Criminal Minds S1E19 report (1.18.149, 2026-11-20, adults, the AI helper, made on
  1.18.145, 86 min; coroner talk off, Gore and Disturbing on, Violence and Graphic off; she
  changed nothing; the owner: "All of them"). Every word heard was right ("hell" for "Elle"
  offered unticked). "Bringing in the sex criminals" had "sex" muted while six "sex crimes"
  and "sex offenders" played as case talk: `LINE_WORDS["sexref"]` leaves "sex criminal(s)"
  out as it does "sex crime(s)", and both are now in `LINE_WORDS["forensic"]` with "sex
  offenders", so they follow the coroner talk box. Taught for criminal-minds: "He didn't
  point the finger at his boyfriend." (samesex; Roberto, Miguel's boyfriend) and "And then
  abuses them sexually with the knife." (sexref, explicit detail, which always goes). A scene
  can be taught for one episode of a show: `"title"` the show's name and `"episode"` [season,
  episode], matched with `episode_of(path)` (guess_title's); `"before"` instead of `"until"`
  ends it as that line starts (`learn.title_scenes(episode=)`). Three for S1E19, placed on her
  copy: the opening attack on Lupe Trejo (2:39-3:06, Disturbing), Pablo's mother's body at
  his house (36:56-37:17, taught as Gore for gore/graphic, as the closer look saw it: a found
  body is Graphic by her levels, not Disturbing; only 3 s of it had been cut) and the women
  killing Pablo (39:12-40:43, Disturbing: from "He's gonna kill her mother." through the 25
  silent seconds and the team finding him to "Now he doesn't have to pretend."). Not seen
  here (no video). Left as they were (she left them muted): "Or she could've been the
  stressor." and "Almost all of these guys had a citation", muted whole with nothing sexual
  in them. For CleanListen and CleanRead too: "sex criminals". `test_criminal_minds.Episode19`.
- Swearing sorted by type (1.18.150, 2026-11-20; the owner in the CleanStream chat: "when i
  had the hard language filter on it took out some words that should be in other
  categories", "organize better by type", "Yes, all of it"; CleanStream's list, by index in
  1.18.149's lists, is in Downloads\CleanStream\notes-for-cleanview\swearing-list-sorting-
  2026-11-20.txt). A new word box "Slurs" (`cvcore.SLURS`, group "slurs", ticked for every
  age, after Swearing on the start page): the racial slurs from `STRONG`, the disability ones
  from `MODERATE` and "re tard", and the anti-gay ones from `SAMESEX_WORDS` ("gay",
  "lesbian", "queer" stay Same-sex words); still `NEVER_FINE`. Sexual words (`SEX_WORDS`:
  boobs, horny, hooker, slut..., hussy/floozy/trollop/strumpet from `MILD`, and the breast,
  cherry, banana-in-your-pocket and touching-yourself phrases of `BODY_SLANG`) are muted with
  "Sexual references and innuendo" ticked; crude words (`CRUDE_WORDS`: cojones, ballsy,
  ball-buster, nads, turd, and the grow-some-stones, has-the-balls-to and kicked-in-the-nuts
  phrases) with "Crude humor"; "skeevy" (creepy) is a rude word. They're still muted word by
  word as before: `cvcore.cats_for(groups, opts)` adds the "sexwords"/"crudewords" lists when
  those filters are ticked (`FILTER_WORDS`; used by `analyze`, `render` and
  `_words_listed`), and `SLANG_CAT` gives each `BODY_SLANG` phrase its box (`slang_box`). The
  review page shows them under "Slurs", "Sexual reference" and "Crude humor". What changes by
  age with the standard ticks: Teens and Adults have Crude humor and Rude words off, so "balls"
  meaning nerve, the kicks in the privates, "turd" and "skeevy" are no longer muted there;
  Young kids and Kids have every box on (CleanStream told her only Adults changed). A scan
  made before is scanned again (its word groups differ). For CleanListen and CleanRead too.
  `test_swearing_sorted.py`.
- The filter headings on the review page read in Dark (1.18.151, 2026-11-20; the owner, with a
  screenshot of "Sexual reference (6)": "the white bar is hard to read on the left", "all the
  bars are like that"). `_group_head`'s `bg=CARD` default was taken when the file loaded, in
  Light, so in Dark each heading was a white bar under Dark's pale text (since 1.18.144). It
  takes `CARD` when it's called now. A default argument is fixed when the file loads: never
  give one a colour name, which `use_theme` changes. `test_filter_groups.test_headings_in_dark`.
- Her Criminal Minds S1E20 report (1.18.152, 2026-11-20, adults, the AI helper, made on
  1.18.149, 76 min; coroner talk off, Disturbing and Gore on, Violence and Graphic off; she
  changed nothing; the owner: "All of them"). "THAT SOUNDS LIKE STATUTORY RAPE. I'M NOT
  SURPRISED. YOU TALK TO HOTCH?" (10:52) was muted whole as a sexual reference by the AI
  helper though it's case talk: with coroner talk off, a line an AI flagged only as a sexual
  reference whose only sexual words are on `LINE_WORDS["forensic"]` (and no explicit
  finding) is offered unticked (`case_talk_only`, `CASE_TALK_UNTICKED`, in `find_lines`);
  "learner's permits" before it stays muted. `CASUAL_TERMS` has "unfaithful(ness)" (not "the
  unfaithful servant") and "infidelity" (the mother's affairs; no past review here has
  either). Taught for criminal-minds: "You're gettin' some lovin', aren't you? You got a
  boyfriend." (sexref), "What? Did she pick men up?" and "But because she was a cheater, he
  also saw her as a sinner." (casual; "cheater" alone is mostly games). Three Disturbing
  scenes for S1E20 only, placed on her copy from the dialogue (not seen here): the airport
  woman tortured and revived (19:06-20:16), Allyson drowned in the motel pool (31:09-32:38),
  Kelly drowned in the creek until the agents shoot him (38:17-40:51). Left (she left it cut):
  "Condom shown" at 15:02, likely not one (they're going over his business card and website).
  `test_criminal_minds.Episode20`.
  1.18.153 (her S1E20 scanned again on 1.18.152: every fix worked; the owner: "like this has a
  cut of a minute and a half", "it probably needed 30 seconds", "when the man is saving her
  from the pool doesn't need cut", "its rescue", "15" seconds of "guys talking by bushes" cut
  before the torture, then her refined report with the cuts set in the app after her review,
  and "not just this scene": "if it sees something it cuts a whole 3 minuted when it could cut
  two scenes saving a lot of the video"). The S1E20 scenes are now her own four cuts: the
  torture 19:10-20:08, the pool 31:25-32:03 (forced in and held under until she lies limp; not
  the grab before or the CPR after), and the creek in two, the grab 39:04-39:14 and the
  drowning 39:46-40:42 (not the agents in the woods between): 2.7 minutes where the scenes
  placed from the dialogue took 5.2. A taught scene can follow edges set to the second:
  `"start_at"` / `"end_at"`: [a line, seconds from that line's start] (the line looked for after
  "after", the end after the start), so it fits any copy (`learn.title_scenes`); `"from"`: start
  as a line starts. Teach only the trouble itself, in pieces, never one long cut over the
  harmless parts between (rescues, agents arriving, the aftermath); her own edges when she
  gives them. `test_criminal_minds.Episode20.test_her_four_cuts`.
- A scene can mute its sound and keep its picture (1.18.154, 2026-11-20; the owner: "we can keep
  more of the scene visual and cut audio if needed", then "yes all 3" to: a choice on every
  scene, sound-only finds offered that way, and taught scenes that mute). `sc["mute_only"]`:
  `render` mutes such a scene instead of cutting it, after `long_mutes` (so its silence is
  never cut instead), and the report says "muted the sound for N seconds, picture kept" and
  how many; the refined report's `"final"` is "sound muted". The review page's scene card has
  a "Mute the sound only" box (`SOUND_ONLY_BOX`); ticked, the card's tick reads "Mute sound"
  (`SOUND_ONLY_TICK`) and the size estimate doesn't count it as cut (`_clean_bytes`). Violence
  only heard (`violence_scenes`) is `mute_only`; joined to a scene seen in the picture it's
  cut with it (`merge_scenes`: sound only only while every part is). A taught scene with
  `"action": "mute"` is `mute_only` (`learn.title_scenes`); S1E20's two: Kelly's struggle heard
  after he throws her down (39:14-39:29, to the agents' "It's clear") and her screams for help
  before he drowns her (39:39-39:46), between her two creek cuts, placed from the dialogue (not
  seen here). Her own unticks and choices on a video aren't learned as sound only yet. Play's
  player needs to treat `mute_only` as a mute, not a skip (told). `test_sound_only.py`.
- Mutes a second or less apart are one stretch (1.18.155, 2026-11-20; the owner, of The Resident
  S2E1's clean copy: "when words are being muted and it lasts longer then 5 seconds its supposed
  to remove...that doesn't seem to be working", then "I'm wandering if there is less than a
  seconds between mutes if they should just be combined as ones"). Its six long stretches had
  been cut (the copy was 2 min 14 s shorter, as the report said), but a muted line, a 1.0 s
  pause and then 5 s muted at 42:32 was cut only from 42:34, two cuts at 0:57 and 1:06 had
  0.75 s of sound between them, and a lone 3.5 s muted line (37:47) stays silent (under 4 s).
  `LONG_MUTE_JOIN` 1.05 (was 0.75: "a second or less", subtitle times being rounded) and
  `LONG_MUTE_SHARE` 0.80 (was 0.85); 0:57-1:23 and 42:32-42:39 are now one cut each. Words
  muted one by one with talking between still aren't (a word every 0.8 s is half muted). In
  the 154 past reviews here: 4 more stretches, 1 more minute cut in all. `test_long_mutes`.
- Her Criminal Minds S1E22 report (1.18.156, 2026-11-20, adults, the AI helper, made on 1.18.152,
  119 min, 83 of them the closer look at 33 finds; the owner: "all"). Every word right. Fixed:
  Garcia telling JJ about her online crush Sir Kneighf (8:04-8:33) was cut as "Same-sex romance
  · two women" (JJ's "or even if he is a him"): a criminal-minds note says he's a man. "I CAN GET
  MY MAN TO SWING YOU A HOTEL ROOM FOR PRACTICALLY NOTHING." was muted though innocent: taught as
  fine (`kept`: offered unticked); "EVEN YOU MIGHT GET A LITTLE LOVIN' OUT THERE." stays muted.
  She trimmed two kiss cuts at the front through the chat (10:09 by 10 s, 11:58 by 5 s); both
  were a kiss joined with an "Intimate scene" find (the plain kiss at 10:35 needed nothing): the
  bed/making-out check sees the couple getting close first (in the past reviews here it starts a
  median 7.5 s before the kiss, 8 of 14 more than 5 s). `intimate_from_kiss` (after
  `decide_picture_scenes`): a checked intimate find whose description is only kissing (nothing
  in `MORE_THAN_A_KISS`: bed, lying, undressed...) starts where a kiss find over it starts. Put
  to her, not done: the intimate cut 13:08-13:56 runs into Hotch's call from the killer (13:24
  on); disturbing scenes not cut, from the dialogue only (the screams at 3:25, the head in the
  box at 16:08, the attack on Elle at 41:50). `test_criminal_minds.Episode22`.
  Also in 1.18.156, the app shows "CleanView Save" (the owner, 2026-11-21: "rename here and on
  the application clean view as clean view save", "when opening the app on top left where it
  says clean view"), beside "CleanView Play": the name at the top left of the start page and
  the window's title (`SHOWN_NAME` in CleanView.pyw). Only what's shown: the install folder,
  the settings, the file names, the shortcuts, Task Manager's "CleanView" and the launcher's
  `APP_NAME` (the update seal goes by it, and it still finds the window, whose title starts with
  "CleanView") stay as they are; so do the messages that say "CleanView". `test_shown_name.py`.
- "CleanView Save" wherever people read it (1.18.157, 2026-11-21; the owner: "we are going to
  rename clean view play as clean view", "the shortcut and anything people can read should
  change to cleanview also" (Play), "functtionally file wise it can be clean view play", then
  for this app "Yes, everywhere"). Every message, box title and label, the report's heading
  ("CleanView Save report"), the learning notes ("CleanView Save learned"), the opening and
  updating box (launcher `SHOWN`), Task Manager (CleanView.exe's description: `_rename_exe(...,
  SHOWN)`; `_icon_mark` carries the name, so .exes made before are given it once), the installer
  and the desktop and Start menu shortcut: `launcher.name_shortcuts` renames this install's
  "CleanView.lnk" (only one that starts this folder's launcher.pyw; one of CleanView Play's is
  left alone) to "CleanView Save.lnk" once (`SHORTCUT_NAMED`), not the ones pinned to the
  taskbar or Start (Windows keeps those by their file; renaming could unpin them);
  `new_icon_on_shortcuts` finds either name. The launcher finds its own open window by
  "CleanView Save" (`windows_of(title=SHOWN)`), so Play's "CleanView" window isn't taken for it.
  Kept "CleanView": `APP_NAME` (the folder, the .exe's file name, `SEAL_FOR` and the key),
  file names (the reports, the problem notes, "CleanView learned <date>.json"), the data sent
  in (`"app": "CleanView"`, the `"what"` tags `merge_learned.py` reads). A review made before
  still works: `learn.same_lesson` takes a taught scene's old mark ("CleanView learned this
  scene") as the new one (`TAUGHT_SCENE`), `technical_notes` finds "(CleanView 1.18.x)" too,
  and `her_fix` either wording. Play keeps "CleanView Play" behind the scenes and shows
  "CleanView", and makes its "CleanView.lnk" only where none is, or where it's its own (told).
  `test_save_name.py`.
  Also in 1.18.157, "jerk me off" (the owner in the CleanStream chat, for every app: "jerk me off
  should go in the sex catogory for all"): "jerk/jack me/him/you/her/them/us/each other... off"
  is a sexual word (a new `BODY_SLANG` phrase at the end, so the others keep their places for
  CleanStream's sync; `SLANG_CAT` sexwords) and in `SEXUAL_TERMS`; "jerk off" alone was already
  there. Not pulled off something: "jerked him off his feet", "off the ledge", "off balance".
  "jerk" alone stays a rude word. No line in the past reviews here has it. For CleanListen and
  CleanRead too. `test_jerk_me_off.py`.
  1.18.158 (her screenshot at "Larger": the left column's "Send what CleanView Save learned…" cut
  off at both ends): it says "Send what it learned…", and the name at the top left is 13 points
  (was 15), which ran right up to the edge. `test_side_fits.py` keeps every label in the left
  column inside its margin at every text size (here the old link only just fitted, so it
  checks against the margin, not the edge).
- Religious content in parts and a Flirting box, as CleanListen and CleanRead have them
  (1.18.159, 2026-11-21; the owner: "what happened to the religious filter options?", "there
  should not be so much difference in all of them...I told you to match the filters of
  CleanListen, as well as CleanListen should have all your filters"). "Religious content" has
  three parts under it (`RELIGION_PARTS` in CleanView.pyw, greyed while it's unticked):
  Preaching and Anger at God ticked, Prayers & verses not, for every age; the box itself stays
  off for every age as before. A setting or scan from before the parts with religion ticked
  meant all three (`one_holidays_box`, `engine.old_religion`); the box with no part ticked is
  off (`full_opts`). `engine.religion_parts(o)`; `use_religion(o)` (in analyze, find_lines,
  add_new_lessons, wanted_text) tells the AI on this PC, Claude/ChatGPT/Gemini, the final
  review and the chat what it is for those parts (`religion_text`, as CleanListen's
  religion_def; all three: the old "all religious conversations" text). The list
  (`line_words(o)`, `list_hits(words=)`): the prayer and church words only with Prayers &
  verses, `RELIGION_ANGER` with Anger at God (CleanListen's NO_GOD_PHRASES and blame words,
  but God's name right beside the blame: "Oh God, I'm so mad" is a swear; not "lost my faith
  in people"); preaching is left to the readers. Flirting (`flirt`, a dialogue kind, "Flirting"
  on the review page): `LINE_WORDS["flirt"]` (flirting, hitting on me/her..., winked at,
  pick-up lines, playing hard to get; not "flirting with disaster/the idea", not "check him
  out"), the whole line; ticked for Young kids, Kids and Teens, not Adults, as CleanListen's.
  Still CleanView's own: Slurs, Coroner talk apart from Medical, Drug talk and slang, loud
  music (sent to CleanListen). `test_religion_parts.py`.
  Also in 1.18.159, a butcher isn't violence (her Castle S2E2 report through Play, Adults, the AI
  helper: 11:16-11:21 "graphic violence seen (hard to see...)", unticked; the owner: "yes, it
  was a butcher chopping meat", Hal Ross at his shop): the closer look's gore question says raw
  meat being cut or cooked (a butcher, a kitchen, a deli counter) isn't blood, its fight
  question that a butcher or cook chopping with a cleaver or knife isn't threatening anyone,
  and `PIC_RULES` that butchered or cooked meat isn't a match. `test_religion_parts.Butcher`.
- "Every video, by filter" scrolls with the list (1.18.160, 2026-11-21; the owner, with a
  screenshot of 13 videos of The Resident S2: "this window is where it stays with you even when
  you scroll, so it makes it very hard to see"). It was above the Found tab's scrolling list
  with the other rows, so with 13 videos and 16 filters it filled most of the window; it's now
  the top of the list (`self._by_filter` inside `_found_inner`). "Missed a scene?", "Also show
  the ... fine" and "Jump to:" stay above it. `test_filter_groups.test_by_filter_scrolls`.
- All loud music is turned down, hard music the most (1.18.160, 2026-11-21; the owner: "its not
  catching all the rock and rap music,...so I think it has a different opinion on what bad music
  is - so lets make rap and hard rock muisc barely aduible, and the rest of the loud music 25%
  vilume"). `loud_music` finds hard rock, metal and rap as before (`ROCK_MIN`, `RAP_MIN`,
  "level" `HARD_MUSIC_LEVEL` 0.03, 30 dB quieter: barely heard) and now other loud music with
  nobody talking (`OTHER_MUSIC_LEVEL` 0.25): music the sound checker is sure of, within
  `LOUD_BELOW` (3) dB of the talking or louder (`talking_level`: the median of windows that are
  clearly talk, at least `TALK_LEAST`), not where hard music is (`_music_pieces`). The sound scan
  measures each window's loudness (`window_db`, "db"); a scan from before is listened to again
  when Loud music is ticked; without "db" only hard music is found. On four of her The Resident
  episodes here music with nobody talking was about as loud as the talking (median -2 to +2 dB),
  and 15-22 stretches an episode (3-4 minutes) would be turned down to a quarter; none was hard
  music on this PC's scans. A stretch found before has no "level" and is hard music (barely
  heard now, a tenth before). `render` turns each level down on its own; the report says "(to a
  quarter)" or "(barely heard)"; the review page's rows say which, the title "N stretches of loud
  music". `test_music.py`.
- Her Castle S2E10 report (1.18.161, 2026-11-21, adults, the AI helper, made on 1.18.158; she
  changed nothing; the owner: "Yes, both"). Every word and line muted was right; the episode is
  a man with a wife and a fiancee, and with Sleeping around and Sexual references ticked about
  ten lines went through. `LINE_WORDS["casual"]` (just the words, `LIST_WORD_TRIM`): someone's
  affair ("her husband's affair", "Jeremy's affair"; not "it's/that's/what's affair"), one that
  lasted a while ("her six-month affair", "a two-year affair", long-term, ongoing, office),
  cheating on a name ("cheating on Helen": only "cheating on" muted; not a weekday, month,
  holiday or school subject) or on a sister, brother, mother, friend..., and refusing to sleep
  with someone ("he wouldn't sleep with me", "I didn't sleep with her"; never "Can I sleep with
  you tonight?"). In the 122,005 past lines here they add only "Jeremy's affair" (Person of
  Interest) and "I didn't sleep with her, but I did kiss her" (The Resident). Taught for castle:
  the double-life lines ("both of these women believing / that they were his one and only",
  "weren't the only woman in his life", "romantically involved with one of your employees", "It
  was another woman!", "Our love triangle just became a love square", "the stress of trying to
  pull that off", "he wouldn't sleep with me", casual) and Castle's "rubbing off on you" / "That
  sounded dirtier than I meant it" (sexref); none matches a line in another past review.
  `test_castle_s2e10.py`.
- Her Castle S2E19-24 report (1.18.162, 2026-11-22, adults, the AI helper, made in Play 1.0.72 /
  1.18.158; she changed nothing; the owner: "Yes, both"). Every word muted was right; "You're
  Daphne." (a Scooby-Doo joke) and "I don't buy it." were muted whole wrongly (too short to
  teach as fine); about 30 innuendo and affair lines went through (the six episodes read by three
  helpers, each find checked against the dialogue). For every show: `SEXUAL_TERMS` "banging
  my/his... daughter/wife/sister/girlfriend..." ("bang" alone stays with the AI) and "I'd /
  I would / would've (maybe, totally, not...) do/done her/him" ending the sentence (not "do her
  hair", "done her harm", "done her in"); `CASUAL_TERMS` two-timing, tryst(s), "sleep with
  every girl / everyone". Taught for castle (31 lines): the golfer's "pulled out" jokes,
  "'Comforting.' Is that what the cool kids call it", "doing more than interning", "in the act",
  "have at me anytime", Beckett and Demming's sparring double meanings ("be gentle", "slow to
  get started", "find my rhythm", "think about baseball"), the chef's "best work in the
  kitchen", "violate several health codes", "done screwing around", "lying, cheating wife",
  "liked married women", "with someone different", "who I would not do", the E24 affair lines
  ("I was in bed / with his wife", "I was seeing Lee", "kept him up till well past midnight",
  "the museum turned into a hotel", "his wife's lover", "Two affairs", "getting lucky", "stay on
  top of him"). In the 122,005 past lines here neither the new phrasings nor the taught lines
  find anything new. Left: "pick up chicks", "meth addict", the E20 bed cut (29:12-30:26, the
  last 45 s only talk in bed, not seen), a possible beating in bed in E23 (38:45, not seen).
  `test_castle_s2e19.py`.
- "sucks" is a mild word (1.18.163, 2026-11-22; the owner: "sucks - its not picking this word
  out", then "Move to Mild words"). "That sucks", "you suck", "life sucks", "it sucked", "sucks
  to be you", "suck it!", sucky/suckage/sucktastic were rude words kids copy, off for Teens and
  Adults, so her Adults scans left them in; now with the mild words (`SUCK_PHRASES`,
  `SUCK_SLANG`, `suck_swear` under "mild"), muted at every age. "you sucker" stays a rude word;
  sucking something (a thumb, ice, "suck it up", "sucker punch") is left alone as before. The
  start page says "Mild words (damn, hell, crap, sucks)". In the past reviews here 21 lines
  are now muted with Mild words, all "is bad". For CleanListen, CleanRead and CleanStream too.
  Also in 1.18.163, handcuffs as innuendo (the owner: "add handcuffs to the list when used as
  inuendo"). Of the 24 past lines here with handcuffs or cuffs nearly all are police work ("cuff
  him", "75 cops in cuffs"), and The Resident cuffs a patient to a bed, so `SEXUAL_TERMS` takes
  only the unmistakable: furry/fuzzy/pink/novelty... handcuffs, "(hand)cuff me/you to the/my bed
  (post)", "handcuffs in the bedroom", kinky/naughty/frisky in the same sentence (just the words).
  The rest ("I always pictured you in the back of my car. / In handcuffs.") is for the readers:
  `OPT_TEXT`, `ai.LINE_TYPES` and `cc.TYPE_TEXT` for sexref say handcuffs as a sexual joke, not
  police cuffing someone. No past line here is newly caught. `test_handcuffs.py`.
- A DVD's own folder is one movie (1.18.164, 2026-11-23; the owner's screenshot of a VIDEO_TS
  folder being cleaned: VIDEO_TS.VOB, VTS_01_0, VTS_01_1 and VTS_02_0 failed "has no sound in
  it", each with a box, and VTS_02_1 to VTS_02_4 were cleaned as four pieces; "Yes, build it",
  "will it combine the parts"). `engine.dvd_split(paths)`: a folder with VTS_nn_k.VOB pieces
  (or VIDEO_TS.VOB) is a DVD; its menus (VIDEO_TS.VOB, VTS_nn_0.VOB, `DVD_MENU`), shorter titles
  (warnings, trailers) and any other .VOB there are left out, and the title whose pieces are
  biggest in all is the movie, every piece of it on the disc, in order (one chosen piece brings
  the rest). `join_dvd`: ffmpeg's concat of the pieces, copied (-c copy, video, every sound and
  subtitle track) into `DVD_DIR` (APP_DATA\dvd\<folder hash>\<DVD name>.mkv), done.json
  noting the pieces' names and sizes (`dvd_ready`: not joined twice), source.txt the DVD's
  folder (`dvd_mark`, written before joining). Not enough room: `DVD_NO_ROOM`. The three newest
  joined movies are kept (`DVD_KEEP`, `_tidy_dvds`). The DVD is named after its folder, or the
  one above VIDEO_TS (`dvd_name`, `dvd_home`), so its clean copy and the subtitle lookup go by
  the movie's name; `clean_folder` puts its clean copy in "Clean" beside that folder
  (`dvd_source`). The start page (`App._take_dvds`, from Choose files and a drop): one video
  per DVD, joined in the background (`_join_dvd`), step 1 saying "Putting the DVD's movie
  together from its pieces… N%" (`DVD_JOINING`); Start cleaning meanwhile says to wait
  (`DVD_WAIT`); only menus says so (`DVD_ONLY_MENUS`); a join that fails is taken off the list
  with a plain message. A loose .VOB not named like a DVD's is an ordinary video, as before. The
  disc's files are never touched. A real DVD wasn't tried here (a made-up one: menus with no
  sound, a short trailer, a 12-second movie split into three pieces at byte boundaries as a
  disc splits it, joined back to 12 s). `test_dvd.py`.
  Also in 1.18.164 (CleanListen 1.17.101's care): pink, velvet, satin and silk count only before
  "handcuffs", since "his silk cuffs" are a shirt's sleeves in a period drama.
- Bad words written in the picture are blurred (1.18.165, 2026-11-23; the owner, of a Tomb Raider
  walkthrough: "it also has the words written on the bottom (not CC)...CleanView needs to be able
  to blur that, because it could be on other things as well", "Yes, build it", then "there
  doesn't need to be a tickbox to blur the bad words..that needs to be automatic if the bad
  words filter is turned on"). `cvocr.py` (new, in version.json's files): Windows' own text
  reader (Windows.Media.Ocr, Windows 10/11, nothing to download, offline) through PowerShell
  for a batch of pictures (`SCRIPT`, `read_pictures`: each word with its box; `ready()`, once).
  `engine.screen_scan` (in the background from "Finding language", whenever a word group or
  her own words are ticked): the picture `SCREEN_FPS` (2) times a second at up to
  `SCREEN_WIDTH` (1280), `SCREEN_CHUNK` (300 s) at a time, kept in work/screen.json (every word
  read, so other ticks need no second look). `screen_blurs`: a line's words through
  `find_language` with the ticked lists (`cats_for`) and her own words; a find seen again
  within `SCREEN_GAP` in about the same place is one; blurred from `SCREEN_BEFORE` before to
  `SCREEN_AFTER` after, `SCREEN_PAD` pixels round, in the video's own pixels; a line of 3+
  words low or high in the picture is a caption. `screen_mutes`: a caption's word the
  listening missed (no mute near) is muted where a heard word sounds like it (difflib 0.5),
  else offered unticked over its time (`SEEN_NOT_HEARD`); a sign isn't said. `render`:
  `_blur_filters` (ffmpeg delogo for each, while it's there) before the cuts, and a copy with
  blurs is made again, not copied; the report says "blurred <word> written on screen" and
  "(seen written on screen)". The review page: "Words written on screen (N)" (`_screen_card`,
  ticked to blur, Tick all / Untick all), "N words on screen" in the title, "On screen" in
  Jump to. A scan from before is scanned again when word groups are ticked (`saved_scan`: no
  "blurs"). Speed here: 60 frames read in 1.6 s, about 3 minutes for an hour at 2 a second; it
  found the made-up "shit" in 27 of the 31 frames it was on, over a busy fractal background
  (the gaps are joined). Tried only on made-up videos, not her Tomb Raider walkthrough.
  `test_screen_words.py`.
  Also in 1.18.165, an AI helper's download that breaks off (her screenshot: "Couldn't download
  the picture helper: max retries exceeded: read tcp [...]: wsarecv: An existing connection was
  forcibly closed by the remote host."): `ai.plain_download_error` says "the internet connection
  dropped partway. CleanView Save tries again next time.", and `pull_with_retries` tries
  `PULL_TRIES` (3) times, `PULL_WAITS` 10 and 30 s apart (Ollama carries on where it got to).
  `test_download_plain.py`.
- Lessons from the past scans on this PC (1.18.166, 2026-11-23; the owner: "the things you are
  scanning are you able to teach to clean view", "yes", then "Yes, teach them"). The 136 videos
  scanned here (`views\*\analysis.json`, the newest scan of each: 51 Person of Interest, 57 The
  Resident, 11 Castle, 13 Gummi Bears, 4 movies; nearly all read by Claude) were read again line
  by line by eight helpers for lines that should have been muted for the filters that were on;
  each of their 90 finds was checked against its own dialogue here and only the clear ones kept.
  Taught (`muted`/`muted_for`, each matching only its own line in the 122,005 past lines): castle
  5 (sexref: "...debrief each other", "There's no need to be gentle" while cuffed, Nikki naked on
  the cover twice, "Don't do anything I would do"), person-of-interest 10 (sexref "see some
  action", "go au naturel", "bare-a** naked in front of...", "Things get heavy with you and Cal",
  "some dirty pictures of you", "...that was you from behind", the two bar-fight slurs "tube
  steak" and "split-tails"; casual "special friends", "the cheating boyfriend"), the-resident 6
  (sexref "spooning", "must have some fun"; casual the escort's "my client's husband"; oppsex
  "Let's move in together", "He asked me to move in with him", "move in together and then
  host"). Taught as fine (`kept`): "But you're only fairy tales." (adventures-of-the-gummi-bears,
  a new show entry), and for person-of-interest "...having a relationship with the victim",
  "...pining for that girl in Staad" (said to a man), "to be occupying my mind" (the Machine); for
  the-resident "I knew we were a thing.", "A winky and a smiley face." `CASUAL_TERMS`: "cheating"
  before husband/wife/boyfriend/girlfriend/spouse/partner/fiance (only "cheating" muted; the four
  such past lines are all affairs). Not taught: doubtful finds, case and medical talk (the
  coroner box decides), religious lines (the Religious content parts decide), lines that need the
  line before, under 5 words. Left: Gummi Bears' "Dummy"/"dummies" heard for Zummi/Gummies is
  still muted (2 lines). `test_past_scans.py`. For CleanListen, CleanRead and CleanStream: the
  "cheating husband" phrasing.
- The Resident S2E12's guard and her girlfriend (1.18.167, 2026-11-24; the owner, watching the
  clean copy: "missed a reference to a woman having a girlfriend", "she was referenced earlier
  as a she", "Yes, both"). The former prison guard (Meg) is a woman: the dialogue says "Think
  she's got it covered", "Doc, do you want to help her?" and later names her, but the voice
  check tagged all her lines "man's voice", and Claude (adults, Same-sex relationship ticked)
  read "How's your girlfriend?" / "Oh, in Tampa. We broke up." and "I'd like to call my
  ex-girlfriend, but I really blew that one." as a man's. `cc.TYPE_TEXT["samesex"]` now says
  to work out who each person is from the whole dialogue: someone called "she"/"her" or with a
  woman's name is a woman whatever the voice tag, and every girlfriend/boyfriend/wife/husband/ex
  line is checked against who that person is (ChatGPT and Gemini read with the same text).
  Taught for the-resident (samesex): the ex-girlfriend line (matches only itself in the 167,147
  past lines here), and for S2E12 only a sound-muted scene from "How's your girlfriend?" to just
  before "So how are you lovebirds?" (8:53-9:01 in her copy; its lines are too short to teach).
  `test_resident_s2e12.py`.
- The review page opens at once with a season (1.18.168, 2026-11-24; the owner, with a screenshot
  of The Resident S03E01 "and 19 more" half drawn: "after doing several it takes a long time to
  load this screen", "it will fix itself eventually...it just takes a long time", "Yes, fix
  it"; her nine The Closer episodes had left the window black for a long time). On those 20
  episodes here the page took 40 s: 12 s making 5,563 widgets and 28 s inside Tk placing them
  (each tick, label and button is a window of its own on Windows; no resize loop: about two
  `<Configure>` each). Now every found item's tick is made first (`_premake_vars`,
  `_item_var`, in the order the rows are built), so Save, Tick all, "Every video, by filter",
  the size estimate, learning her choices and the All dialogue tab have every video at once;
  with several videos and more than `LAZY_FROM` (60) rows, the first video is built straight
  away and the rest a piece at a time (`_video_steps`: each video in its own frame, the top part
  and each card a step; a card hands back its rows, `_word_row`, `_line_row`, `_music_row`,
  the screen words' rows and each scene card, built next: `_run_step`), `BUILD_SLICE` (0.015 s)
  at a go with `BUILD_GAP_MS` between (`_build_more`; a build of the page again or leaving it
  stops the old one, `_review_gen`). "Jump to" a video, a scene added to one and going back to
  where she was after a rebuild build what's needed first (`_build_through`, `_build_down_to`).
  A piece that fails is noted (`save_details`) and the rest still built. Here: the first video
  shown in under a second of building (5.8 s with "Pick up where I left off", 4 s of it
  `add_new_lessons` re-reading the 20 scans against today's lists), the other 19 filled in over
  ~15 s while the window answers every ~0.08 s (never over 0.25 s). Not seen on her screen.
  `test_season_review.py`.
- A ChatGPT that never starts is stopped soon (1.18.169, 2026-11-25; the owner, of CleanListen
  on her other PC: "ChatGPT couldn't check it" (every part waited out its 20 minutes twice),
  "I don't think you have chat set up correctly", then "you need to also check CleanView is
  set up correct so have CleanListen let you know what was wrong"). The cause on that PC isn't
  known (nothing from it reaches here; on this PC Codex 0.169.0 is signed in and answers in
  ~6 s, and CleanView reads with Claude). `cleanview_gpt._run` (Popen, reading Codex's JSON
  lines as they come): Codex says "thread.started" first, so one that hasn't within
  `START_WAIT` (120 s) is stopped (`_stop`: taskkill /T, for an npm codex.cmd's node) and says
  `NOT_STARTED` ("ChatGPT didn't start on this PC. Sign in to ChatGPT again..."); one that
  started but runs past the timeout still says "took too long". Each request leaves a few
  lines in APP_DATA\chatgpt\chatgpt_log.txt (`_log`, newest `LOG_KEEP` 200 KB: time, seconds,
  how it ended, characters sent, Codex's first 8 arguments with folders by name, the kinds of
  messages it gave, its errors and its own words; never what was sent), the same as
  CleanListen 1.17.103's, so the next report from that PC shows what Codex did.
  `cc.check_dialogue` doesn't ask again (nor for the parts after) when asking again won't mend
  it (`no_use_asking_again`, `HOPELESS`: didn't start, not signed in, out of uses, not set up);
  each such part is left unread as before. Before, a stuck Codex cost 10 minutes a try, twice for
  the dialogue, then 15 for the picture: about 40 minutes a video; now about 6.
  `test_chatgpt_stall.py` (a stand-in Codex that answers, hangs silently, or hangs after
  starting). Not seen on her other PC.
- Words are never written out on her screen (1.18.170, 2026-11-25; the owner, with a screenshot
  of a line's AI note "mute just the word" with the swear written in full under the starred
  line: "I NEVER want to see the words spelled out!! the whole point is not see it").
  `hide_words(text)` in CleanView.pyw stars every word on the lists (`cl.find_language` with
  every `cl.CATS` list, the guards as for any line; a phrase all of it, as the lines show it:
  "W*** t** h***"), keeping quotes, stops and spacing (`_star`). It runs on whatever the window
  shows that it didn't write itself: `claude_note` (the AI's word and why), the AI's answers
  under a line (`_answer_box`), the chat (`_log` and its history), a line's text and its
  learned/hint note, a scene's "Found:", the subtitles' word in "Maybe misheard", and the All
  dialogue tab's lines (search still goes by the real words). Only "Show" and "Show all words"
  on the words card write a word out, as she asked in 1.18.115. Sexual phrases only on
  `LINE_WORDS` (not `cl.CATS`) aren't starred. `test_hide_words.py`.
- Her Criminal Minds S2E1 report (The Fisher King, Part 2; 1.18.171, 2026-11-25, adults, the AI
  helper, made in Play 1.0.82 / 1.18.170 on a 12-thread PC, 44 min; the owner: "tech the 6",
  "teach"). Every muted word fit her filters; her untick of the nudity find at 14:52 (the boy
  shirtless at his computer) was a false alarm, kept for that file. Taught for criminal-minds
  (sexref): the client on the boy's webcam, "You needed to be tied up, didn't you?" and "Let
  me see you struggle."; "In that time, Kevin's been selling the only thing he's got,", "Just
  like a street hustler.", "Help me? What I do is consensual.", and "no one ever touches me."
  (borderline, taught on her word). None matches a line in the 180,296 past lines here. Not
  taught (not chosen): the webcam scene itself (12:17-12:30); the boy's captivity (0:14, 28:03,
  the rescue at 38:44, Disturbing ticked, not seen here); "child p***(ography)" as case talk
  (muted as sexual words; coroner talk off). Her tick of "h***" at 22:27 (the name Elle
  misheard) is her choice. `test_criminal_minds.Season2Episode1`.
  Also in 1.18.171, a scan with God's name ticked and no subtitles works again (her "CleanView
  couldn't check" note for Pretty Woman on 1.18.170, sent in 2026-11-25; the owner: "check sent
  in logs"): "AttributeError: module 'cvcore' has no attribute 'LANG'". 1.18.133 wrote
  `cl.LANG` for `cvlang.LANG` in analyze's lone "God," check (`heard_bare_god`, run only when
  no subtitles lined up), so from 1.18.133 every such video failed its whole scan; the tests
  called `heard_bare_god` directly. `test_forest_gump.ThroughAWholeScan` now also runs a whole
  `analyze()` with no subtitles and God's name ticked (fails on 1.18.170), and
  `test_module_names.py` reads every shipped file and checks each `alias.name` it reads from
  one of CleanView's own modules exists (it found only this one).
- Her The Resident S04E01-E07 and S05E01-E23 and Pollyanna reports (1.18.172, 2026-11-25; The
  Resident adults, read by Claude, made on 1.18.166; Pollyanna Young kids with nearly every box
  on, the AI helper, 184 min; the owner: "Yes, go through them", then "Words and short lines").
  The 31 dialogues were read by five helpers and their finds checked: The Resident had no clear
  miss; Pollyanna's sermons, sermon practice, grace and hymn went through, but she unticked two
  sermon lines and both "Amen"s herself, so nothing religious was taught (put to her). Words she
  ticked: `SLURS` has pans(y|ies) and pansyass ("Those pansy-ass keyboard crusaders"), not the
  flower (`pansy_flower`, `PANSY_FLOWERS` within 10 words, not after `PANSY_INSULT_BEFORE`
  unless a flower word follows) nor a name (`NAME_WORDS`); `BODY_SLANG` ends with "kung flu"
  and "bat eater(s)" (slurs; at the end for CleanStream's sync); `MODERATE` "numbnuts?"; `RUDE`
  smartypants, goodytwoshoes, knowitall(s), blabbermouth(s), and `RUDE_PHRASES` the same written
  apart ("know it all" only after miss/mister/mr/little: "you know it all went wrong" isn't
  one). In the 184,916 past lines here they catch only those three slurs, "numbnut" and six
  real name-callings ("arrogant, know-it-all interns", "you two smarty-pants"). Short lines:
  112 of the 400 lines she'd muted in The Resident (`learned/the-resident.json`) were 5-6
  everyday words muted as part of a conversation and then muted in every later episode ("I like
  the sound of that", "You have something you want to say,", "Why didn't you tell me?", which
  she unticked); her own muted lines under `learn.MINE_ELSEWHERE` (7) words now only come back
  in the video she muted them in (`d["video_lines"]`, `_remember_here`, newest
  `VIDEO_LINES_KEEP` 300 videos; `apply(video=)`, also from `add_new_lessons`). Ones learned
  before have no video, so they stop. Shared, taught lines are unchanged. Not changed (put to
  her or left): drinking jokes, "won't be sleeping on your sofa anymore" (S05E23), the S05E16
  pastor's church talk muted as religion, the S04E03 kiss labelled "two men" (AJ and Mina) and a
  Pollyanna scene labelled "two women" (the cuts are right). For CleanListen, CleanRead and
  CleanStream: the words. `test_resident_words.py`.
- Meat being cut isn't gore (1.18.173, 2026-11-27; the owner in the Play chat: "Meat-cutting
  pictures", then "begin training"; 1.18.159 had only told the closer look). 122 stills she
  gave (`training\meat-cutting` beside the repo): her four photos, four of a meat market's,
  and stills every 2 s, taken in Play's browser pane with nothing downloaded, from six
  butcher and kitchen videos (a side of beef broken down, a band saw cutting tomahawks, a
  hanging quarter, a cook slicing ribeye off a whole roast, salted beef, a brisket trimmed).
  Before, the taught gore check found the ribeye (0.81 over its 0.70, two stills) and the
  descriptions called the band saw's red slice 0.68 gore (finds from 0.6). The gore check is
  taught again (`tools/picture_examples.py` makes the examples' x_*.npz, a run split where
  stills are missing; `tools/picture_train.py <views> <emb> <out> <examples>` teaches them as
  "not" rows counted `EXTRA_W` (200) times each with every fold, never scored) from the 259
  past scans' sheets here (`picture_embed.py`, ~4 h): 5-fold, blood found 53/146 (51 without
  the examples), wrong finds about the same; on the 141 videos the shipped check never saw,
  the same 5 of 6 found and 702 wrong runs instead of 992; every example now under 0.12. Only
  `"gore"` in picture_taught.json is new (its `"gore"` note says so): taught with the examples
  the fight check found 80/129 fights instead of 82, and the new kiss and bed checks found
  fewer on the unseen videos (44 and 8 against 46 and 9), so fight, kiss and bed stay as made
  on 2026-11-15. Two everyday descriptions, "a meat band saw cutting beef" and "a raw steak"
  (`ai.EVERYDAY`), take the meat's share from gore (all 122 under 0.2): every real bloody scene,
  fight and kiss in the 259 scans keeps its still over the line (one kiss 0.600 to 0.599 there,
  0.70 in its real scan), and a third fewer stills elsewhere are gore (624 to 411); five meat
  descriptions together lost two of The Closer's bloody stills (0.62, 0.69 to 0.50, 0.53).
  Both change `clip_signature`, so a video's picture is looked at again on its next scan.
  `test_meat_pictures.py` (`meat_examples.npz`; it fails with the old gore check).
- Two Bones episodes that never saved (1.18.174, 2026-11-27; the owner: "you should have just
  received an error notice", then "its plugged in"). S01E03 and S01E08 stopped moving 2 s in
  with h264_amf, libx264 and the careful way alike; the other nine of the season saved. The
  picture was fine (decoding and encoding it alone ran on): ffmpeg's own AAC encoder froze on
  their opening sound, even fed it as plain samples. The ffmpeg here (a nightly of 2026-10-22)
  made a new method, "nmr", its AAC default, and it hangs for good on that sound; the method
  every build used before, "twoloop", saves each whole episode's sound in under two minutes.
  `cvcore.AAC` (`-c:a aac -aac_coder twoloop`) is used for every AAC CleanView writes
  (`render`, every way, and `cvcore`'s audio save); older ffmpegs know twoloop too.
  `test_aac_coder.py` (no plain `"-c:a", "aac"` in shipped code, and every save says
  twoloop). CleanListen and Play encode AAC the same way.
  1.18.175 (CleanListen's reply: twoloop hung once there, 2026-11-05, two seconds of a mono
  24 kHz book, 10 hours on "Saving..."; it uses "fast"): the careful last try uses
  `cvcore.AAC_OTHER` (`-aac_coder fast`), so a sound one method trips on is saved by the
  other once the stuck check (`SAVE_STUCK_SECS`) gives up on the usual ways. Both Bones
  episodes' sound saves with fast too (~45 s each). `test_aac_coder` has a save whose
  twoloop hangs finished by fast.
- Sexy dancing is a sexual reference (1.18.175, 2026-11-27; the owner: "have sexy dancing under
  sexual reference instead of immodesty", then "Yes, release it"). It was part of Immodest
  clothing ("swimsuits, underwear, sexy dancing"), off for every age. The picture AI's "dancing"
  (`needs`, with "condom", when `sexref` is ticked) is found where the immodest descriptions win
  (`ai.SAME_SCORES`, `clip_candidates`; `THRESH`/`MIN_FRAMES` as immodest's), and the closer
  look asks its own question (`LOOK["dancing"]`: stripping, pole or lap dancing, grinding,
  twerking; not a party, wedding, class, ballet or a performer on stage); immodest's question
  is clothes only. Splitting the two dancing descriptions off immodest's would have left it 4
  of the 93 stills over its line in the 259 past scans here (dancing alone 4), so the
  descriptions are unchanged and `clip_signature` with them (nothing scanned again). Claude,
  ChatGPT and Gemini report "sexy dancing" (`cc.PIC_KINDS`, `PIC_RULES`, `picture_wanted` with
  sexref, `_pic_wanted`). Its scenes are `SEXY_DANCING` ("Sexual reference · sexy dancing"),
  so the review page puts them under "Sexual reference". The start page: "Sexual references
  and innuendo  (sexy dancing too)", "Immodest clothing  (swimsuits, underwear)". Swimsuit and
  revealing-clothes finds now get a closer look with sexual references ticked too, so such
  videos take a little longer. `test_sexy_dancing.py`.
  1.18.176: "twerk(s/ed/er/ers/ing)" in `LINE_WORDS["sexref"]` beside lap and pole dancing (just
  the word), as CleanListen has it (the Play chat found `test_cleanlisten_words` failing); one
  past line here, The Resident S05E22's "reciting the periodic table while twerking."
  `test_sexy_dancing.TwerkingSaid`.
- Her The Resident S2E18, Emergency Contact (1.18.176, 2026-11-27, adults, Claude, made on
  1.18.158; the owner: "did not catch everything on clean up", "Teach the dating lines", then
  "again...there is a scene that Julian is undressing"). Every word was right. Kit's dating
  around went through with sleeping around ticked: taught for the-resident (casual) "Brett knows
  I write my dance card in pencil." and "He was asking if you were my current flavor of the
  week."; the two short "FOW?" exchanges (12:14, 17:25) as sound-muted stretches for S2E18 only
  (`"action": "mute"`): taught as a line, "Haven't you had enough of those? FOW?" would also
  mute an ordinary "Haven't you had enough of those?". The undressing: the opening scene was
  found as "Kiss · passionate" and its edges set by `cc.scene_bounds`, told only that label, so
  the cut ended when the kissing did and Julian stripped to her bra right after it (4 s, before
  the cat) stayed. `refine_bounds(wanted=)` / `scene_bounds(wanted=)` now get `picture_wanted(o)`
  (from `look_at_picture`): the trouble is anything she removes on screen, and a kiss going on
  into undressing, bed or sex is cut through it when sex scenes or nudity are removed. On her
  scan's own bounds sheet Claude gave tiles 5-17 told the old way and 5-20 (through the bra
  shot, not the cat) told the new way. Her clean copy (scanned again 2026-11-27, nothing found)
  needs the 2:39-2:44 cut added by hand. `test_resident_s2e18.py`.
  Bedroom scenes before and after intimacy (the owner: "any bedroom scenes that are any where
  near intimate scenes (after or before) need removed", and of S2E18's end: "the edge of the
  bed, then ... julian getting dressed, then ... devon smiling, then ... them dancing (all those
  need removed)"). With sex scenes ticked, the couple in a bedroom or in bed just before or
  after an intimate scene of theirs is part of it, even the next time they're seen there (the
  morning after): `cc.PIC_RULES`, `PIC_TEXT["sex"]`, `OPT_TEXT["sex"]` (two people only talking
  in bed with no intimate scene of theirs near is still not one). The whole picture is looked
  at 12 sheets (8 min) at a time, so each batch is told the intimate scenes found before it
  (`cc.earlier_intimate`): told only 8:00-16:00 Claude found nothing at S2E18's 9:34 (Devon
  shirtless, Julian dressing, "That was incredible"); run as a scan, 0-8 then 8-16 minutes, it
  found 9:34-10:34 as "aftermath of earlier intimate scene". Two intimate cuts (`INTIMATE_KINDS`,
  one of them a sex or intimate scene) up to `INTIMATE_JOIN` (20 s) apart become one
  (`join_gap`, in `refine_bounds` and `look_at_picture`); fights stay in pieces. Not done for the
  AI on this PC: its closer look sees one scene's frames, not what's near it.
- Her The Resident S2E14, Stupid Things in the Name of Sex (1.18.176, adults, Claude, made on
  1.18.158; the owner: "also did not get all innuendos"). Went through: "Happy VD, boss-man."
  and "spending 'VD' with a scalpel in my hand" (Valentine's Day as the disease), the naughty
  candy hearts ("Wink, wink." High literature indeed; I ordered some special ones online; HR
  would discourage me from reading these out loud), "Think of England." (offered unticked),
  "a slight technical malfunction when you hit the emergency brake" (Chet's car). `SEXUAL_TERMS`
  has "(lie back and) think(ing) of England" and "VD"/"V.D" (in the 159,785 past lines here
  only those); the rest taught for the-resident (sexref), each matching only its own line.
  `test_resident_s2e14.py`. For CleanListen, CleanRead and CleanStream: think of England, VD.
  1.18.177 (the Play chat: `test_cleanlisten_words` failed on CleanListen's wider forms):
  "think(s/ing) of England" and "v d" (speech heard as letters writes it so), as CleanListen;
  in the past lines here still only the two S2E14 jokes.
- A bigger, sharper picture when saving (1.18.178, 2026-12-05; the owner: "is it possible to
  include resolution upscaling", then of the tests "i think ai more texture", "im thinking we
  have the gentle clean as option 1 and give the ai texture as option 2 with tags saying how
  long approximately", and, told what wasn't checked, "Gentle option only"). The Save to step
  has "Picture": As it is / 1 · Gentle clean-up (`PICTURE_CHOICES`, `PICTURE_SAID`, a
  `look.Segmented`; saved as `picture` in the settings, not in `DEFAULTS`, so a saved scan still
  counts; read once when Save is pressed, `_save_picture`, since `_render_now` runs in the
  background), with what it does and `cvupscale.tag` ("adds about 12 min for each hour of
  video"); the left list says "· gentle". `cvupscale.py` (new): only a DVD-quality picture
  (under `HD_FROM` 700 lines) is changed, made 1080 high and as wide as it's shown (`size_for`,
  the pixel shape from `dar`); an HD one is kept and the report says so. Gentle
  (`gentle_filters`): deblock, hqdn3d, lanczos to 1080, cas 0.5, after the cuts in `render`'s
  own filters (so it re-encodes), saved at about 4 Mbit/s, up to 6 (`BIG_ARGS`, `big_args`, for
  every encoder: the usual quality settings made 1080 copies 2-3 times the original's size);
  `clean_size(remade=True)` counts it. A whole 23-minute Gummi Bears episode here: 4.2 min, 710
  MB (the original 537 MB).
  The AI way (`sharpen`: realesrgan-ncnn-vulkan 0.2.5.0 with RealESRGAN_General_WDN_x4_v3,
  pieces of `CHUNK` frames made 4 times bigger as JPEG, joined with the clean copy's sound and
  subtitles; a failure keeps the clean copy) is built and tested with a stand-in, but not
  offered (`OFFERED`, `offered`; "ai" saved anywhere reads as "off") and its files aren't
  shipped; they're kept in "CleanView Setup\Upscale test\AI sharpener files (not released)"
  with `realesrgan-LICENSE.txt`. Before it's offered: the model's licence (upscayl's
  custom-models lists none; it's Real-ESRGAN's v3 general model, BSD-3) and Microsoft's terms
  for vcomp140.dll; look at a capped AI episode (only one minute was compared, 0.983 SSIM);
  time it with the chip named (`-g`; its 46 min for that episode didn't record which of this
  PC's two chips ran it and overlapped the Play chat's graphics tests); try it on her laptop
  (GTX 1660 Ti) and with Smart App Control on. The program only takes a model folder with
  "models" in its name (`models_dir`). This PC blue-screened (0x10E, graphics memory) at about
  16:26 on 2026-11-28 while the full test suite was running and after graphics tests by this
  chat and the Play chat (cause not known; seven such crashes since October): ask her, and have
  her save her work, before graphics tests; the real-AI test runs only with
  CLEANVIEW_TEST_GPU=1. The launcher no longer fetches a file it already has (same
  fingerprint; `test_sealed_updates`), for every update. Play has its own live sharpening
  (Play 1.0.90). Not seen on her screen. `test_upscale.py`.
- The opening box comes first and stays in front, and counts an update's files (1.18.179,
  2026-12-05; the owner, in the CleanListen chat, for every program: "when opening a program, i
  want the small window that comes up to come to the front of the desktop. and if there is an
  update i want it to say updating x of x for however many files. i want the little screen to
  come up right away when clicking on a program. now when you click and the program has an
  update, it can wait a while for the little screen and look stuck"; then here "Yes, release
  it"). launcher.pyw, as Transcribe's: `clicked` shows the box first (`splash(None,
  begin=)`) and `start_app` (making or changing CleanView.exe, which Windows then looks over)
  runs beside it on a thread, after `gc.collect()` on the box's thread (Tk objects are never
  tidied from the other one) and joined in a `finally`, so it's started once even if the box
  breaks; a box that can't open notes why (`_box_failed`, APP_DATA\opening_box_error.txt) and
  CleanView is started all the same. The box takes the front once (`_to_front`: topmost, lift,
  focus, SetForegroundWindow on its frame) and stays on top every 200 ms until CleanView's
  window is up (`_keep_on_top`, no focus, so typing elsewhere during a long update isn't
  taken); it used to have no topmost at all. Its title is "Opening CleanView Save" (not the
  app's own, so `bring_forward`'s title match can't take it). While an update is fetched the
  note's "(5 of 21)" becomes a big "File 6 of 21" line (the file being fetched) and a bar that
  fills, then back to "Opening CleanView Save…". `_new_tk` tries Tk again if Tcl won't start.
  The first update to this version is still shown by the old box. `test_one_window` (the real
  box withdrawn and never put in front: nothing on her screen);
  `tools/opening_box_check.py` run with `tools/hidden_desktop.py 90 tools/opening_box_run.py
  tools/opening_box_check.py launcher.pyw out.txt` (a desktop that's never shown; 12 checks:
  keeps moving while slow, stays in front, counts files, starts once). Play's launcher takes
  the same change. Not seen on her screen.
- Setup is a window, not the black console (2026-12-08; the owner: "is there any way to make the
  install look more official. right now it opens a dos looking screen which works fine but
  lookks dated. can we put that in the background and have an install wizard or something?",
  then "Yes, commit and zip"). No version: the launcher doesn't update the installer; it
  reaches people through a new setup zip. `installer/install.ps1` shows a Windows Forms window
  (part of Windows PowerShell 5.1, nothing to download, no unsigned .exe for Smart App Control
  to block): Welcome (what it does, 5-15 minutes, a desktop icon tick box, "already on this
  computer" when it is), Setting up (the six steps ticked off, a bar weighted by step, a line
  saying what's happening: "Downloading... 312 of 460 MB", pip's "Getting the pieces it needs
  (12 so far)"), Ready ("Open CleanView Save now" ticked, Finish) and Didn't finish (a plain
  message, Try again, "Show what happened" opens setup_log.txt). The work runs in a runspace of
  its own (`$Work`, STA for the shortcuts' COM) and talks to the window only through a
  synchronized hashtable `$S`; every program it starts goes through `Run` (Start-Process into
  setup's hidden console, its output to `<root>\setup_log.txt`, so no window and no stderr
  trouble), and Cancel (asked first) stops the running program and what it started
  (`Stop-Tree`). Running it again skips what's there, so nothing downloads twice. The .bat
  starts it through conhost.exe (Windows Terminal ignores -WindowStyle Hidden) and says plainly
  when the zip wasn't extracted. If the window can't open it says the same in the console (also
  `-Text`), and notes why in the log. Keep install.ps1 plain ASCII (PowerShell 5.1 reads it as
  ANSI; other characters are made with [char]), and never give two variables names that differ
  only in case (PowerShell treats `$SIDE` and `$side` as one: the colours are `$Col...`).
  Tests: `CLEANVIEW_SETUP_ROOT` installs into another folder (shortcuts in a folder inside it,
  nothing opened), `CLEANVIEW_SETUP_SHOTS` saves each page as a picture and clicks through,
  `CLEANVIEW_SETUP_FAIL_AT`, `CLEANVIEW_SETUP_NO_CLEANLISTEN` (download as a new PC does) and
  `CLEANVIEW_SETUP_CANCEL_AT`; run on a desktop that's never shown (`tools/hidden_desktop.py`):
  a full install, a download install cancelled during the speech model and then run again, a
  failure; nothing showed on her screen. Not seen on her screen. Passed to Play, CleanListen,
  CleanRead and ReadAloud.
- No CleanView.exe where another antivirus is in charge (1.18.180, 2026-12-08; the owner: "when
  installed on computers with a virus software they always alert on the clean programs. why is
  that?", "avg. it says warning and says it put it in the sandbox", "it was the exe file but it
  did close after about 10 seconds of scanning it", then "i guess skip the exe", "for all
  programs", "Yes, release it"). CleanView.exe is pythonw.exe with its description and icon
  changed, so it has no signature and is a file no other PC has: AVG (and Avast, Norton...)
  hold such a file back to check it. `launcher.other_antivirus` asks Windows (PowerShell,
  hidden: Security Center's AntiVirusProduct names other than Defender, and
  Get-MpComputerStatus) and answers [] when Defender is running normally with real-time
  protection on (this PC lists an old McAfee trial while Defender is in charge), otherwise the
  other names; any trouble is [] (as before). Kept `AV_DAYS` (2) in APP_DATA\antivirus.txt.
  `_own_exe_ok()` (Smart App Control off and no other antivirus) decides in `as_own_exe` and
  `start_app`; otherwise CleanView runs under the venv's signed pythonw.exe and Task Manager
  says "Python" on that PC. `CLEANVIEW_ANTIVIRUS` for tests ("" none, else a name).
  Passed to CleanListen (whose launcher makes CleanRead's too), Play and ReadAloud. Not tried
  on a PC with AVG. `test_own_exe`.
- Underwear judged by context (1.18.181, 2026-12-08; the owner, of The Rookie S1E1, teens, Claude,
  made on 1.18.179: "there is scene of bra and panties - this normally not necessarily an issue,
  but its implying a intimate relationship happened...it did good and removed the scene after,
  but it did leave that scene", "immodest clothing filter would remove no matter context - no
  immodest filter, CleanView needs to look at context"). The morning-after scene was cut from
  25:30 (a passionate kiss widened by the final review to the couple's talk), but the shot of
  her in her underwear before it (25:18-25:30, under the song) stayed; she cut it herself.
  `cc.PIC_RULES`: someone in underwear or half-dressed is part of a sex scene, whether or not
  immodest clothing is ticked and even with no other intimate scene near, when the context shows
  the couple has just been or is about to be intimate (dressing or undressing in front of their
  partner, a partner in the room or bed, clothes on the floor, a room they share, the morning
  after, talk of the night before); underwear with nothing that suggests it (alone dressing for
  work, a changing room, a doctor's exam, a disguise) is only immodest clothing. The same in
  `OPT_TEXT["sex"]` (both: the dialogue readers' and the pictures') and the AI helper's bed
  question (`ai.LOOK["bed"]`). Not done for the AI helper: an underwear find with Immodest
  clothing off gets no closer look at all (only bed, kiss and nudity finds do), so without
  Claude/ChatGPT/Gemini such a shot is still only caught when it's also a bed find. Taught for
  the-rookie S1E1 (a new show entry): her own cut, from 5.5 s after "Hey, hey Everybody put your
  glasses up..." to 1 s before "Tell me again why we can't go out for breakfast?", Sex scene, for
  sex/implied/immodest. `test_rookie_underwear.py`.
- Filters ticked after a scan are added to it (1.18.182, 2026-12-08; the owner: "there needs
  to be a way I can rerun episodes with filters I forgot - example this mornning I ran some
  episodes but forgot the loud music and I want to run just that, but I don't want to reset all
  the filters"). Start cleaning, after the same-choices question (`saved_scan`), asks for videos
  whose kept scan differs only in having less ticked (`engine.scan_to_add`: filters ticked since,
  kissing from keep to a cut, word groups, her own words; anything unticked, another age, AI,
  language or a changed setting is a new scan as before): `add_ask` "...scanned before without
  Loud music. Look for just that and add it...?" (`added_names`, `ADD_NAMES`). Yes puts
  `job["add"]` in the job and the worker (`videoqueue.main`) runs `engine.add_filters`: it keeps
  the scan as `before_adding.json`, runs `analyze` with only what's added ticked
  (`adding_opts`; the speech, sound and picture scans kept in the work folder are used again),
  and `merge_added` adds its finds to the earlier scan: her ticks and its finds unchanged, a line
  found again gets the new filter in its types, new scenes numbered after the others and their
  stills made again (the short look wrote over the first scenes' stills), loud music and screen
  words added, the short look's notes about the whole scan left out (`WHOLE_SCAN_NOTES`), and a
  note "Added to the earlier scan, with your ticks from before kept: 28 stretches of loud
  music."; then `add_new_lessons`. Its options become the earlier ones plus what was added, so
  the next time it counts as made with those choices. If anything fails the earlier scan is put
  back. Only loud music added asks no final review (`NO_REVIEW`, `no_final_review`), and nothing
  only added asks about the internet. On her Rookie S1E2 (Claude, this morning): 0.7 s, no
  Claude call, 28 stretches of loud music, every tick kept; all 30 Rookie episodes she scanned
  today are offered it (their sound scans have the loudness). Not seen on her screen.
  `test_add_filters.py`.
- Her Rookie clean copies scanned again (1.18.183, 2026-12-08; the owner: "I just did a re run
  on a batch of clean episode for the music - and I was actually surprised how much CleanView
  missed!", then "Yes, all three"). She picked the 20 clean copies (Teens, Claude), so each was
  a whole new scan. Most of what it found wasn't missed: words the copy's subtitles show blanked
  ("—") that Claude guessed at, already silent; Flirting conversations offered unticked; names
  misheard ("Screw Trapp"). What was real: (1) about a dozen words muted the first time were
  heard again, their first sound left in. S1E2's "pain in my a**" was heard 0.24 s after it
  was said, and with talking right up to it `snap_edges` started the mute only 0.15 s early;
  in that season 211 of 263 heard words had no pause before them (music under the talking). A
  word's start is now looked for `START_MORE` (0.15 s) further back than its end, and with no
  pause the mute starts `LATE_START` (0.3 s) early (S1E2's now starts at 2431.94, the word
  from about 2432.0; it was 2432.09). Words snapped this way are marked `"early"`; `render`
  starts older ones `START_MORE` earlier (`early_starts`, `SNAPPED`), so a clean copy saved
  again from an earlier scan gets it too. (2) "fancy-a**" (S1E7) wasn't on the list: the hyphen
  is dropped and only listed joined forms counted. `MODERATE` takes any "something-ass" of 3+
  letters, not after l, r, p, m, b, c, s or v (class, glass, grass, brass, pass, mass, bass,
  sass, harass, compass, carcass, molasses, canvass) nor "pansy" (a slur). In the 272,118 past
  lines here it adds only grown-a** (11), pain-in-the-a**, fancy-, rank-, bare- and
  Team-Six-a**. (3) A clean copy picked to clean again whose original was scanned:
  Start cleaning asks first (`original_ask`) and Yes makes the job the original's, with its
  scan used again or what's been ticked since added (`engine.original_scan`: `original_of`
  finds the original beside the "Clean" folder or in the same folder, any video kind;
  `work_of` its views folder by the path written either way, "/" chosen or "\\" dropped);
  the clean copy is made again from the original and replaces the old one. No: the clean copy
  is scanned as before. Not fixed (the picture AI's run-to-run differences): S1E17's two
  campfire kisses, S1E3's couple in bed at the start, S1E5's lingerie scene judged "not an
  issue" the first time. Play's player needs `early_starts` for older scans (told).
  For CleanListen, CleanRead and CleanStream: the "something-a**" rule (and CleanListen's
  `snap_edges`). `test_clean_copy_again.py`.
- Qwen 3.5 looks at the pictures (1.18.184, 2026-12-08; the owner asked whether a newer model
  would help, chose "test qwen", and, told the results, "can we replace the model with the
  new"). `ai.VISION_MODELS` starts with "qwen3.5:9b" (6.6 GB, Q4_K_M, vision and thinking built
  in; `think=False` turns the thinking off, as with instruct). Tested here on 218 past scenes
  Claude had judged (`frames.json`: gore 24 real / 146 not, kiss 24 / 3, bed 17 / 4), the same
  questions as the closer look (`second_look`): it agreed with Claude 42% of the time
  (qwen3-vl:8b-instruct 28%), bed scenes 11 of 17 cut (9), kisses 19 of 24 (18), false blood
  100 of 146 cut (132); real blood 10 of 24 sure and 12 unclear, offered unticked (instruct 16
  sure, 4 dropped; Qwen 3.5 dropped 2), 2.5 s a scene (11 s, but a save was running then).
  Both still cut most false blood: weak spot 2. On this PC's RTX 5070 Laptop it ran 13% on the
  processor. The dialogue stays with qwen3:8b: on the 25 lines her reports showed it missed
  Qwen 3.5 caught 2 (qwen3:8b none, with 11 wrong flags to its 4), not worth a second download.
  Every install downloads it once on "Getting ready" ("newer AI models", `_upgrade_mark`'s name
  follows the first model, so the 3 tries start again); until then, or with an Ollama too old
  to run it, instruct is used (`ensure_ai` goes down the list). The old models stay installed.
  A saved scan still counts (`clip_signature` is the picture scan's, not the closer look's
  model; the scan notes which model looked). Not tried on her laptop (GTX 1660 Ti, 6 GB:
  partly on the processor, as instruct is). To go back: drop "qwen3.5:9b" from the list, or
  `CLEANVIEW_VISION_MODEL=qwen3-vl:8b-instruct` on one PC. `test_picture_model.Qwen35First`.
- The old picture models are taken off the PC (1.18.185, 2026-12-08; the owner: "can we just
  replace the old model off peoples pc on update", "can the new model be used on both clean
  view", "an delete old"). `ai.remove_old_pictures` deletes `OLD_PICTURE_MODELS`
  (qwen3-vl:8b-instruct, qwen3-vl:8b, qwen2.5vl:7b, ~6 GB each) through Ollama's /api/delete,
  started once in the background after the newest picture model gives a real answer
  (`_tidy_after_answer` from `chat`, `_tidied`), so a PC whose Ollama can't run Qwen 3.5 keeps
  the old one. Never: a model another CleanView install on this PC still asks for first
  (`_wanted_elsewhere` reads `%LOCALAPPDATA%\CleanView*\app\cleanview_ai.py`; CleanView Play
  has its own copy, and would download it again), when `CLEANVIEW_VISION_MODEL` forces one,
  the dialogue model or anyone else's models. What went is noted in
  APP_DATA\old_models_removed.txt. Tests talk to the real Ollama here, so `support.py` sets
  `CLEANVIEW_KEEP_OLD_MODELS` and none is ever removed by them. Going back to an old model now
  means downloading it again. Play makes the same switch (told). `test_old_models_removed.py`.
- Qwen 3.5 reads the dialogue, and reads each conversation (1.18.186, 2026-12-10; the owner:
  "can training improve that number", "can we change the wording for 3.5", "Yes, test it", "Fix
  it, test again", "Offer them unticked", "can we make it better still", "Thorough + words").
  Measured on 8 episodes Claude had read (Bones, The Closer, The Rookie, The Resident, Castle,
  The Lincoln Lawyer, Person of Interest, Gummi Bears: 289 lines Claude muted for the dialogue
  filters ticked), the AI on this PC caught 12 (qwen3:8b and Qwen 3.5 alike). Now:
  `ai.TEXT_MODELS` starts with "qwen3.5:9b" (already there for the pictures: nothing more to
  download, no switching models on the card; qwen3:8b the fallback); `classify_dialogue` no
  longer says three times to flag only what it's sure of ("Flag every line that fits", jokes
  and innuendo included; its second question still checks each): 18. `ai.talk_check` (from
  `find_lines`, the AI on this PC only, after `sexual_talk`) reads each conversation
  (`conversations()`): where talk about an affair or about sex starts and ends
  (`TALK_TOPICS`, for casual/sexref; "only the lines that are themselves about it, usually one
  to four"; the quote must be in that stretch; the stretch asked again on its own; with
  coroner talk off a case-talk stretch is skipped, `case_talk_only`), then each line kind on its
  own (`TALK_LINE_KINDS`: sexref, crude, bullying, flirt; asked together, Qwen 3.5 found none
  of Gummi Bears' name-calling, one at a time 6 of 17), each line then asked again with the
  dialogue around it. All together: 100 of the 289, with 99 lines Claude didn't mute (about
  half fair, the rest of an affair conversation; half not: a detective's questions around it,
  medical talk as crude), so a line only these checks find is offered unticked
  (`TALK_UNTICKED`, its `why` and `hint`). About 2 minutes more an episode on this PC.
  Every answer is capped (`chat(most=)`, Ollama's `num_predict`; 300 for a conversation, 20
  for a yes/no): a question past its timeout keeps the model writing on the graphics card, and
  two of the test's ran 15 and 27 minutes. The PC blue-screened once during the tests (0x116,
  08:33). Rude words (Gummi Bears' name-calling, every one an insult in the 263,486 past lines
  here): pipsqueak(s), puny, and the phrases "pip squeak(s)", "fat one", "small fry", "you/little
  shrimp" (not kung pao shrimp, shrimp puffs), "you big bully". Not tried on a whole scan or her
  laptop. To go back: drop "qwen3.5:9b" from `TEXT_MODELS`, or skip `talk_check` in
  `find_lines`. For CleanListen, CleanRead and CleanStream: the words. `test_talk_check.py`.
  Also in 1.18.186, a smaller file when saving (the owner: "is it possible to add a compression
  choice when saving a file on clean view to save disk space like hand brake does", "it would
  only be available on save which only i use", shown stills of the gentle clean-up at three
  sizes, then "yes use regular save and add a compressed option smaller"). The Save to step has
  "File size": Regular / Smaller (compressed) (her wording, `SIZE_CHOICES`, `SIZE_SAID`; saved as `size` in the settings,
  not in `DEFAULTS`, so a saved scan still counts; read when Save is pressed, `_save_size`, as
  the picture choice is); the left list says "· smaller". `render(size="smaller")` makes the
  picture again as H.265 (`engine.SMALL_ENCODERS`: hevc_nvenc cq 27, hevc_qsv, hevc_amf,
  libx265 fast crf 24 last; `working_encoders(smaller=True)`; usual encoders passed in are
  swapped for these), tagged hvc1 in the .mp4; with the gentle clean-up at about 2.5 Mbit/s, up
  to 4 (`SMALL_BIG_ARGS`). A video that's H.265 or AV1 already and has nothing else changing its
  picture is copied (`ALREADY_SMALL`, "already saved the small way"). The report says "Saved
  the smaller way (H.265)". The room needed counts it at `SMALLER_SHARE` (0.6). Measured on a
  30 s DVD-sized Gummi Bears clip (shown to her as stills): 14.2 MB the usual way, 8.7 MB as
  H.265 (crf 23, medium; the shipped setting is crf 24, fast, not measured on a real episode).
  Windows' own Media Player needs Microsoft's HEVC add-on for these (said on the page); VLC,
  phones and most TVs play them. The graphics cards' H.265 encoders weren't tried here (the
  card was in use); libx265 was. `test_smaller.py`.
- Who the couple is follows what was described (1.18.187, 2026-12-10; the owner's screenshot of
  NCIS: New York S01E05's "Intimate scene · two men" + "Sex scene" card, the closer look's "A man
  and a woman lying in bed together." and Claude's "Shirtless man and woman in bed, morning after
  hookup": "we need to tech the model to be more accurate in labeling ... it flagged it 2
  different ways"; it was rightly cut). The picture model fills in its "who" apart from the
  sentence it writes. `ai.who_seen(who, see)`: two men or two women becomes a man and a woman
  when the description names a man (man, guy, boy, husband, boyfriend) and a woman (woman, girl,
  lady, wife, girlfriend) within 60 characters and doesn't say "two/both/the men/women..."
  itself (he/she/his/her don't count: "two women, one in a man's shirt" stays). Used on the closer
  look's kiss and bed answers (`second_look`), and when Claude, ChatGPT or Gemini's look at the
  picture confirms such a scene (`couple_as_seen`: their find's "who", else their words), so the
  card's label changes (the cut doesn't). In the past scans here 12 kiss/intimate scenes were
  called two men or two women; this makes 4 of them a man and a woman (that NCIS one, The Rookie
  S02E19 and S02E20, The Resident S01E14's kiss Claude called "Man & woman kiss"), and the 8
  others stay (The Resident's real ones among them). `test_couple_label.py`.
- Picture and File size are chosen beside Save (1.18.188, 2026-12-10; the owner: "should we move
  the gentle cleanup tick to the save part after a scan is done", "both. and make it plain
  english what each one does and what it can save", and asked to see a screenshot first). They
  were cards on the start page's Save to step, which now says only that they're chosen beside
  Save. The review page's footer has a row above "Saves to": "Picture" (As it is / Gentle
  clean-up) and "File size" (Regular / Smaller (compressed)), `_save_choices`, and under it two
  plain lines (`save_how_text`, `save_how_lbl`) worked out for these videos: what the picture
  choice does, how much longer saving takes and how much bigger the file gets (or that HD
  videos are kept), and what Smaller saves here ("would save about 436 MB here" while Regular is
  chosen). `_clean_bytes(picture=, size=)` works out either choice; a change updates the lines
  and "About ... free there" at once and is saved straight away (`_keep_save_choices`, keys
  `picture` and `size`, as before). The left list no longer says "· gentle"/"· smaller".
  Screenshots made on a desktop that's never shown (`tools/hidden_desktop.py`, PrintWindow).
  `test_save_choices.py`.
- A copy without cleaning (1.18.189, 2026-12-10; the owner: "what if someone wants to convert to
  the h265 withouut scanning and also gentle clean", then "lets build just a save and gentle
  cleanup button"). Step 4 has a card "Just want it smaller, or a cleaner picture?" with "Copy
  without cleaning…" (`copy_without_cleaning`): each chosen video's work folder is made in the
  background (`engine.copy_work`: APP_DATA\copies\<hash>, analysis.json with `probe`'s info,
  its own subtitles for the copy's subtitle track, nothing to clean), then the copy page
  (`show_copy`, page "copy"): the videos, the same Picture and File size row and plain lines as
  beside Save (`_save_choices`), where it saves, "Save copy"/"Save copies" (`_save_copy`: As it
  is with Regular says to choose one; the room check) and "◀ Back" to step 4. Saving is the
  usual save (`save`, "Saving the copy…"); `render(copy_only=True)` (from the job's "copy")
  names it "<name> (smaller)", "(cleaned up)" or "(cleaned up, smaller)", writes no report,
  and refuses with a plain reason when nothing would change (`COPY_SAME_HD`: HD with the
  gentle clean-up and Regular; `COPY_SAME_SMALL`: already H.265). The done page for copies is
  `_copies_done` ("Start over"). Like a clean copy it keeps the main soundtrack only. Not seen
  on her screen; screenshots made out of sight. `test_copy_only.py`.
- Hearing-impaired subtitles first (1.18.189, 2026-12-10; the owner: "can you find the hearing
  imppaired subtitles for when a movie starts scanning", "instead of regular"). Two parts:
  downloads (`hi_first_score`, used for the first download and `subtitle_order`): the site's
  own score used to win over the hearing-impaired preference, so a regular set for the same
  release or the very file came first; now a hearing-impaired set for the right movie or
  episode (`_right_one`: its name, or show, season and episode) is always first, one for
  another movie isn't. And the video's own: 333 of the 396 scans here used the video's own
  subtitles or an .srt beside it, nearly always without sound descriptions; when they don't
  look hearing-impaired (`looks_hearing_impaired`: 3% of lines with [sounds], (sounds) or a
  NAME:), hearing-impaired ones are looked up online too while it listens
  (`hearing_impaired_instead`, kept as hearing_impaired.srt/.txt in the work folder, a "none"
  remembered, an error not) and used instead when they line up `HI_LINES_UP` (60%) after
  being re-timed to what was heard (`sync_cues`); the note says so. On real lookups here
  Pollyanna (1960), Castle S02E10, Forrest Gump, The Closer S01E01 and Black Beauty all got
  hearing-impaired ones (without a real file to match exactly, as before). Not tried on a whole
  scan of a real video. `test_hi_subtitles.py`.
- Voices from the subtitles' speaker labels (1.18.189; the owner: "would this help
  differentiate men and woman and children?", "can you build the hearing impaired change you
  talked about first", then "it identifies more people, but will it help the checks?").
  `voices_from_labels` (after `name_voices`): a label like MAN, WOMAN #2, LITTLE GIRL, OLD MAN
  ON TV (`label_kind`, `LABEL_KIND`; not BOTH, ALL, DISPATCH, LITTLE MAN) sets its own line's
  man/woman/child guess; a name said on 3+ lines whose voice guesses mostly agree (60%,
  `NAME_VOICE_LEAST`/`NAME_VOICE_SHARE`) gives that voice to all its labelled lines, and to the
  unlabelled lines of the voice the subtitles named only where the guess couldn't tell (the
  speaker numbers lump people together: that would have overruled 956 sure guesses). The
  voices note says how many. On the 397 past scans here with voices it changes 1,089 lines'
  guesses in 99 scans (99 labelled MAN/WOMAN..., 445 of a name, 545 unsure). Only checks that
  use the voice guess gain: same-sex relationship and flirting (the readers see "man's
  voice"), and the picture scenes called two men/two women offered unticked when a man's and a
  woman's voice are heard (`picture_voices`). None of the changed lines in those past scans is
  near a same-sex line or scene (they had few labels; hearing-impaired subtitles have more).
  `test_voice_labels.py`.
- Couples taught from the past scans (1.18.190, 2026-12-10; the owner sent two videos of men with
  long hair, then "yes teach and i will find more"). Every kiss and bed scene in the 400 past
  scans here called two men or two women by the AI on this PC (11) was looked at on its contact
  sheets: all were a man and a woman. Six were The Resident's Mina, a woman with very short hair,
  kissing a man ("two men"); one a woman with long curly hair and an older man, four couples in
  bed ("two women"/"two men"). Claude never got one wrong (every "two men"/"two women" in its
  saved answers is a real couple), and since 1.18.187 its "man & woman" replaces such a label;
  the fix is for the AI on this PC. The closer look's `WHO_HOW` now also says short hair alone
  isn't a man (make-up and earrings as clues, each of the two looked at on their own). The
  picture AI's who-guess when the closer look didn't say (`clip_who`, `CLIP_WHO_SURE`): on the
  159 man & woman scenes its "a man and a woman kissing" averaged about 0.3, so over the old 0.5
  it called 11 of them same-sex (5 of the 11 wrong ones); same-sex now needs 0.7, man & woman
  0.5, else no who (the stricter kiss setting, as before). Of the 248 kiss/bed finds in those
  scans it now calls 4 same-sex, none a couple (two men fighting, a man at a door, a woman asleep,
  two men face to face; all ruled out by Claude). No real same-sex kiss is in the picture scans
  here, so a taught who-check (on the picture AI's view, like `picture_taught.json`) couldn't be
  made: it needs pictures of both. The closer look's new words weren't tried on the graphics
  card. `test_couple_who.py`.
- A vet operating on an animal is Medical (1.18.191, 2026-12-10; the owner, looking for surgery
  clips to teach from, sent a vet getting a dog ready for an operation; asked whether that
  counts: "yes. it should count"). Told to every reader: the AI on this PC's closer look
  (`ai.MEDICAL_ASK`: a vet operating on or treating a living animal; not meat at a butcher's or
  in a kitchen), Claude, ChatGPT and Gemini (`cc.PIC_RULES`), the wanted text (`PIC_TEXT`,
  `OPT_TEXT`). The start page's label is unchanged. Her clips (Facebook, Instagram) are listed in
  `training\couples\clips to look at.txt` beside the repo; none opened yet (the built-in
  browser needs each site approved once in the Claude app on the PC). `test_medical.AnimalsToo`.
- A regular dentist stays (1.18.192, 2026-12-10; the owner, after a dentist clip: "if its just
  regular dentist it can stay. if there is lots of blood and medical is ticked it should be
  cut"). The closer look's gore checklist doesn't take a little blood on teeth, gums or cotton
  at a dentist's as "blood" (`LOOK["gore"]`), and a dentist's chair is a medical setting
  (`MEDICAL_ASK`), so a lot of blood there is Medical, not Graphic violence; Claude, ChatGPT and
  Gemini are told the same (`cc.PIC_RULES`), and the wanted text (`PIC_TEXT`, `OPT_TEXT`). The
  dentist's numbing shot is still a medical needle (the needle check, `LOOK["drugs"]`, as
  before). A vet's checkup was never Medical (only operating, wounds, needles).
  `test_medical.TheDentist`.
- Her reports on the desktop (1.18.193, 2026-12-10; 11 refined reports: Bones S1, NCIS: New
  York S1E1-7, Tracker S1, The Rookie S1E11-20, The Resident S1 and S2; the owner: "go through
  them", then "Yes, build them"). Read by helpers, each find checked against its dialogue here.
  Tracker's episodes got the 2001 show's subtitles in 8 of 13 (2-7% lined up, so none used; the
  2024 show's line up 91%): the site scores the older show higher (its "year" matches a file
  with no year). The year of the show whose subtitles lined up is kept by show name
  (`SHOW_YEARS_FILE`, `remember_show_year`, from `why`'s "(2024)"; `show_years`), and
  `hi_first_score` puts that show's first (`SHOW_YEAR_FIRST`, above `HI_FIRST`) when the file
  has no year; `subtitle_order(episode=True)` tries each year's best before a second of the
  same; kept subtitles of the other show are looked up again (`other_show`), and every episode
  tried before is tried once more (`SHOW_YEAR_LOOKUP` in other_subtitles_tried.txt). Bones: 22
  skeletons on the lab table were cut as "Gore · bone showing" (all unticked by her): the gore
  checklist says "bone sticking out of a wound or flesh", and "a clean skeleton, skull or bare
  bones (no flesh or blood on them)" is a non-gore item after index 6, so `GORE_INSIDE`
  (`GORE_SEEN[2:7]`) still holds the same five. "...would cause the tearing of the medial head
  / of the gastrocnemius muscle" was muted as an explicit finding: not with a muscle, ligament,
  organ... in the next 10 words (`TEARING_NOT`; the only past line here it changes). Her copy's
  WebVTT pieces joined into the subtitles ("This is a crime scene. WEBVTT X-TIMESTAMP-MAP=...")
  are dropped (`VTT_HEADER`; not NOTE, which all-capital captions use) and "&amp;" is unescaped
  (`parse_srt`). The Rookie: a "d***" heard ~40 s after the last line, over the end credits, was
  muted in 9 of 10 episodes: a word heard (not in the subtitles) over `END_CREDITS_GAP` (20 s)
  after the subtitles end, when they run to within `END_CREDITS_TAIL` (180 s) of the end, is
  offered unticked (`over_end_credits`, `m["after_end"]`, the review page's `END_CREDITS_NOTE`,
  and the final review is told). In the 366 past scans with subtitles here only a two-part
  cartoon's half-length subtitles came near it (hence the tail). "screwed": she ticked it herself
  three times in Tracker and "Sully screwed up" went through: `MILD_SLANG` has "screw(ed/s/ing)
  (it/that/this/him...) up" and "screwup(s)", not a face, courage or paper screwed up, nor
  screwed up into/onto; and "screwed <someone's/his...> <x>" mutes just "screwed", not with a
  face, a lid, a bolt... or in/on/down after. In the past reviews here 56 lines are newly muted,
  all "messed up". For CleanListen, CleanRead and CleanStream: the screw phrases.
  `test_reports_dec10.py`, `test_tracker_subtitles.py`.
- Burned and rotting bodies are gore, "son of a" goes with its swear, and a line the review
  adds says its filter (1.18.194, 2026-12-10). Gore (the owner: "Yes, after my scan", "Yes,
  build and test"): Qwen 3.5 was run on the 170 gore scenes Claude had judged (24 real, one of
  them mislabelled; 146 not). The 2026-12-08 score ("100 of 146 false ones cut") hadn't counted
  the verdict's `medical`, which `decide_picture_scenes` drops with Medical off: counted as the
  app decides, none of the 146 was cut, and the weak spot was real gore (8 of 23 cut, 9 offered
  unticked, 6 missed), mostly charred bodies and rotting remains ticked "none of these".
  `ai.GORE_SEEN` has "a burned or charred body or body part" and "a decomposed or rotting
  body" (`GORE_BURNED`, counted as Gore; `GORE_SAID` takes charr/rott/decay), and the question
  says a burned object with no body, old dry bones in the ground and an ancient mummy are
  neither. After: 12 of 23 cut, 6 offered, 5 missed; of the 146, four wrongly cut (a burned
  shoe and bag, old bones in dirt, a clothed body, beetles on burned remains) and two shot men
  called blood (right, and only cut with Graphic ticked). Thinking (the Play chat's idea, the
  owner: "yes"): `chat(think=True)` and `second_look` asking a can't-tell scene again
  (`THINK_AGAIN`, `_verdict`) are built but off: 23 scenes at a median 95 s each (39 minutes),
  no real scene gained and 5 real ones offered before became a plain no. Words (the owner, of
  "You son of a b****" with only the last word starred: "Son of a need muted as well (when used
  as profanity)"): `cvcore.son_of` puts "son(s) of a" and "sons of" into the mute of the b-word
  after them (35 past lines here; "son of a preacher man", "the Son of God", "son of a d***
  fool" unchanged). For CleanListen, CleanRead and CleanStream too (`WAITING_ON_CLEANLISTEN`).
  The review (the owner, of four lines of one woman's love letter to another shown only as
  "Found by AI": "you need to mark things like this better ... this is 2 woman and its not
  flagged that way"): `cc.REVIEW_TYPES`, `review_types(opts)`: each missed line and scene gets a
  "type", one of the dialogue filters ticked, and two men's or two women's romance is samesex
  with a "why" that says who it's between. `apply_review` gives the line `types` [filter,
  "claude"] (so it's under that filter's heading with both chips) and a scene
  `review_scene_kind` ("Same-sex romance" or the filter's label, then "Found by AI"). Reviews
  made before are unchanged until "Review everything again". Not tried with a real Claude
  answer. `test_think_again.py`, `test_review_types.py`, `test_reports_dec10.SonOfA`.
- Graphic violence is someone badly hurt by someone else; Blood from accidents box (1.18.200,
  2026-12-14; the owner, of X-Men: The Last Stand: "in the movie it had a gauxe on the ground
  from a blood nose and it cut for graphic violence", "also it needs to differentiate more.
  graphic violence is when someone severely hurts someone else", "can it differntiate the
  blood. like if someone is cooking and cuts their hand, that note violence", "what if we add
  a tick for just blood from accidents that is default off for teens adults. so if its a
  nosebleed or something minor its not ticked to checkoff"). The local closer look's blood
  checklist (`ai.LOOK["gore"]`) gained `NOSEBLEED` ("a nosebleed, or a little blood on gauze,
  a tissue, a cloth or a bandage") and a required "cause" (`CAUSES`: attacked / minor /
  accident / other / unclear, `CAUSE_ASK`); `_verdict` keeps `cause` and `little` (only the
  nosebleed item, no wound or insides). `decide_picture_scenes`: Gore stays Gore; a little
  blood from an attack is Violence (a punched nose); accident or minor (or a little blood,
  unclear) is `ACCIDENT_BLOOD` "Blood from accidents", cut when the new `accidents` box is
  ticked, otherwise offered unticked (`ACCIDENT_KEPT`) when it or Graphic is ticked; "other"
  (illness, a hospital) is offered unticked as Graphic (`NOT_ATTACKED`); attacked or unclear
  is Graphic violence as before. Answers saved before have no cause: as before. Claude,
  ChatGPT and Gemini: "accident blood" in `cc.PIC_KINDS` and `cc.VIOLENCE_LEVELS`, the rules
  say graphic violence is someone badly hurt by another person (a nosebleed, small cut, split
  lip or bloody tissue isn't), accidents are never Disturbing any more; `PIC_TEXT`, `OPT_TEXT`,
  `PIC_LABEL`, `_pic_wanted` and the verify step's levels know it. The box: "Blood from
  accidents  (cuts, nosebleeds, falls, crashes: no one hurt on purpose)" under Violence,
  ticked for young kids and kids, unticked in PRESETS for teens and adults; DEFAULTS None,
  so older settings follow Disturbing (which used to include them; its line is now "torture,
  executions, cruelty"). Graphic violence's line: "someone badly hurt by another person:
  bloody wounds, bloody bodies". Not tried with the AI helper on a real video (the graphics
  card); `test_nosebleed.py`, start page pictured on a hidden desktop.
- A man and a woman flirting isn't same-sex (1.18.201, 2026-12-14; the owner: "i notice a lot
  of wrong same sex labels", "it mislablled man and woman talking as same sex"). The readers on
  this PC see a man/woman guess for each voice; when both guesses are wrong, a man and a woman
  read as two women or two men (Free Willy's "Speaker 49 (a woman) compliments Speaker 47 (a
  woman)"; The Resident S3E17, Doll to a male doctor, "Hold on, handsome", both voices guessed
  a woman's). `ai.between_by_words` asks once more with no voice guesses (names, he/she, what
  someone is called, boyfriend/wife...) and wants the words that show it; a man-and-a-woman
  answer counts only when its quote is in the lines and could show it (`_shows_who`:
  `WHO_CUES`, handsome/pretty/sir/ma'am... `_SAYS_WHO`, a name from `who_is_who`), since small
  models lean to "a man and a woman" when they can't tell. `romance_scenes`: a same-sex find
  the words say is a man and a woman becomes "mf" (no scene); `classify_dialogue`: a samesex
  line it says so of loses samesex (its other kinds stay). "Can't tell", a quote that shows
  nothing, or no answer leaves it as before. Claude, ChatGPT and Gemini (`cc.TYPE_TEXT`,
  `review_types`): "handsome" is said to a man, a woman flirting with a man is never samesex,
  and when you can't tell both are the same sex it isn't. Of the 94 same-sex scenes and 262
  lines in the past scans here nearly all were real couples (The Rookie, The Resident,
  Tracker...); the wrong ones were voice guesses (3, two already offered unticked) and
  Claude's Doll scene. Not tried with the AI helper on a real video (the graphics card);
  `test_same_sex_by_words.py`.
  Also in 1.18.201, The Resident S4E7 (the owner: "resident S4 e7 - Cleanview missed 2 men
  kissing", "22:09", "up stills", "Every second, all", and "the 'I'll see you at home' stuff
  like that for same sex should be removed"). Jake and Gregg's goodbye kiss is under a second,
  between Claude's stills at 22:08 and 22:10 (this PC's check, once a second, scored it 0.05).
  Claude/ChatGPT/Gemini's look at the whole picture is now one still a second
  (`STILL_EVERY`, `SHEET_SECS` 20 s a sheet; `picture_review(step=)`, a found stretch
  reaching 0.75 of a step before and 1.25 after): twice the sheets, about twice the time and
  plan; step 3's note says "one every second" and "two long chats' worth". The chat's stills
  carry how far apart they are (`chat_sheets` -> (path, start, step); a video's sheets from
  before say nothing in `sheets/every.txt` and are 2 s). Taught for S4E7 a cut from "All
  right. I'll see you at home." to just after "Okay. Bye. Okay?" ("Kiss · two men", for
  `kiss_ss:all`): taught scenes can be for a kissing choice (`taught_ticks`: "kiss_ss:all",
  "kiss_os:passionate"...). A same-sex couple's everyday couple talk (goodbyes, pet names,
  "love you") is samesex for every reader (`ai.LINE_TYPES`, `cc.TYPE_TEXT`). Not seen here
  (the video isn't on this PC). `test_resident_s4e7.py`.
  Two stills a second where two people are close (the owner: "is it possible when 2 people
  are together to do 2 stills per second in clean view until they are apart", "Yes, add to
  1.18.201"). This PC's picture scan can't tell it (its "two people" share was over 0.5 in
  65% of S4E7), so the whole-picture look marks it: with kissing, sex scenes or nudity removed
  (`close_wanted`), `picture_review(close=[])` asks for "close" stretches too (`cc.CLOSE_ASK`:
  hugging, faces near, leaning in, lying together, a goodbye up close; not just talking near
  each other, a crowd, a doctor and patient), each a step wider; `close_spans` pads them
  `CLOSE_PAD` (1 s), joins ones within `CLOSE_JOIN` (2 s), at most `CLOSE_MOST` (15 min) a
  video; `close_sheets` takes a still every `CLOSE_EVERY` (0.5 s) of them (work/close_sheets)
  and `whole_picture` has them looked at as the whole video is; the finds join the others.
  How much longer it takes depends on how much of a video has people close; not tried on a
  real video with Claude. `test_close_look.py`.
- A couple's comforting touch, and big stills in the closer look (1.18.202, 2026-12-14; the
  owner, of S4E9 cleaned again on 1.18.201: "still spots in the cleaned copy - hand holding",
  "18:59", "19:12", "how did CleanView miss the hand holding? it wasn't subtle", then
  "Four-to-a-sheet stills" and "Yes, both"). Jake and Gregg on the bench waiting for news of
  Tina, leaning together and Gregg's hand on Jake's arm (18:57-19:14 in her copy). Tried with
  Claude (Opus) on that stretch at 20 small stills a sheet and 4 big ones (`picture_review(
  grid=)`, any size of sheet), with and without being told they're a couple: all missed it,
  since `PIC_RULES` said a touch comforting someone "at a hospital bed" is fine. It now says
  that between a couple any affectionate touch counts, comforting too (holding hands, a hand
  on the arm, back, knee or hand, leaning into each other); then all four caught it (and the
  bench before it, 18:35-18:57, the two pressed together while Kit talks). On S2E18's
  undressing (3:11 in her clean copy) the small stills were called immodest clothing (not
  removed) and the big ones part of the bedroom scene (removed), so the closer look uses
  `CLOSE_GRID` 2 x 2 at `CLOSE_WIDTH` 784 pixels, still two a second; `CLOSE_MOST` is 5
  minutes. Taught for S4E9 (samesex): from "Why is it taking so long? Hey, hey." (-0.5 s) to
  "Her blood pressure's dropping." (+1 s), "Same-sex affection · two men". Her "screwup" (27:20
  in tonight's copy) was muted there (silent over the word); the November copy had it.
  `test_close_look.CouplesComforting`, `test_resident_s4e7.BenchS4E9`.
  A proven couple's scenes together go whole (the owner: "its still pretty obvious that the 2
  men are 'involved'", "Lets add where if the episode obviously proves they are a couple, the
  scenes is removed"). The final review (`cc.review_types`, `COUPLE_SCENES`, only with
  same-sex ticked) lists every scene where a same-sex couple the episode makes clear
  (married, partners, dating, adopting...) are together as a samesex missed_scene, first line
  to last, even with nothing romantic said; `apply_review` cuts it. Not for one of them alone,
  a crowd, or friends. Tried with Claude (Opus) on S4E9: nine scenes of Jake and Gregg (the
  dinner party 2:32-4:01, at Tina's bedside, waiting, told of the baby, losing the adoption
  37:13-37:46), about 8.5 minutes. Cloud only: the AI on this PC has no final review. That same
  review called "I wasn't a screwup" a false alarm (a failure, not "screw you"), which unticks
  it; the review is now told 'screwed up', 'screw-up', 'screwup' count with mild words, as
  her ticks in 1.18.193 said. S3E17 (the owner: "another episode good for teaching"): Doll E.
  Wood is a man (Joseph) performing in drag; 1.18.201 wrongly said Doll was a woman (in
  `cc.TYPE_TEXT["samesex"]`, a comment, a test and the note above, where "Claude's Doll scene"
  was in fact right). Claude is now told a man in drag is a man, and his flirting with male
  doctors is samesex. Taught for the-resident (samesex): "Me? Me? Yes, you, Mr. Handsome.",
  "I will serenade you with Dolly's hit...", "You better give me some sugar."; for S3E17 a cut
  from "Hold on, handsome." to before "We're gonna order some more tests" (12:29-12:40).
  `test_same_sex_by_words.DollIsAMan`, `.CoupleScenes`, `.ScrewupCounts`,
  `test_resident_s4e7.DollS3E17`.
- Her The Rookie S3-S4 and The Resident S4-S5 reports (1.18.203, 2026-12-15; teens, Claude Opus,
  made on 1.18.202; the owner: "sent some reports for you to train on"). 56 videos, read by nine
  helpers and their finds checked against the dialogue; most of what they called misses were
  lines Claude's final review dropped that she left as they were (being drunk, potty jokes,
  case talk), so they aren't taught. From her own changes: (1) every line the review said
  "just the word" for in a sexual, sleeping-around, flirting or crude line, 11 of 11, she
  ticked whole herself ("Uh...four condoms.", "Drunk off his ass.", "Or, heck, that could be how
  they met."): `cc.WHOLE_WHEN_FLAGGED` / `whole_line_anyway` make such a line "remove" when the
  review parses it ("drunk" alone stays just the word, 1.18.137). (2) Words she ticked that no
  list had: "Screw Tim.", "Screw five seconds.", "screw school", "screw what anyone else thinks"
  (`cvcore.SCREW_DISMISS`, just "screw"; not "screw it in", "screw each one in", "screw holes"),
  "Jackson's screwed" and "How screwed am I?" (just "screwed", never the name;
  `SCREWED_NOT_BEFORE`), "screw with your head" (`MILD_SLANG`), "tear me a new one" (mild),
  hellbent and hellscape (`MILD`), and in `SEX_WORDS` skanky, putz (still a rude word too),
  perv(s), pervy, kinky, boob, sexy/sexier/sexiest, porn/porno/pornography, pimp(in'), genitals,
  genitalia. Left to the review (offered unticked as before): "Uncle Tom" (a real uncle's name
  too), "Fudge!" (food), "shoot", "lover", "Pain's a, uh, mother.", "Holy --". (3) Her clean
  copies: the review added lines whose only "problem" was a word the copy had already blanked
  ("— it.", "Blanked-out swear, most likely 'damn it'"); she unticked 89. `engine.blanked_only`
  skips such a missed line (a why about a hidden/blanked word, or quoted words the line doesn't
  have), and `cc.review` is told "—" is a word already muted. Picture scenes: the
  "Same-sex romance" finds on man-and-woman couples (Devon and Leela, Ellroy and Nell) were
  already ruled out by the closer look. `test_rookie_reports_1215.py`. For CleanListen,
  CleanRead and CleanStream: the words and the screw rules.
- The innuendo Claude missed in that Rookie report (1.18.204, 2026-12-19; the owner: "Teach the
  lines"). Each of the helpers' finds was read again in its dialogue; four were real. Taught
  for the-rookie: "I think that I have a girl crush." (samesex, S4E2) and "Can't wait to get
  horizontal." (sexref, S4E13), matching only themselves in the 453,880 past lines here; and
  two sound-muted stretches for one episode each (their lines are too short or too ordinary to
  teach): S4E3 "Order food, or..." to before "See, that's what I like about you." (27:01-27:09)
  and S4E9 "do you still feel you're terrible at intimacy?" to "if not proficient."
  (2:17-2:28). Not innuendo after all, so not taught: "Embarrassed he got on top of me so
  fast." (an officer knocked down), "Fast & Furious" fetish (a car fan), and The Resident
  S5E6's "Or maybe a root?" and "how cozy is this thing?" (two sisters on settling down, and
  one's van). Left, borderline: S4E11 "You guys didn't waste any time." (of a pregnancy).
  `test_rookie_innuendo.py`.
- The owner's Tracker S2-S4 and The Rookie S5 reports, 52 episodes (1.18.204, 2026-12-19).
  "drunk" was unticked by the final review 14 times of 14 as "not on their list" with Crude
  humor on: the prompt now says it's on the list, and `stays_drunk` in `apply_review` keeps it
  muted unless it was misheard. Her own ticks the lists missed: "screw with the police",
  "screwed a lot of people over", "fubar" (mild); "the bejesus", "Fork me", "Mm. Shoot."
  (minced); "don't have the balls" (crude words, only in the negative, not "...in the truck");
  "take a leak/whiz/dump" (crude, just the words); "handsy", "hot little number" (sexref).
  Swears cut off at the end of a subtitle: `cut_off_swears` ("You son of a" / "Shame on
  you!", "Holy --", "Oh, f...", "shoving this up your --"), only with a dash or dots, or when
  the next subtitle starts a new sentence (not in all capitals); swearing group. False alarms
  let go: "two-time felon", "the first two times", "a rotten leg over chicken". A short piece
  of a longer line of hers is only muted in its own video, like a short line (S5E20 "It's not
  a big deal."). Taught: eight lines for the-rookie, three for tracker, and S5E15 "Did you two
  ever...?" as a sound-muted stretch. Checked old against new over 295,610 past lines: only
  real ones new. Not taught: S5E11 "they used to bang together" (a gang), "Shoot." and
  "Goodness." alone. `test_reports_dec19.py`.
- The owner's The Rookie S2, Tracker S1 and Night at the Museum reports, 35 videos (1.18.204,
  2026-12-19; videos cleaned a second time). Nearly all right. Fixed: "isn't screwed", "s-screwed"
  (`SCREWED_AFTER`); a lone "Shoot." (`lone_shoot`: not an answer to a question, nor near guns);
  "Oh, my G--" (`cut_off_god`); the review may not untick "squat" (`stays_drunk`); "suck" heard
  for "Sacagawea" (`starts_name`, names only, offered unticked). 17 lines taught. Left alone: the
  strong word heard where the subtitles say "Back seat clear", "Park View at 7th" and "What now?"
  (likely misheard, but muting an ordinary word is safer than letting a real one through).
- Like CleanListen 1.17.118 (1.18.205, 2026-12-21; its word check, test_cleanlisten_words, found
  17 differences once CleanListen had 1.18.204's words): "kinky" hair, a ship's or a last
  "screw" (`SCREW_DISMISS_NOT_PREV/NEXT`), "screwed up" next to paper, a face, a door or "high"
  (`screw_literal`, only the word just before or after, as lines here have no sentence ends),
  "my own small fry", "his puny might", "putz around"; "bejesus" without "the". Over 303,448
  past lines this dropped only "I was once a small fry like you" (Gummi Bears), put back: "a"
  is not in `SAID_AT_NOT_AFTER`.
- A save stuck at 96% on a season's last episode, twice (1.18.204, 2026-12-19; the owner, on
  her laptop, with Smaller; then "can we make a way to save what is done so far and also tell
  what is wrong", "maybe a report to you also"). Nothing from it reached this PC, so the cause
  isn't proven; the likely one is ffmpeg's AAC encoder hanging on one spot (as Bones S1,
  1.18.174), after which the next way was the processor's slow H.265, to hang there again.
  Now a save that stops has its sound made alone another way (`make_sound`, `SOUND_WAYS`:
  "fast", then Windows' `aac_mf`; about a minute) and the same picture encoder goes again
  with it copied in (`build(sound=)`); in step to 0.03 s with the usual way, with cuts,
  surround and sound that starts late. `SAVE_STUCK_SECS` 120 (was 300; 300 in the last 3%).
  When every way fails the message says if it's the sound, the picture or the drive
  (`can_read_through`). Episodes saved in a save that was stopped or had failures aren't
  saved again (`save_key`/`saved_already`/`keep_saved`, `saved_so_far.json`, deleted once
  all are done). `SAVING`/`save_note()`: what it was doing, offered to send when a stuck save
  is stopped, fails, or was finished another way. An episode's half-made picture isn't kept.
  `test_sound_stuck.py`.
- Subtitles found whatever the title, fireballs aren't gunshots, Explosions box (1.18.199, 2026-12-14; the
  owner, of X-Men - The Last Stand (teens, laptop, 1.18.196): "it said some fireballs sound like
  gunshots", "why couldnt it find subtitles", "i want clean view to be able to look for
  subtitles regardles of the title", "if needs to adapt", "some titles are written
  differently", "it needs to use the title and date as clues", "if the title is mispelled and
  needs to look and see what matches could be for it", "then see what matches most").
  Subtitles: the name parser read "X-Men - The Last Stand" as "X-Men" with "The Last Stand" as
  another name, so the first film's came (3% lined up). `sub_video` now keeps a dashed movie
  name whole as "X-Men: The Last Stand". `hi_first_score` adds `clue_score` for movies: the
  share of the file name's words (release junk left out, `clue_words`; misspelt words count when
  nearly the same, `near_word`, difflib 0.8, 4+ letters) found in the film name and release
  names (up to 60), and the year (30). When nothing lined up, `_variant_subtitles` looks the
  title up each other way (`title_variants`: colon for the dash, punctuation off, S.H.I.E.L.D.
  as SHIELD, & / and, with or without "The", "Marvel's" and the like off, each word left out
  for a misspelling, each dashed part last), pools them all, and tries the closest film's
  first, the best of each film, `VARIANT_TRIES` = 4 downloads at most; each is checked against
  what was heard as before; episodes too (same season and episode only). Old scans look again
  once (`TITLE_LOOKUP` in other_subtitles_tried.txt). Lists only (nothing downloaded) here:
  X-Men's first try is now X-Men: The Last Stand (2006); "X-Men - The Lst Stand" and
  "Pirates of the Carribean (2003)" find the right film first. Sound: "Fire", "Crackle",
  "Whoosh, swoosh, swish", "Thunder", "Thunderstorm", "Fireworks", "Firecracker" joined
  `LOOK_ALIKE_SOUNDS` (heard more clearly than the gunfire in the same 3 s: not gunfire). Then
  "explosions": an explosion heard more clearly than the gunfire is now called "an explosion"
  (gunfire's higher weight named it "gunshot-like bangs" before); still cut, as before.
  Then Explosions became its own box under Violence ("should we make explosions its own line in
  violence?", "put the explosion line as its own, default unitcked for teen and adult", "can we
  use picture check and sound to determine explosions with violence vs regular explosions"):
  `explosions` in FILTER_KEYS, "Explosions  (blasts and things blowing up, with no fighting)",
  ticked for young kids and kids, unticked in PRESETS for teens and adults; DEFAULTS None,
  so settings and scans from before follow violence (`full_opts`), and `_bool_filter` counts it
  for adding a filter later. `violence_scenes(snd, cues, violence, explosions)`: a sound run
  that is only explosions (heard, or subtitles saying only explo/boom/blast, `SDH_EXPLOSION`)
  is kind "Explosions"; with gunfire, blows or screams it's "Violence". With the box unticked,
  `analyze` holds the explosion-only scenes and `explosions_with_violence` keeps one only when
  a Violence / Graphic / Gore / Disturbing scene (seen or heard) is within `NEAR_VIOLENCE` =
  3 s: it becomes Violence ("with violence by it") and is cut with that scene; the rest are
  kept. Only the local picture checks count for this: Claude's picture review comes later, and
  its kinds (`PIC_KINDS`) have no explosions. `OPT_TEXT["explosions"]` tells the final review.
  Sound check here, 472 saved scans: 694 windows heard as gunfire, 58 as explosions, none both
  (in gunfire windows the explosion score is 0.06 or under 99% of the time, and the other way
  round 0.19 or under): the tagger picks one or the other, so a fireball it takes for a gunshot
  hardly shows as an explosion at all; that's what the fire and whoosh look-alikes are for.
  Whether it picks right can't be told without listening to the clips (not on this PC).
  `test_explosions.py`; start page pictured on a hidden desktop (teens unticked, kids ticked). Scans
  saved before don't have them and are listened to again when violence is ticked. Not tried on
  her X-Men (the movie isn't on this PC). `test_subtitle_clues.py`,
  `test_shawshank.test_fireballs_and_thunder_arent_gunfire`.
- More room for the review list (1.18.198, 2026-12-14; the owner, of the save choices: "but
  they are blocking the finished screen", on her laptop). "Saves to … / About 391 MB · free
  there" and "Change…" moved from their own row above the buttons to between "Send what we
  refined…" and "Save clean copy" (`_save_where`, packed after the buttons so they keep their
  room; the path is cut to 30 characters there, `space_lbl.short`); the copy-only page too.
  One row less at the bottom. `test_save_choices.test_where_between_the_buttons`. Asked the
  same day whether the progress page's "starting the same videos again skips the steps
  already done" is still right: yes (pictures.json, the transcript, speakers.json and the
  sound are kept per video; every local AI answer in ai_answers and every Claude/ChatGPT one
  in answers).
- Every click shows the opening box, the box shows the logo, and openings are timed (1.18.197,
  2026-12-14; the owner, of 2026-12-13 on her laptop, with a screen recording: three
  double-clicks gave only "the blue spinning thing", the fourth the box, which said "Opening"
  for a minute, the fifth opened it; "if its updating and delays the start it needs to say
  updated with the file counter going up", "otherwise it needs fixed", "when it was doing that
  it didnt show the logo in the task bar but a file picture", "all logo on all placed used on
  all apps need to be checked", "send it out"). An update already says "Updating CleanView
  Save…" with "File 5 of 22" (1.18.128); hers said "Opening", so it wasn't one. In launcher.pyw:
  a click while another click's CleanView is starting but hasn't written open_pid.txt yet showed
  nothing; now it shows the box for it (`Waiting`: its pid once written, over when no one holds
  the locks; the box then closes on a window titled `SHOWN`). The box sets CleanView's
  `TASKBAR_ID` ("BookWorm824.CleanView", as CleanView.pyw's own_taskbar_id since 1.18.111)
  before its window, so under pythonw.exe (another antivirus, no CleanView.exe) the taskbar
  shows its logo, not a blank file. `_own_exe_ok` uses an older antivirus check as it is
  (`other_antivirus(wait=False)`; asking Windows could take up to 20 s while the box said
  "Opening"), and `_shortcut_jobs` checks again once CleanView is open. `note_open` writes each
  step with its time to APP_DATA\opening_log.txt (last ~300 lines): how long Windows took to
  start Python (`_started_ago`, GetProcessTimes), the box shown and why it closed, starting
  CleanView's part, the update check. `cleanview_learn.slow_openings()` puts the last 7 days of
  it in a "CleanView refined" report as "opening" when one was slow (box over `SLOW_OPEN` 20 s,
  Python's start over `SLOW_START` 8 s, an update check over 20 s, gave up, failed). Not
  known yet what was slow on her laptop: the next report with a slow opening will say.
  `test_opening_log`, `test_one_window`; tools/opening_box_check.py passed (12 checks).
- "single-sex" isn't sex talk (1.18.196, 2026-12-12; her laptop report of Criminal Minds S3E1,
  adults: "DORMS ARE STILL SINGLE-SEX." had "sex" muted). `LINE_WORDS["sexref"]`'s plain "sex"
  now also skips "single", "mixed", "one" (space or hyphen) and "same-", "opposite-" before it
  (it already skipped "same ", "opposite ", "your", "the fair"...). `test_reports_dec12`. That
  report (61 min: reading the dialogue 27.6 for 971 lines, 1.7 s a line against Tuesday's 2.7)
  still had 55% of qwen3.5:9b on her 6 GB card after she turned off Chrome's graphics
  acceleration, so the speed-up most likely came from fewer ticked filters (adults: fewer
  lines flagged, each of which gets a second one-line question), not more room on the card.
- The save choices stand out (1.18.195, 2026-12-12; the owner: "on the new save features i want
  to highlight the ovals a bit the gentle clean and compress", then "do the ovals"). Beside Save,
  "Picture" and "File size" are drawn like the ages on the start page: a whiter tray
  (`AGE_TRAY`) with a thin `LINE` edge, the choices not chosen in `AGE_TEXT`, the chosen one
  lit in `ACCENT` with white writing (`_save_choices`). `test_save_choices.test_ovals_highlighted`.
  Also tested that day and left out, nothing changed: for her laptop (GTX 1660 Ti, 6 GB; her
  Criminal Minds S1E11 took 80 min, reading the dialogue 39.8 and each conversation 11.1, with
  only 55% of qwen3.5:9b on its card), qwen3.5:4b (about 4 GB, all on the card) matched it on
  the 170 gore scenes (13 real cut of 23, 8 of 146 wrongly, ~1.4 s a scene) but on the 8-episode
  dialogue test muted 250 ordinary lines (243 with the line reader's old strict wording) against
  9b's 12; qwen3:8b with today's reading took 72 min here and muted 143. So 9b reads the
  dialogue everywhere.
- "Claude's findings on this video" (the Ask tab, 1.18.23, the tester: it had every movie he'd
  done) writes `Findings for this video.csv` with only the videos on the review page
  (`learn.findings_rows(videos)`/`write_findings`); `claude_findings.csv` still has them
  all, newest first.
- A clean copy that won't save (1.18.24, the tester's Snow White, 2026-11-07: four times at
  about the same spot, and nobody could see why; a made-up 83-minute copy with his cuts
  saved fine, so it's his file or PC): after every encoder fails, `render` tries once
  more the careful way (`build(careful=True)`: `-err_detect ignore_err`, `-fflags
  +discardcorrupt+genpts`, `-max_muxing_queue_size 9999`, no subtitles; the report says
  so). `save_trouble` says a full drive, a 4 GB (FAT32) drive or a locked file plainly
  instead; the error keeps every encoder's message, and the window offers to send it in
  (`_tell_save_failed`, kind "problem"). It was a full drive.
- Where it saves and the room there (1.18.25, the tester: "being able to tell it where to save",
  "estimate how many megabytes the clean copy will take... show it in the screen"): beside
  "Save clean copy" the review page says where it saves, about how big it'll be and how much
  is free there (red when it won't fit), with "Change..." (`_show_space`,
  `_change_save_folder`; it follows the cut ticks). `engine.clean_size`: the original's size
  without cuts (copied), with cuts the bigger of that share of it and 0.07 bits a pixel at
  24 fps (made again at a set quality). Saving asks first when there isn't the size plus a
  tenth and 200 MB free (`_room_to_save`, `room_needed`: choose a folder / save anyway /
  back).
- More than 100 mutes (1.18.26, the tester's Shawshank Redemption, 2026-11-07: every way of
  saving failed and it said the PC ran out of memory; Task Manager said 33%). ffmpeg won't
  read more than 100 terms added up in a row in one expression, and says "Cannot allocate
  memory". `_sum` brackets them in groups of 50 (good for about 2,000), and mutes and the
  quieter music get a filter for each 500 (`_mute_filters`, `_chunks`; tested to 20,000).
  The same in `cvcore._ranges`, which CleanListen shares. `videoqueue.memory_trouble`
  doesn't count ffmpeg's filter errors as running out of memory.
- The tester's Shawshank review (1.18.27, 2026-11-07, word lists only, no AI): four of the five
  "gunshot-like bangs" were cell doors, a typewriter, sobbing and a door. The tagger now
  also listens for those (`LOOK_ALIKE_SOUNDS`); in a window where one is heard more clearly
  than the gunfire or hitting (`MISTAKEN_SOUNDS`), it isn't counted. Older sound scans are
  redone once when violence is ticked. "the hardest screw that ever walked a turn" (the
  guard) isn't "screw that" (`screw_noun`: after "-est" words, "any", "no", "another",
  "prison"...). His 0:58:07 untick was Brooks's knife at Heywood's neck: his choice, not a
  false alarm. The Sisters/Bogs lines, the playing cards and "the Sodomites" were taught
  (sexref); "a bag of reefer" has no dialogue filter (drugs is picture-only).
- "queer" meaning strange (1.18.28, from CleanRead's The Boxcar Children report): not a
  same-sex word before "noise", "way", "look", "feeling", "sort", "fish"... or after
  "rather", "very", "looked", "seemed", "feel"... (`INNOCENT_NEXT`/`INNOCENT_PREV`, and in
  `web/words.js`). CleanListen's finder already left these alone; CleanRead offers them
  unticked as "older meaning". "you queer", "he is queer", "a queer couple" still count.
- Gunfire cuts from the first shots to the last (1.18.29, G.I. Joe: Retaliation clips
  the owner sent, 2026-11-08): quieter shots under the music just before or after found
  gunfire (`EDGE_GUNFIRE`, top sound in `GUNFIRE`, not a look-alike heard better) widen
  that cut; they never make one alone. The shooting at the car started 3 s before the cut.
  Her gunshot training sounds and 2,000 everyday sounds (ESC-50) showed the sound check
  already leaves doors, knocks and typing alone (`test_gunshots.py`).
- The owner's West Side Story report (1.18.30, 2026-11-08, AI helper, no Claude): "West Side
  Story.m4v" has no year, so every movie of that name scored the same online and the 2021
  remake's subtitles came first (22% lined up, none used: "every last buggin' gang" was
  heard as a swear, and the slurs went unheard). When the first subtitles don't line up,
  the best of each movie (name and year, hearing-impaired first) is tried in turn, up to
  `SUB_TRIES`, once per video (`other_subtitles_tried.txt`; `subtitle_order`,
  `other_subtitles`, `pick_subtitles`); the 1961 film's lined up 89%. Slurs added (strong,
  never fine): spic, Polack, wop, greaseball ("spic and span", "doo wop" and "a wop bop"
  aren't). "gay" beside another happy word ("pretty and witty and gay", "merry and gay") is
  the old word for happy (`gay_happy`). Taught (sexref): "'Cause your ma's hot for me", "Go
  walk the streets like your sister", "How's the action on your mother's side of the
  street"; a title note says the rumble's knife fight, Anita's attack and Tony's shooting.
  The local picture checks found only the last of those (weak spot 2).
- The owner's Red Eye report (1.18.31, 2026-11-08, word lists only, adults): every mute was
  right; the picture check's nudity, kissing and gesture scenes were false (the film has
  none) but all offered unticked, and left so. Missed: "Well, thanks for the quickie"
  (sexref), now in `LINE_WORDS` (not "quickie" alone: "a quickie divorce" is a line she
  kept). `LINE_WORDS["samesex"]` leaves "gay" beside a happy word alone too, like the word
  lists (`cl.GAY_HAPPY`).
- The chat looks at the picture (1.18.32, the owner 2026-11-08: told "near the beginning they
  are holding hands", it said it only sees the dialogue and cut a whole 49-second visit;
  told "you are supposed to view photos as well", it said so again). Its answer can ask to
  see stretches (`look_at`, up to 20 minutes, `cc.look_spans`); `cc.see` shows it stills
  every 2 s (`engine.chat_sheets`: the whole video's sheets when the picture was looked
  through, else just that stretch, 12 sheets a request) with what's said then, and its second
  answer makes the changes (cut just the tiles it's in). The chat hears what it saw next turn
  (`st["chat_seen"]`). The picture check could only report two women kissing: "couple
  affection" (holding hands, cuddling, an arm around each other) is asked for whenever the
  same-sex filter is on and becomes "Same-sex affection · two women/men"; a man and a woman
  isn't. Judged by context (the owner: "hand holding needs to be done by context"): a parent and
  child, friends, comforting at a hospital bed or praying together are fine. Cloud only; the
  local picture check doesn't look for it (weak spot 2).
- The owner's Person of Interest reports (1.18.33, 2026-11-08, Claude, adults): S02E07 on 1.18.32
  cut the wives hugging (7:02) and holding hands (7:48), found by the picture check; nothing
  changed by her. S02E11-E22 (1.18.28): every listed word muted, Claude's keeps were
  mishearings ("SOP", "shoot", "eye"). Her one untick, "Your lovely wife and two little girls"
  (flagged as romance; Finch reading out someone's details), is taught as a false alarm. Its
  chat kept a note for everything ("a line that just mentions someone's wife, family or kids
  ... is not a problem line"), so a built-in general note says a same-sex couple's "wife" or
  "husband" line still counts. Taught: "I got a date with a sock", "There was a stripper pole
  in that thing", "those lips taste like the chocolate mints" (sexref), "Mom left because you
  cheated on her" (casual).
- The owner's 50 First Dates report (1.18.34, 2026-11-08, teens, word lists only): "No
  subtitles", so the film's crude jokes went through. The name parser made "50 First
  Dates.m4v" episode 50 of "First Dates"; movies are now looked up as movies (`sub_video`:
  the parser's answer when it says movie, else `subliminal.Movie` with any "(year)"). And
  OpenSubtitles' search finds nothing for a title starting with a number ("50 First Dates",
  "13 Going on 30", "21 Jump Street") but does for "Fifty First Dates" and "Thirteen Going on
  Thirty": when no subtitles of that title turn up, the numbers are spelled out
  (`number_titles`) and only subtitles of the same movie are kept (`_same_title`, not "Fifty
  Shades"). A "none online" remembered by an older version is looked up again
  (`remembered_miss`, `SUB_LOOKUP`). "nympho"/"nymphomaniac" are moderate words (not
  "nymph"); "penis" and "private parts" are in `LINE_WORDS["sexref"]`. Five of the film's
  jokes are taught (sexref). Her two unticked sound scenes ("heavy bangs" in a bar, "gunshot-
  like bangs" at the dock) were false alarms, kept for that file (weak spot 2).
- The owner's A Walk to Remember report (1.18.35, 2026-11-08, adults, word lists only): every
  listed word muted (the "Damn Shame" song too), prayers and hymns left alone. Taught (sexref):
  "any excuse for you to pull that thing out", "ready to get his freak on", "she might put it
  on a brother". The local picture check found three real kisses (kissing set to "cut all")
  but, not double-checked, offered them unticked, and they stayed so.
- Clean copies of surround videos play on a Roku (1.18.36, 2026-11-08): the owner's "Til Death"
  (Person of Interest) kept its 5.1 sound as 5.1 AAC, which her Roku can't play itself, so
  Jellyfin converted it while streaming and the Roku kept quitting (Chrome played it; the
  stereo "Critical" played fine). A copy of anything with more than 2 channels now has a
  stereo AAC track first, the default (`STEREO_RATE`), then the surround one, not default,
  named "Stereo" and "Surround 5.1" (`title` and, for MP4, `handler_name`). Both get the same
  mutes and cuts. Copies saved before this keep their 5.1 only; cleaning again fixes them.
- The owner's I Love Lucy report (1.18.37, 2026-11-08, teens, word lists only): "I Love Lucy 1 -
  Ep. 1.m4v" is now season 1 episode 1 (`guess_title`: "<show> <season> - Ep. <n>"); it was
  looked up as a movie of that name (subtitles 4% lined up) and learned under movies. Her
  DVD's first episode is the unaired pilot, not the aired S01E01, so its online subtitles
  still won't line up (and aren't used). "Let's get Valentine." was muted as Valentine's Day:
  a lone "Valentine" is a name; `LINE_WORDS["valentine"]` wants valentines, valentine's,
  cupid, "valentine day/card/party..." or "my/a/your/his/her/secret valentine".
- The owner's Castle S1E1 report (1.18.38, 2026-11-08, adults, word lists only): the shared lessons
  had 8 of the episode's lines (from subtitles), but this run read what was heard, worded or
  split a little differently, and only 1 matched exactly. Learned lines to mute now also match
  (`learn.LearnedLines`) when the learned line is all inside a longer one, when the line is
  most (60%) of a learned one, or when a word or two differ (token similarity 0.85); the first
  two only for learned lines of 7+ words (a short everyday line stays exact), and a small piece
  ("You do know I'm wearing a gun?") never. 10 of the episode's lines match now; none wrongly in
  her other reports. She ticked "Hell" in "right out of Hell Hath No Fury" both times it was
  left unticked as a title, so `name_in_subtitles` never takes "Hell" for a name, and the
  shared Castle note says so. Her unticks: a door ram as "gunshot-like bangs" and a "nudity"
  scene that was a dinner invitation (weak spot 2); "Anyone make you their bitch?" just the word.
- "bondage" and "safe word" are sexual references (1.18.39, the owner 2026-11-08, from Castle's
  "Bondage. My safe word is 'apples.'"): `LINE_WORDS["sexref"]` (no AI needed), not
  bondage as slavery ("house of bondage", "freed from bondage", "sold into bondage", "the
  bondage of sin") or "a safe word to/for ...". CleanListen mutes them as words
  (`CL_ONLY_SEXUAL`).
- The owner's Castle S1E2 report (1.18.40, 2026-11-09, teens, word lists only): she asked the chat
  to mute just the words, not whole lines (a coroner's "she had sex", "condoms", "affair"), and
  it did, keeping a note for everything she cleans. Its phrase "explain how that works later"
  was squashed into one word by `word_mute` ("explainhowthatworkslater"), not found in what
  was heard, and only 1.2 s around its middle muted. A phrase is now found word by word in what
  was heard (up to 12 words, stopping once it can't match) and muted from its first word to its
  last; placed by its position in the line, it covers all of its words; `raw` keeps the spaces.
  Old squashed words learned before still match.
- The short no-AI list mutes just its words (1.18.41, the owner 2026-11-09: "Just the word", after
  switching Castle S1E2's 22 lines by hand): a line found only by `LINE_WORDS` for sexual
  references or sleeping around (`LIST_WORDS_ONLY`) gets each word it matched muted
  (`list_words_only`, through `word_mute`; "had sex" -> "sex", "having an affair" -> "affair",
  `LIST_WORD_TRIM`) and starts unticked ("tick to mute the whole line"). Lines an AI flagged,
  other dialogue filters (holidays, magic, religion...), learned or hinted lines, and lines
  where a word can't be placed stay whole. CleanListen already mutes these as words.
- The owner's Castle S1E5 report (1.18.51, 2026-11-09, adults, the AI helper): "affair" went
  through in four lines. The short list only had "having/had an affair" and "an affair with";
  `LINE_WORDS["casual"]` now also has "the/an/his/her/their/love/secret... affair" (one affair:
  not "Internal Affairs", "none of your affair", "quite an affair", "the affair of ...";
  `LIST_WORD_TRIM` cuts each to "affair"). And in two lines learned to mute whole she unticked
  the line, which left the word playing: `list_words_only` now also mutes the list's words
  inside lines muted whole (learned, an AI, other filters), so unticking the line keeps the
  word muted (she chose "Just the word" in S1E2). Her learned file (2026-11-09) was gone over:
  its movie lines were from reports already checked (the rest were short filler, never
  taught) and its chat notes are hers; taught from it: two Castle lines (a coroner's "could
  have been a rape", "webcamming"), two for teens ("then we slept together", "in it for the
  sex") and a Castle note on "conquests". Not taught: "Sex like these are designed..." (heard
  for "Sites"), the affair lines she wants as just the word. Her one more miss, a coroner's
  "it wasn't a sexual assault", isn't on any list.
- A long muted stretch is cut instead of left silent (1.18.60, 2026-11-12; the owner: "if
  something that is muted, is longer then 4 seconds, go ahead and cut the scene so its not a
  long gap of silence"). `render` joins the ticked mutes (lines and words) across pauses under
  `LONG_MUTE_JOIN` (0.75 s) and cuts each stretch of `LONG_MUTE_SECS` (4) or more that's at
  least `LONG_MUTE_SHARE` (85%) muted (`long_mutes`); words muted one by one with talking
  between them stay muted words (a first try joining across 1 s cut almost all of a test
  video with a word muted every 0.8 s). The report says how many were cut and lists each
  "CUT 6 seconds instead of a long silence (muted lines or words)"; the review page's size
  estimate counts them (`_clean_bytes`). A copy that had only mutes is now made again (not
  copied) when it has one, so saving takes longer. Past reviews on this PC: 218 such
  stretches in 125 videos (1.7 a video, 27.6 minutes in all).
  Also measured then: "Videos at once" with the AI helper on (two 44-minute The Resident
  episodes, from scratch): 2 at once 14.7 min, one after the other 19.2 min, the same closer
  looks; each video is slower at once (13-15 min against 9-10) but both are done sooner, so
  the default of 2 stays.
- The taught picture check (1.18.106, 2026-11-15; the owner: "picture first", then "Yes,
  build it"). Going by what Claude judged in 151 past cleans (her own changes win), the
  picture AI's descriptions alone found 2% of the fights, 18% of the bloody scenes, 54% of the
  kisses and none of the bed scenes. `picture_taught.json` (shipped; in `version.json`'s
  files) holds a small linear check per kind (fight, gore, kiss, bed) on the mean of a frame's
  crops' CLIP image embeddings and those of the stills 2 s apart around it (fights two either
  side, the rest one: a row of "w" per still, `TAUGHT_STEP`); `Clip.scores` adds each row's
  part, `taught_<kind>_<row>`, to every scored second, and `clip_candidates` adds
  `taught_candidates`: the parts added up across the stills, then smoothed with the stills 2 s
  either side (0.25/0.5/0.25), runs of 2 s or more over the kind's "th", not where a
  description candidate of the same kind already is; marked "taught". They count only after
  the AI helper's closer look agrees (`decide_picture_scenes` drops them without a verdict, on
  a refusal or an error); the scene keeps "taught": True. Tested on cleans it wasn't taught
  from (5-fold by video): fights 64% found (31% of finds real), blood 51% (20%), kisses 57%,
  bed scenes 42% (45%). (A second round the same day, the owner away: "you should do another
  round of training if it will help". Looking at the neighbouring stills raised blood from
  40% and fights from 56%, bed scenes from 37%; the settings, `CFG` in the tool, were the best
  per kind of several tried, so these are slightly flattering.) `clip_signature` includes the file's hash, so saved picture scans with the
  picture AI are done once more (the nudity check alone isn't). To teach it again from newer
  reports: `tools/picture_embed.py` then `tools/picture_train.py` (usage in each), copy the
  new picture_taught.json here. On 7 real episodes it wasn't taught from (Person of Interest,
  The Resident; CleanView's own scan, the closer look by qwen3-vl:8b-instruct, round two's
  checks taught without them): bed scenes 4 of Claude's 10 found and kept (none before);
  every wrong taught kiss turned down, and "two newborn babies in a hospital bed"; ~30 s more
  closer look per episode. Round one had two taught blood finds kept as gore from a garbled
  answer (its description just "none of these"; asked again, no): `second_look` now marks a
  kept answer whose description is a bare no (`BARE_NO`) unclear, so it's offered unticked
  (round two: both offered unticked). Fights and blood on Castle/Gummi Bears weren't tried
  on real episodes (their drive wasn't plugged in).
- Words from CleanListen 1.17.44 (1.18.106, 2026-11-15, the owner's Camp Club Girls report; the
  same words in every app): "fool" before yourself/me/you/him/anyone/people/of... is fooling
  someone (INNOCENT_NEXT), "play/played dumb" (INNOCENT_PREV), "shut it softly/behind
  him/quietly..." closing a door (NOT_RUDE_NEXT). Kept here and passed to CleanListen: after
  "a"/"the"/"such"/"complete"... (`FOOL_NOUN_PREV`, `fool_called`) "fool" is still calling
  someone a fool, "What a fool you are!", unless "of" follows ("a fool of myself").
- The owner's Person of Interest S1E4 report (1.18.105, 2026-11-15, adults, the AI helper, made on
  1.18.104; the owner: "yes 1 and 2. leave for now"). "I'm going home and hitting the hay" was
  heard as "hit in the heck" and "heck" muted, though the subtitles say "hay" at that very
  spot: `sounds_alike` also takes two words of 4 letters or fewer that start with the same
  letter (in the past reviews here it changed none). "Benton's conquests?" (casual: "his/her/
  your/<name>'s conquest(s)", just "conquests" muted; not "the Norman Conquest") and "I do know
  a place right around the corner -- full bar, comfy bed." (taught for Person of Interest,
  casual) went through. Left for now (her choice): a victim's own account at a support group
  ("woke up in his bed, facedown, naked"), and Reese's "The photos are some kind of sick
  trophies of his victims" muted though it's detective case talk. Also: `grateful
  se[nñ]?oritas?`, so CleanListen's cross-check (which joins norm()'s words, no ñ) sees it.
- A chat cut's pictures are made in the background (1.18.104, 2026-11-14; her "CleanView
  stopped responding" note from Person of Interest S1-(2): asked to end a kiss cut 5 seconds
  sooner, the chat added the shorter cut and made its three blurred pictures on the window's
  thread, 40 s on her .wmv). `_chat_reply` calls `apply_chat` without `work`, and
  `_reviewed` calls `finish_review(..., thumbs=False)`; `_thumbs_later(job)` marks the scenes
  without pictures (`thumbs` []), makes them in a thread with `engine.make_thumbs` and puts
  them on the cards when ready (`_thumb_spots`, `_show_thumbs`), then saves the session.
  Given `work`, the engine still makes them itself (the command line, tests).
- The owner's Person of Interest S1E3 report (1.18.104, 2026-11-14, adults, the AI helper, made on
  1.18.102; the owner: "Yes, do both"): the episode was told from "S1 - (3)" (1.18.101), every
  mute right, no scenes (violence off, kisses kept). Four lines went through, now caught:
  "Who's the other woman?" / "Looks like Joey's other woman's got a little girl"
  (`LINE_WORDS["casual"]`: "who's/who is/who was the other woman", "his/her/Joey's... other
  woman", just "other woman" muted, `LIST_WORD_TRIM`; not "the other women in the car", "two
  other men"); "...the land of tequila / and grateful señoritas" (sexref "grateful
  señorita(s)": split over two lines, a learned line can't catch it); "Latimer screwed us"
  (`MILD_SLANG`: screwed/screwing us/me/him... (over), "screw us", and from past reviews here
  "screw with us/me...", "screwed over", "screw Max over"; not "screwed him up", "screwed it
  in", "the screw you dropped", "screw the lid over"); "Bank robber and a cheat" (the subtitles
  write "cheet") taught for Person of Interest only, both spellings (casual): "cheater" is
  mostly games in past reviews ("You big cheater!"). `word_mute` places a phrase whose last
  word has 's on ("other woman's"). In the 82,372 lines of past reviews here the new finds
  were these and six "screw" lines, all real. For CleanListen, CleanRead and web/words.js too.
- The kissing choices say "Cut" (1.18.103, 2026-11-14; the owner: "under the kisses tab when
  choosing it say "keep" "passonate" "all kisses" arent the 2 redundant", then "yes change"):
  the buttons read "Keep", "Cut passionate", "Cut all kisses" (the values, `level_names`, are
  as before, so saved choices are kept). They weren't redundant: passionate keeps pecks.
- The owner's Person of Interest S1E2 report (1.18.102, 2026-11-14, adults, the AI helper, made on
  1.18.100; the owner: "Yes, release it"): every mute right, no scenes; two lines went through.
  "How the hell'd you get in here?": `cl._base` now also takes a joined-on 'd, 'll, 're or 've
  off (`CONTRACTED`; it took only 's), so "hell'd", "hell're", "damn'd" are found ("he'd",
  "we'll" aren't listed). "If you're gonna step out on your wife": `LINE_WORDS["casual"]` has
  "step out on" / "cheat on" + his/her/my... wife/husband/girlfriend/boyfriend/partner/fiancé,
  and "step out on him/me/you/them/her" (her only with no word after: not "her porch"); not
  "step out on the balcony", "cheated on his taxes". In the 79,063 lines of past reviews here
  the only new finds were these two and "my man don't step out on me". For CleanListen,
  CleanRead and web/words.js too. Her S1E1's 19:10 kiss: the chat's shorter cut (19:10-19:29)
  worked, the original was unticked by it, but her refined file has the original ticked again
  (by hand, it seems: the chat's change held in a test of the same steps).
- The owner's Person of Interest S1 report (1.18.101, 2026-11-14, adults, the AI helper, made on
  1.18.100; passed on by the CleanListen chat): "Person of Interest S1 - (1).wmv" got "No
  subtitles: couldn't tell which episode this is from its name" and was learned under movies.
  `guess_title` now reads the season then the episode in brackets ("S1 - (1)", "S2 (3)",
  "S1 - [5]", "Season 2 - (6)") as season and episode; a year or a size in brackets ("(2009)",
  "[720p]") isn't an episode. None of the 125 past video names here read differently. Her two
  kiss cuts (0:10-0:19 through the opening narration, 19:10-19:35 over the whole "ask me to
  stay" flashback) were confirmed by the AI helper's closer look; not seen here, put to her.
- The videos chosen are shown bigger (1.18.100, 2026-11-14; the owner: "in the choose file
  area, after choosing a file the name of the file chosen goes in the area, can the text be a
  couple sizes bigger and bolder a little"): step 1's line under "Choose files…" (how many,
  how long, the folder and the first name) is `CHOSEN_FONT`, Segoe UI Semibold 12, once videos
  are chosen; "Nothing chosen yet" stays plain 10.
- Loud music is turned down more (1.18.99, 2026-11-14; the owner: "on the reducing loud music -
  that needs to come down more"): `MUSIC_LEVEL` 0.1, a tenth of its volume (20 dB quieter),
  was 0.25 (12 dB); the review page's music card says "a tenth".
- The green bar shows real overall progress (1.18.99, 2026-11-14; the owner, through the
  CleanView Play chat: "the green bar when you are cleaning jumps to about two thirds on the
  early steps being finish but then it takes the whole rest of the video like 45 mins to finish
  the rest"). The steps had set shares (listening 35, sound 8, picture 45, closer look 8, the AI
  helper's reading 12, the cloud's look 15, the end 3), so on her laptop the bar was at 73% when
  the picture scan ended, with the closer look, voices and the reading (most of the time) to
  come. `lay_out` now gives each step its share of the time it's expected to take
  (`bar_shares`, `step_secs`): this PC's remembered speed (`step_pace.json`, as the time left
  uses; "lines+local+talk" when each conversation is read too, falling back to "lines+local"),
  else `STEP_PACE` (seconds per second of video, from her laptop's reports: Castle S2E6 47 min,
  Aladdin 78, Poldark 104). Work saved from before (what was heard, the sounds, the picture
  scan, the speakers) or done alongside the listening (the sound check) gets `BAR_SAVED`; every
  other step that runs at least `BAR_LEAST`. It's laid out once it's known what was saved, and
  again from "Finding language" on if the AI helper didn't start. Telling voices apart has its
  own part ("voices", before the reading); it says nothing while it works, so it runs in the
  background and the bar moves by the time it's expected to take (up to 90% of its part), and
  it's timed for next time. On her laptop's figures the picture scan now ends at about a
  quarter of the bar and the reading is about half of it. The time left needed no change: its
  fallback, the speed the bar moved at, now matches the time too.
- The owner's Aladdin report (1.18.98, 2026-11-14, kids, the AI helper, made on 1.18.94; a cartoon,
  told right). The four "hell"s muted were the Genie saying "Al" ("Al, you won", "Al, you
  little genius", "Al, you're not gonna find another girl", "Me, too, Al"): the subtitles say
  "Al" there, but "hell"/"Al" is under `sounds_alike`'s 0.5 and "Al," starting a sentence
  isn't a name to `name_in_subtitles`. `subtitle_word_there` now takes a word the subtitles
  write as a name mid-sentence anywhere (`names`) as a name wherever they write it, so a
  listed word heard there is offered unticked as misheard; "Al, what the hell?" still mutes
  "hell". Taught for kids only (her "teach but leave only for kid setting not teen":
  `_movies@kids`, so Young kids too, not Teens or Adults): "It's not every day you see a horse
  with two rear ends" (crude) and "You were born a street rat, you'll die a street rat, and
  only your fleas will mourn you" (bullying). Not fixed: fireworks in "A Whole New World"
  (60:10) cut as Magic though `LOOK["magic"]` says fireworks aren't; the Genie's lightbulb gag
  as Dark magic; "Dumbo" (the elephant, in the Genie's spell) muted as rude (rude isn't in
  `NAME_CATS`); "city of mystery, of enchantment" muted as magic talk; and most of the
  Genie's magic, Jafar's sorcery and the snake fight not found (weak spot 2). 78 min on her
  laptop.
- "sleeping with her" as CleanListen 1.17.37 has it (1.18.97, 2026-11-14): the small words
  that may follow "her" are CleanListen's `SLEEP_HER_NEXT` (a new sentence: he, she, the...;
  time and place: in, at, for, last, before...), so "sleeping with her in Paris" and "...for
  months" count; "her teddy bear" still doesn't. CleanListen 1.17.37 has blasted, so
  `WAITING_ON_CLEANLISTEN` is empty again.
- Men with long hair aren't women (1.18.96, 2026-11-14; the owner: "one thing clean view
  struggles with is men with long hair. it says same sex when they are with women", "i mean
  long hair in general", "if a guy with long hair says i love you it flags same sex"; Selena's
  two kisses with Chris were "two women"). 1. Every picture check that says who is told long
  hair alone isn't a woman, to look at the face (beard, stubble, jaw), build, chest and
  clothes, and to answer unclear when it can't tell: `ai.WHO_HOW` on `LOOK["kiss"]` and
  `LOOK["bed"]`, and `PIC_RULES` for Claude, ChatGPT and Gemini (which also use what's said:
  he/she, "my boyfriend"). 2. A scene the AI on this PC calls two women or two men where a
  man's and a woman's voice are both heard (lines within `VOICES_NEAR` 2 s) is offered
  unticked with `VOICES_MIXED`, as the dialogue's flirting finds already were
  (`picture_voices`, on `decide_picture_scenes`' scenes only; her own choices left alone). Not
  for the cloud's finds: in the past reviews here it would have unticked Person of Interest
  "Critical"'s wives hugging, found by Claude with a man talking nearby. Not tried on real
  stills of a long-haired man (none here). Also from CleanListen's word check: the partner
  list after "sleeping with his/her..." spells out the plurals (secretaries, wives, bosses,
  exes...), and `test_cleanlisten_words` takes a CleanListen word mute as explained when
  CleanView's `LINE_WORDS` finds words of it in the same sentence (`in_line_list`).
- The owner's Castle S2E6 report (1.18.95, 2026-11-14, adults, the AI helper, made on 1.18.92; the
  owner: "yes teach", then "how can we improve to catch the first time?" and "1 and 2"). Every
  listed word was muted; six lines that fit her filters went through, now taught for Castle
  (each under its filter): "Daemon fell in love with Crow and his art", "He was Crow's
  boyfriend, not mine" (two men; samesex), "He was one of my lovers" (casual), "I'm not
  sleeping with her", "...I'm gonna show you my...", "...what happened to your pants" (sexref).
  1. The short list (`LINE_WORDS`): casual "sleeping with him/me/you/them/someone...", "sleeping
     with her" when no other word or only a small one follows (not "her teddy bear"), "sleeping
     with his/her... boss/husband/intern...", "a married man/woman", "sleeping with" before a
     capitalised name (only those words muted), "my/his/her/secret lover(s)" (just "lover(s)",
     `LIST_WORD_TRIM`; not "lover of", "animal lovers", "Hey, lover"); sexref "sexy/sexier/
     sexiest". In the 148 past reviews here they found 15 lines, all real ("sexy Thanksgiving",
     "sleeping with his intern", "his lover"...). For CleanListen and CleanRead too.
  2. Who's who (`ai.who_is_who`, before the reading when same-sex is ticked and the AI on this
     PC reads): the names said in or next to talk about love, dating or sex (`who_candidates`:
     capitalised, said mid-sentence or twice and never written small, not `NOT_NAMES`; at most
     `WHO_MOST` 8) are looked up in one question with the lines around each (`WHO_LINES` 120),
     each answer with the words that show it, which must be in the dialogue; English only. Told
     to the line reader and each conversation as a plain fact beside the lines, only for the
     names in them (`who_here`: "From the rest of the dialogue: Daemon is a man, Crow is a
     man."); worded as one of the family's notes for every name it made the conversation check
     answer "no" for that very conversation. An answer counts only when its words have a
     matching he/his/she/her, Mr./Mrs., wife/husband... (`WHO_CUES`: "Okafor belongs to me"
     made Dr. Okafor a man). The report's technical notes say who it found
     (`who_note`, "Who's who, from the whole dialogue: ..."). 8-13 s here.
  Trying it showed the conversation check had found "Daemon fell in love with Crow" (two men)
  and thrown it away: its quote ran into the next subtitle line, and the check wanted the quote
  inside one line. `romance_scenes` now finds the quote anywhere in the conversation. On the
  whole episode: without who's who no same-sex find, with it the Daemon/Crow one (cut) and
  man-and-woman flirts (not cut). The line reader (`classify_dialogue`) flagged none of the six
  lines with or without it; the innuendo lines are where the AI on this PC is weakest (Claude
  catches them).
- The time left after Pause (1.18.95, 2026-11-14; the owner: "when coming back from pause it
  said like 4.5 hours but only took 30"). Pause freezes the video's worker process, which can't
  be told, so its clock jumped by the paused minutes on Resume: the step looked that much
  slower in the time left, in "Took N min" (her S2E6 report's 77 minutes of reading) and in
  the speeds remembered for next time (`step_pace.json`). `WorkClock` (`WORK_CLOCK`, one per
  process, its helper thread notes the time every second) leaves out any gap over `GAP` (10)
  s, frozen or the PC asleep, and pausing in its own process; analyze's `TimeLeft`, step
  minutes and paces use it.
- Cartoons are judged as cartoons (1.18.94, 2026-11-14; the owner: "can we teach when
  something is animated", then "build it"). From Monsters University (eight cuts, none real:
  three "Christmas", a "St. Patrick's Day", "Magic" for the glowing blurchin, four gunfire-like
  sounds). `tell_cartoon` (in analyze, after the picture scan, when the picture or sounds are
  checked): what she said for the show first (`learn.animated` / `set_animated`: the show for
  every age, or a movie by its file), else `<work>/cartoon.json`, else `cartoonscan` (its own
  process, like the picture scan: `_cartoon_scan_here`, 24 stills from 5% to 95%, too-dark
  ones left out, `ai.cartoon_scores`: the picture AI's `CARTOON_TEXTS` against `LIVE_TEXTS`,
  not part of `clip_prompts`, so saved picture scans stay good; 5-8 s). A cartoon is
  `CARTOON_SHARE` (75%) of the stills at `CARTOON_FRAME` (0.5) or more and an average of
  `CARTOON_MEAN` (0.6), from at least `CARTOON_LEAST` (8) stills. Tried: a 1941 hand-drawn
  Superman 95% / 0.82, Big Buck Bunny 100% / 0.92 (both downloaded with her OK, test only); 66
  live-action episodes here at most 42% / 0.42 (a dark Person of Interest with the Machine's
  screens). In a cartoon: sound-only violence is offered unticked unless the subtitles
  describe it (`sdh` on the scene) or a gun is talked about within 5 s (`cartoon_sound`,
  `CARTOON_GUN_WORDS`, `CARTOON_SOUND`); a nudity find the AI helper didn't confirm is offered
  unticked (`cartoon_nudity`, `CARTOON_NUDITY`); the closer look gets `ai.CARTOON_NOTE`
  (holidays need their own signs, magic a spell being cast, cartoon fights still count);
  joined to a sure scene it's cut as that (`cartoon_joined`). `st["cartoon"]` =
  {"animated", "how"}; the note `CARTOON_SAID` shows on the review page with a "Not a cartoon"
  button (`_cartoon_row`, `_not_a_cartoon`: what the cartoon rules unticked is ticked again,
  not her own unticks, and it's remembered). Not done: Claude/ChatGPT/Gemini's picture review
  isn't told (they see the stills themselves), and the closer look's answers aren't undone by
  "Not a cartoon".
- Lessons from her first CleanView Play scan (1.18.94; I Love Lucy 1 - Ep. 2, young, AI helper,
  Play 1.0.1; passed on by the play-only chat with her "yes send"): the show's heart-on-satin
  title cards were cut four times as Valentine's Day ("teach that a heart doesn't mean
  valentine by itself"): `LOOK["valentine"]` says a heart shape on its own (a logo, a title
  card, a pattern) isn't, so do `PIC_RULES`, and an i-love-lucy show note. "Your life should be
  just one gay round of nightclubs" was muted ("this is an old show so gay means happy"):
  `cvcore.GAY_HAPPY_NEXT` (round, old, spirits, whirl, tune, song...; the old refrain/apparel/
  abandon/laughter/nineties/paree) is `INNOCENT_NEXT["gay"]` and the samesex `LINE_WORDS`
  lookahead; "a gay couple", "a gay bar" still count. Her untick "...keep our eye on our wives,
  who've seen fit to go out with other men" taught as fine for i-love-lucy@young (the heard
  piece and the whole sentence). Her chat note on "gay" in old shows built in as a general
  note. Not taught (seen only in the dialogue): possible kisses at 16:44-17:40, 17:55, 20:04,
  21:17-21:35 and smoking at 4:34 and 20:07 that the local checks didn't find (black and white),
  and a "fuck" heard in laughter at 16:58 that she left muted.
- "blasted" and "blast it" are mild oaths (1.18.93, 2026-11-14; from Poldark's "lather and
  blasted brat", the owner: "Yes, add it", for all three apps). `cvcore.MINCED` has "blasted",
  guarded as blown up, loud or drunk: not before off/through/away/open/apart, the/a/him/it...,
  heath/rock/crater..., and not after was/got/is/he/they/it/the music/cannon...
  (`INNOCENT_NEXT`/`INNOCENT_PREV["blasted"]`; "you blasted fool" and "and blasted brat" count).
  `MINCED_SLANG`: "blast it/you/him/her/them", "blast your eyes/hide", "blast and damnation",
  "oh blast" (not "blast it open", "a blast", "full blast"). In the 35 lines with "blast" in the
  past reviews here only Gummi Bears' "those blasted bears" is muted. Sent to CleanListen
  (`WAITING_ON_CLEANLISTEN` lists the four test sentences until it has them); web/words.js
  (another chat's uncommitted work) doesn't have it yet.
- The owner's Poldark S1E1 report (1.18.92, 2026-11-14, kids, the AI helper, made on 1.18.89; the
  owner: "Yes, check it"). "Poldark S1 Ep. 1.mp4" got "No subtitles: couldn't tell which
  episode this is from its name": `guess_title` knew S01E01, "Season 1 Ep. 3" and "1 - Ep. 1",
  not "S1 Ep. 1", so nothing checked what was heard ("he's very full of himself" was heard as
  "very fool of himself" and "fool" was muted) and the review was learned under movies. Now
  "<show> S1 Ep. 1" / "S2 - Ep. 4" / "s3 episode 7" are season and episode. Every other listed
  word was right (damn twice, "why the hell", "blasted brat", Good God, God knows, In God's
  name); her untick of "Picking up brats" (Prudie about Demelza) is her choice, not taught;
  "blasted" itself is on no list. The local picture and sound checks found only a "Dark magic"
  scene at 31:34 (tarot cards; the dialogue there is the wedding's card game and cock fight)
  and none of what the dialogue points to: the opening battle (~1:15-1:50), the cock fight at
  the wedding ("Let the fight commence!" 29:08, ~31:30-32:00), the boys beating Demelza's dog
  at the market (~36:56-37:11), the Carnes' fight at Nampara and the miners' brawl
  (~49:42-52:14), Ross and Elizabeth's farewell kiss (~1:53). Not seen here (no video), so not
  taught (weak spot 2).
- The language picked is checked against what was heard (1.18.91, 2026-11-14; the owner
  cleaned Monsters University set to Spanish "to see what it did", then "switch and say so").
  On 1.18.89 the model for other languages heard its English word for word, the Spanish lists
  found nothing (10 English words, "jerk", "fools", "dang"..., went through), Spanish subtitles
  were looked up and didn't line up (1%), the AI helper was told the dialogue was Spanish, and
  nothing said so. Now, picked another language than English (not Auto), `analyze` tells what
  was heard with `cvlang.which_language` right after the listening: when it's clearly another
  language CleanView cleans it's cleaned as that one (`o["language"]`, and
  `o["language_switched"]` the one she picked; English is listened to again with English's own
  model, `en_model`, kept as `transcript.json`; the subtitles are looked for again in that
  language once the first look has ended, since `fetch_subtitles` names its files by
  `cvlang.LANG`), and the note says "You picked Spanish, but this video is in English (from
  what was heard), so it was cleaned as English." A language CleanView doesn't clean is only
  said ("This sounds like German, which CleanView doesn't clean yet, so only the Spanish word
  lists you picked were used."). Picked English it isn't checked: English's model hears every
  language as English. Her review's eight scene cuts (three "Christmas", "St. Patrick's Day",
  "Magic" for the glowing blurchin, four gunfire-like sounds) look like false alarms from the
  local picture and sound checks (weak spot 2); not taught (she didn't untick them).
- Preview opens one player (1.18.91, 2026-11-14; the owner: "it can take a few second to open
  the player, so if you think it not opening you can click preview again and it opens a 2nd
  player. it should only open one"). While the clip is made and for `PREVIEW_OPENING_SECS` (6)
  after it's handed to the player, the button says "Opening…" and Preview (any) does nothing
  (`_previewing`, `_preview_done`, `_preview_text`); a preview that fails says so and can be
  pressed again.
- Nothing a test does shows on her screen (2026-11-14; the owner: "can you keep everything from
  keep popping up while you are making changes? only fully pop when absolutely necessary",
  after the play-only copy's run opened five Notepads: `test_check_failed`'s stand-in answered
  "yes" to "Open that file now?", and CleanView's own suite took the same path).
  `tests/support.py` draws every `tk.Tk`/`tk.Toplevel` see-through (`-alpha 0`, so sizes are
  measured as usual), notes instead of opening files and folders (`support.OPENED`:
  `os.startfile`, explorer, notepad), silences `winsound`, and `support.HIDE` goes first in code
  a test runs in another Python (test_one_window's stand-in windows).
- The owner's Selena report (1.18.90, 2026-11-13, adults, the AI helper, made on 1.18.86; the
  movie with "some english and spanish in it", cleaned as English). Every listed word muted;
  the Spanish in its subtitles is a few friendly words ("corazón", "mi hijo", "niña") and its
  Spanish songs aren't subtitled, so the short Spanish list (1.18.86) had nothing to catch and
  nothing got through that can be seen. Her three chat corrections are built in as general
  notes for everyone (her "Yes, build them in"; a "CleanView reviewed" file through
  merge_learned.py): a parent and child singing loving words is family, not a romance (13:01,
  Abraham singing with his daughter, cut as "Same-sex romance · two women"); a couple only
  talking in bed isn't an intimate scene (19:19); a performer on stage isn't a sex scene, even
  with a moan in the subtitles (1:55:08). Not fixed: two kisses labelled "Kiss · two women ·
  passionate" (55:29, 1:14:52) look like Selena and Chris; cut anyway under her settings
  (passionate kisses of both kinds), but the picture check's man/woman guess was wrong. It
  took 102 min on her laptop (reading the dialogue 33, each conversation 28, closer look 12,
  voices 10, picture 9, listening 9; 1,740 lines).
- Auto works the language out (1.18.89, 2026-11-13; the owner: "we have a tab now to check
  different languages, but what if the person doesn't know it, would it be possible to have
  an "auto" tab", then "do auto clean"). "Auto" is the second choice in step 1's drop-down
  (`cvlang.CHOICES`, `AUTO`, `choice()`); English is still what the page starts with, because
  Auto needs the listening model for other languages even for an English video
  (`needs_model`). `analyze` on Auto calls `tell_language` right after `probe`, and from
  there on it's as if she had chosen that language (`o["language"]` is the one worked out,
  `o["language_auto"]` how; a note says "Auto took this for Spanish (from what was heard).").
  1. The sound track's own label (`cvlang.tag_language`: eng/spa/fre/por/rus...); on Auto
     `probe` takes the video's own main track, not the English one.
  2. No label: `language_sample` hears 30 s at 20%, 50% and 80% of the video (two more spots
     if under 60 words) with the model for other languages, and `cvlang.which_language`
     tells by each language's everyday words (`LITTLE_WORDS`): accents ignored, a word only
     one language has (`OWN_WORDS`) counts three times, Cyrillic is Russian (Ukrainian by
     its own letters). The model's own Spanish sample was taken for Portuguese until then.
     Under 15 words only a very clear case is told; when it can't tell, English.
  3. A language CleanView has no lists for (a label like ger/jpn, or German or Italian
     heard) is a `VideoError`: "... is in German, which CleanView doesn't clean yet. To clean
     it anyway, pick a language yourself in step 1."
  Kept in `<work>/language.json`. Checked: the model's es/fr/en samples told right and its
  German one refused, a whole clean on Auto of the Spanish one, and the stretches Auto would
  hear in all 146 past reviews here (English): every one English. Not checked: real
  Portuguese or Russian speech, or a film that mixes languages (it gets the one heard most;
  cleaning both in one video is still "the other option later"). Videos cleaned together on
  Auto can differ: `render`, `apply_chat` and `claude_review` set the language of the video
  they work on (`_language_of`); the review page itself uses the first video's.
- Portuguese and Russian (1.18.88, 2026-11-13; the owner: "can do both portuguise and russian
  now"), the last two of the "easier group". `cvlang.PT` (Brazil and Portugal; accents come
  off, a hyphen joins: "foda-se" is "fodase") and `cvlang.RU` (Cyrillic, ё written as е
  through `SAME_LETTER`; accents are NOT taken off, й would become и; built on the few roots
  the swearing uses, e.g. `ху[йяеию][а-я]*`, `[а-я]*пизд[а-я]*`, prefix + `еб...`), each
  with phrases and guards. Left off as mostly innocent, Portuguese: puto (a boy in
  Portugal), pau, pica, bicha (a queue), veado, piranha, cadela, corno, burro, droga, nossa,
  fogo; Russian: козёл, свинья, голубой, зараза, ёлки, черта (a trait; чёрт and its phrases
  are in), and "блин" is guarded as a pancake. Russian is the first language in another
  alphabet, so three places that only knew English letters follow the language now:
  `ai._letters` (an AI's quoted words were never found in a Russian line, so nothing it
  flagged would have counted), `learn.norm` (a Russian line was learned as an empty line) and
  `guess_title` (a video named in Cyrillic had no name to look subtitles up by). Still Latin
  only: `cc._only_word` (an AI's "just the word" in Russian falls back to the whole line) and
  the subtitle title match `_same_title`. Not heard: the listening model's samples are
  Spanish, French, German and English, so no Portuguese or Russian speech has been through
  CleanView here; the lists had no native speaker's check. cvlang.py changed: CleanListen's
  copy must follow.
- The time left doesn't count the wait before a step moves (1.18.88, 2026-11-13; the owner, one
  movie of 1,700 lines on the laptop: "said checking diologue 200-225 of 1700 65 minutes left.
  then it jumped to 250 minutes. is that right?"). `TimeLeft` took a step as begun when the
  step before it said 100% (which is the next step's first mark), and "Telling voices
  apart..." comes before the reading with no count of its own; those minutes were divided by
  the 5% of the reading done when its own speed took over, which is exactly lines 200-225 of
  1,700 with sexual references off. The step's clock now starts when its share first moves.
  Times of an hour and a half or more are said as "about 4 hr 10 min left". The reading's
  parts still aren't equally fast for their share of the bar (first read, second look,
  sexual talk, each conversation), so the figure can drift within the step.
- A video that fails while it's checked offers to send a note (1.18.87, 2026-11-13; the owner:
  "if clean view crashes or has a save issue. is that sent to you someway? is it in any report
  you would get?", and "yes" to adding the one case that wasn't offered). What reaches the
  inbox, always only on her Yes and with internet (kind "problem", the Drive folder "CleanView
  learned"): "CleanView closed suddenly ..." and "CleanView stopped responding ..." (asked at
  the next start, `_offer_problem_note`), "CleanView couldn't save ..." (`_tell_save_failed`),
  and now "CleanView couldn't check ..." (`_tell_check_failed`, from `after_analyze`: the
  error and traceback or worker log of each failed video with the home folder as "~", how many
  failed, and reader / ai / look / language / offline / profile). Not offered when every
  failure is the video's own (`video_error`: copy protection, no sound) or there's no inbox:
  then the old box with the details file. The report file and "Send what we refined" never
  mention problems (a failed video has neither), and nothing is sent by itself.
  A save that fails says why and what to do (the owner: "i was saving a file before and i
  didnt have enough storage but didn't know cause it only failed but didn't say why"; since
  1.18.24-1.18.25 a full drive was said plainly and the room was checked before saving, so
  hers was likely before that or with "save it there anyway"). A full drive (`no_room`) now
  says where, how much is free and to use "Change..." (`_no_room_said`); and for what she
  can put right herself (`her_fix`: full drive, a 4 GB drive, a file open in a player, a
  folder she can't write to) no "send a note?" is asked, only the reason.
- CleanView says "AI", not "Claude" (1.18.86, 2026-11-13; the owner: "Not in the Claud, chat,
  gemini section, but everywhere else in clean view, instead of saying "claude" say "Ai"").
  Step 3 (the AI helper: the cards, the sign-in lines) and the messages that send her there
  ("... isn't signed in yet", "This needs Claude, ChatGPT or Gemini") still name them.
  Everywhere else: the window's `AI_NAME` is "AI" ("Ask AI", "AI: cut - ...", "Ask AI about
  this...", "Found by AI"), sentences say "the AI" ("The AI's review", "that the AI says are
  fine", "The AI is reading the dialogue...", "The AI's findings on this video"); the engine
  writes `THE_AI` in its notes and progress lines ("The AI reviewed everything", "The AI
  couldn't read the dialogue this time", "The AI is looking through the whole picture") and
  the labels "Found by AI", "Seen by AI", "Asked AI", "(widened by the AI)"; the report file
  says "per the AI review". Which one helped is still kept (`st["reviewer"]`, `st["reader"]`,
  the settings) and sent in. Older reviews are shown the new way: `engine.plain_ai(text)`
  changes a name at the start of a note or after by / Asked / per; it's used only on notes
  and labels CleanView wrote itself (a scene's "why" and the dialogue can have a Claude of
  their own). `scan_step` knows both wordings. Not changed: "your chat with Claude" in the
  offline "Send what CleanView learned" message (that's this chat), file and function names
  (`claude_findings.csv`), and the learned counts under the old label names.
- A short list of Spanish swear words is on the English lists (1.18.86, 2026-11-13). The owner
  asked what happens to the Spanish in a mostly English movie (cleaned as English: the Spanish
  lists aren't used, the English model can't hear Spanish, so its swearing gets through), then
  "would loading spanish known swear words into the english filter help without using a
  separate filter?" and "add the short list and we will look at the other option later". In
  `cvcore.MODERATE`: puta/puto(s), hijueputa, pendejo/a(s), cabrón (cabrona, cabrones),
  joder, jodido/a(s), jódete, carajo, gilipollas, chinga/chingar/chingada/chingado/chingón...;
  in `SAMESEX_WORDS`: maricón(es). Only words that mean nothing else in English; "mierda" was
  there already. `norm()` drops an accented letter in English ("cabrón" -> "cabrn"), so each
  pattern takes both spellings. Left off: con, concha, polla (words and names), culo, verga,
  and coño, which `norm()` makes "coo". A stopgap: they're caught where subtitles spell them
  out, rarely from the sound. The real fix, put off by her ("the other option later"), is to
  listen with the model for other languages and use each line's own list; "Auto" (tell the
  language from the sound track's label or a short sample) was discussed too, not decided.
- Subtitles are always looked for (1.18.85, 2026-11-13; the owner, of step 1's "Find subtitles
  online for videos that don't have any" switch: "that part says look for subtitles with a
  choice. i think subtitles are important enough that they should be standard"). The switch is
  gone; `_current_opts` always gives `autosubs` True (a saved "off" from before no longer
  counts), and the small print under step 1 says subtitles are always used, the video's own or
  ones found online. The engine's `autosubs` option stays (tests and the command line use it).
  No internet (the owner: "if there s no internet connected could it pop up a small window
  saying no internet, cant look up subtitles. want to clean without them?", "with a yes no
  button"): Start cleaning asks `engine.online()` (opens and closes a connection to
  `ONLINE_HOSTS`, 1.5 s each, nothing sent; `CLEANVIEW_ONLINE` 1/0 answers without trying, and
  the tests set 1) and, offline, shows `NO_INTERNET_ASK` with Yes and No. No stays on the start
  page; Yes cleans with `opts["offline"]`: `fetch_subtitles` still uses the video's own
  subtitles and ones downloaded before, looks nothing up, remembers no "none online", and the
  note says "No subtitles: there was no internet connection to look for them". Not asked
  about: Claude, ChatGPT and Gemini also need the internet (they say so themselves when they
  can't be reached).
- "stripper" is a person or a tool (1.18.85, 2026-11-13; the owner, in the CleanListen session
  for every app: "read the context. like a paint stripper would be ok. but a person stripper
  isnt. a pole by itself is fine but with stripper it isn't"). `stripper_tool(text, match)`
  leaves a find of `LINE_WORDS["sexref"]` out when it's the tool or chemical: the next word is
  clip(s)/well(s), the word before is asset/weed/tobacco/cotton, or one of `STRIPPER_THINGS`
  (paint, varnish, wallpaper, wire, cable, floor, furniture, chemical, solvent, brush...) is
  among the 3 words before or 5 after; "stripper pole" is never the tool. The same words as
  CleanListen's guard. `LINE_WORDS["sexref"]` is now a `Listed` (its pattern plus that check;
  `search` and `finditer` as before, anything else goes to the pattern): put a context guard
  for a list word there, not in the pattern.
- The answer under an item wraps to the room it has (1.18.85, 2026-11-13; the owner: "in the
  after report. when looking at what was found and you hit ask the box that opens on the
  response is clipping off on both left and right. i cant see the full response"). The Ask box
  under a scene, line or word (`_ask_inline`) wrapped its tip and its answer at a set 640
  pixels (times the text size); in the lines card the box is only about 660 wide in the
  standard window, and narrower in a smaller window or with a second column, so the label was
  squeezed and its words, centred, ran off both sides. `_fit_text(label, box, margin)` sets the
  wrap width from the box's real width and again on every `<Configure>`; the tip, the answer
  and the kept answer (`_answer_box`) use it, and the answer is anchored left.
- "CleanView was updated to version ..." goes away by itself (1.18.84, 2026-11-13; the owner:
  "when it updates clean view it leaves a long bar on the top it should go away after 3
  seconds", "it says updated to version"). The tinted line at the top of the start page after
  an update or "Check for updates" (`CLEANVIEW_UPDATED`; also "CleanView is up to date.") is
  `self.updated_note` and is removed after `UPDATED_SHOWN_SECS` (3).
- The owner's Castle S2E1 tests (1.18.84, 2026-11-13, adults, laptop, made on 1.18.78; four
  "refined" files in the Drive folder: 16:48 with the AI helper off, 17:23 and 17:27 with it
  on, 17:36 the same after asking Claude; she attached the last one and called it "without the
  ai helper"). Off: 5 min, the short list's words only, and a "Condom shown" at 18:21 (the
  latex glove being dusted inside) offered unticked as not double-checked. On: 29 min (reading
  the dialogue 16.2, each conversation 11.7; dialogue model 63% on the card), the glove
  dropped by the closer look, and four more lines: "spotlights shining up my booty" and "You
  could be wearing a skirt" (she made each just the word), "Try unbuttoning his shirt" (the
  photographer; she unticked it) and "You do remind me a little of Hooch" (a dog; wrong, left
  muted). Fixed: "stripper pole" is muted whole (`LINE_WORDS["sexref"]`
  `strippers?(?: poles?)?`; only "stripper" was, and in the chat she said "if pole ever comes
  after stripper it should be muted, keep pole other instances"); "Sexy. Sexy's not a crime."
  had its second mute put on top of the first (`word_mute`: a possessive is the word said
  again, `cl._base`; a word asked for more often than it's said gets no second mute on top; a
  heard word counts as already muted by its middle, since a mute is a little wider than its
  word). Taught for Castle as fine (her "Yes, teach them"; a "CleanView reviewed" file through
  merge_learned.py): "You do remind me a little of Hooch" and "Try unbuttoning his shirt. Just,
  just the first one right there." Not flagged by either run and put to her, not taught (she
  named none): "Because I don't wanna get paid in singles", "Ever consider becoming a mohel?"
  / "Keep talking and I'll practice on you", "Now excuse me while I change my shorts", "before
  he goes and takes a leak", "That he was cheating?".
- Technical notes are off the review page (1.18.82, 2026-11-13; the owner: "in the after
  report that is visible in clean view after cleaning a video, you are able to see the qwen
  version and timers and such. i dont care if that in the report to send to you, but not
  visbible to all. just keep things relative to the video,; the scenes cut, words muted etc.").
  `engine.technical(note)` (`TECHNICAL_NOTES`): "Checked with: ...", "The AI helper used ...
  (CleanView x)", "Voices: N speakers ...", "The AI helper took a closer look at ...", "Nudity
  check: ...", "Dialogue was checked with ...", "Took N min: ...", "<AI> looked through the
  whole picture (N stills) ...". The review page shows `engine.video_notes(st)` only. They
  stay in the saved review (`st["notes"]`, `st["scan"]`) and in "Send what we refined". The
  report file: 1.18.82 left them out ("i only want you to know what is being used"); told a
  report sent in would then no longer say the version or the times, she said "i want you to
  know pertinent information of the report. if you need to put some things back on the report
  for you is good", so since 1.18.83 they are its last lines, after the list of mutes and
  cuts, under "For CleanView's maker, to look into a problem (how this video was checked):"
  (`technical_notes`, `TECHNICAL_HEAD`; the version first when no AI helper note says it).
  Notes that say something wasn't checked or went wrong (no subtitles, no
  AI read the dialogue, the picture AI isn't installed, an AI couldn't read or look) are about
  the video and still show. A new note about how a scan went belongs in `TECHNICAL_NOTES`.
- The logo, not Tk's feather (1.18.82, 2026-11-13; the owner: "sometimes the logo for clean
  view down in the start bar of the computer becomes a big feather. i noticed it after doing
  the recent update but it has done it before. the logo is correct currently"). Not
  reproduced, cause unknown: the feather is what a Tk window shows when it has no icon of its
  own. Ruled out here: an icon file held by another program (Tk then quietly uses Windows'
  icon for the file, no error), the .ico itself (7 sizes, read fine). `set_icon(win)` now
  makes the logo the default for every window of the app (`iconbitmap(default=)`; the "Ask"
  box had none), sets it on the window, and sets it again 0.5 s and 3 s later (`ICON_AGAIN`);
  a failure is written to `APP_DATA/icon_problem.txt` (time, version, error). The "Opening
  CleanView..." box (launcher.pyw `splash`) sets the default too. If she sees it again: ask
  what she had just done (update, Update now, text size, Light/Dark) and read that file.
- The review page draws again quickly (1.18.82, 2026-11-13; the owner: asking Claude a question
  on the review page, "while claude is working on the answer if you click anywhere else clean
  view says not responding and then the whole screen refreshes. it comes back with a response
  ... i just think it shouldn't do that"). The asking is in a thread; when the answer changes
  the list, `_chat_reply` builds the whole review page again on the window's thread
  (`show_review`), and that took 4-5 s here for a review with 1 scene and 38 words (longer on
  her laptop): the window can't answer meanwhile. Nearly all of it was Tk drawing the rounded
  ttk buttons: it stretches an image element by repeating its middle one copy at a time, and
  the middle was 1 pixel wide (18 buttons: 2.5 s; plain: 0.2 s). `look._corner_img` pictures
  are `STRETCH` (64) pixels wider now and the elements keep their smallest size (`_slim`:
  `width`/`height` on `element_create`), for buttons and tabs; buttons are the same size.
  Rebuilding that page: 3.9 s -> 1.7 s. Still on the window's thread (not changed): the
  rebuild itself (each word row is about 20 ms), and `cc.status()` runs `claude auth status`
  there when the AI's state isn't known yet. cvlook.py changed: CleanListen's copy must follow.
- The time left is right while the dialogue is read (1.18.82, 2026-11-13; the owner: "when it
  says checking dialogue or reading conversations. the green progress bar works correctly but
  the timer doesnt. it said 1 minute remaining and it been working for 20"). It was worked out
  from how full the bar was, as if every step filled it at the same speed; on her laptop the
  AI helper's reading is 12% of the bar and two thirds of the time. `TimeLeft` (analyze's
  `eta`) times the step being done by itself (once 5% of it and 20 s are done), and for the
  steps to come uses how long each took on this PC last time, per second of video
  (`APP_DATA/step_pace.json`, `load_pace`/`save_pace`, half old and half new each scan; keys
  `asr`, `snd`, `vis`/`vis+ai`, `look`, `lines+local`/`lines+claude`..., `pics+...`; a step
  under `PACE_MIN_SECS` or first seen partway was saved work and isn't remembered), else the
  speed the bar moved at before that step. The bar itself is unchanged. Reading the dialogue
  is now the whole of its step when each conversation isn't read after it (`read_part`; it
  stopped at 60%). Not changed: "About ... left for all N" on the working page still goes by
  the bar, and paused time counts as time spent.
- Other languages, Spanish first (1.18.80, 2026-11-13; the owner: "is it possible to add
  additonal language capabilities to clean view? ... like if i wanted to scan a movie in
  spanish", "maybe the 10 most spoken languages", then "i would do the easier group of
  languages": Spanish, French, Portuguese, Russian; Mandarin, Hindi, Arabic, Bengali and Urdu
  need a different, slower model and are for later). Step 1 has "Language spoken in the video"
  (`opts["language"]`, the language's code, kept in the settings; `cvlang.LANGS` is the list),
  since 1.18.85 a drop-down list of the names (`language_box`; the owner: "as we get more
  languages, instead of labelling them all on the front page, should we have a a drop down";
  it was three buttons side by side, and the wheel over it doesn't change it), its box rounded
  like the rest ("yes round them": `look.style_dropdown`, style "Round.TCombobox", in
  cvlook.py, so CleanListen's copy must follow). Names used by its handlers are its own
  (`lang_var`, `lang_names`...): `v` and `names` are reused further down `show_setup`, and a
  handler that closed over them set a different option (caught by its test before release).
  English is untouched: its own listening model and `cvcore`'s word lists. Another language:
  - listens with NeMo Parakeet TDT 0.6B v3 (about 25 European languages; loads with
    `load_recognizer` unchanged), downloaded once on "Getting ready" the first time another
    language is picked (`cvlang.install_model`, 490 MB, `models/<MODEL_NAME>`; `tools_missing`
    "listening model for other languages"). English never needs it. On 15 minutes of The
    Resident its English agreed 90.8% with the English model's words, so English stays on v2.
  - uses that language's word lists in the same groups (`cvlang.ES`, `ES_PHRASES`, the guards
    `ES_NOT_NEXT`/`ES_NOT_BEFORE`): `cvcore.use_language(code)` sets `cvlang.LANG`, and
    `norm()`, `find_language()`, `listed_word()` and `mask()` hand over to cvlang when it isn't
    "en" (accents come off before matching, ñ stays). `analyze` sets it from the options (each
    video's worker is its own process), `render` from the saved options, the window on Start
    and when a review is opened again. Words left off on purpose because the everyday meaning
    is far more common: concha, perra, coger, huevos, capullo, tortillera, infierno, Jesús
    (caught in phrases: "hijo de perra", "la concha de tu madre"). English swear lists aren't
    run on Spanish ("negro", "Morón").
  - takes the sound track and subtitles tagged in that language (`probe(path, language)`,
    `find_subtitles(..., language)`, `cvlang.TAGS`/`FILE_TAGS`; an English .srt beside a Spanish
    video isn't used), looks subtitles up online in it (`_sub_language`), and keeps its saved
    words and downloads apart (`_lang_file`: "transcript_es.json").
  - tells the dialogue readers what they're reading (`cvlang.reader_note`, added in `ai.chat`
    for questions without pictures and to `cc.SYSTEM` in `cc.ask`).
  French (1.18.81; the owner: "French next") is the same again: `cvlang.FR`, `FR_PHRASES`,
  `FR_NOT_NEXT`/`FR_NOT_BEFORE`, France and Quebec (tabarnak, câlisse...). Accents come off,
  and so do the short words French joins on with an apostrophe (`ELIDED`: "l'idiot" is
  "idiot", "j'm'en fous" is "en fous", so "nom d'un chien" is written `("nom", "un",
  "chien")`). Left off as mostly innocent: baiser (a kiss), chatte (a cat), queue, fou/fous,
  mince, punaise, purée, flûte, la vache, la ferme (the farm), calvaire, sacré.
  Not done for other languages yet: the short no-AI phrase lists (`LINE_WORDS`), the hard rule's
  words (only "semen" is the same word), explicit findings, bleeped subtitles, the God/name
  heuristics from subtitles, sound descriptions in subtitles ([moans]) and the web test
  version are English only, so in Spanish the dialogue filters lean on the AI reader. The
  Spanish list was written without a native speaker's check and has only been heard on the
  model's own clean sample (no Spanish swearing to test on here). Adding a language: `LANGS`,
  `TAGS`, `FILE_TAGS`, `SUB_LANG`, its lists in `WORDS`/`PHRASES`/`NOT_NEXT`/`NOT_BEFORE`, and
  `NO_ACCENTS` if accents should come off (not for Russian: й would become и). Word lists
  go to CleanListen and CleanRead too once she has seen them.
- A section's boxes open right under its own row of tiles (1.18.79, 2026-11-13; the owner: "when
  you click more it opens a window below all of the menus. id like each one to open right below
  its chosen option"). The tiles sit in rows 0, 2 and 4 of their grid and the card with the
  boxes (`_section_detail`, edged in green like the chosen tile) goes in the row between, under
  the chosen tile's row; the page scrolls to the tile.
- Light and dark (1.18.78, 2026-11-13; the owner: "how hard would it be to add a dark mode",
  "yes it should be optional", of a sample "i like the look. i dont like the brown around the
  pickup where i left off", and "just light dark button option. no windows choice"). A Light /
  Dark button under the steps on the start page (`theme_var`, `_set_theme`: the page is built
  again in that look, as a new text size does, keeping the videos, the ticks and the step);
  light is the look as it was and the default; the choice is kept as `theme` in the settings
  and read before the window is drawn. Every colour the window uses has a name with a value
  for each look (`LIGHT`, `DARK`; `use_theme(name)` sets the module's names, BG, CARD, INK...,
  and the drawn pieces' colours, `look.use`, `PIECES`): never write a colour into a page, name
  it there (`test_theme` checks; white on green is the one literal left). New names for what
  were one-off colours: `NOTE`/`NOTE_EDGE`/`NOTE_INK` (the note boxes: cream and orange in
  light, green-tinted in dark, not brown), `WARN`, `WORD_BG`/`WORD_INK` (a muted word or
  row), `SHADE`, `DISABLED`, `RING`, `SOFT_EDGE`, `PLAIN_DIM`/`PLAIN_EDGE`, `SAY_*` (what the
  AI said). Colours fixed when the program starts are looked up by name when used
  (`CLAUDE_SAYS`, `JOB_LOOK`; no colour as a default argument). The ttk pieces' pictures are
  drawn again in place for a new look (`look._same_images`: an element can't be made twice).
  The title bar goes dark too where Windows can (`_title_bar`, DwmSetWindowAttribute 20). The
  file chooser and question boxes are Windows' own and follow Windows. Wanted in CleanListen
  and CleanRead with the new look.
- A new look, step by step (1.18.77, 2026-11-13; the owner: "the ui also feels clunky and dated,
  can you make it feel classy (all of them)"; a repaint was "just ... changed colors", so two
  real layouts were mocked up and she chose "B, step by step", then "finish the ui upgrade").
  The start page shows one step at a time (`STEPS`, `_go_step`, `_panes`): the four steps are
  listed down the left, each saying what's chosen (`_step_summary`, `_show_steps`: "3 videos
  chosen", "Young kids", "Claude", "Next to the videos"; step 1 gets a tick once videos are
  chosen), clicking one goes to it, with Back, "Next: ..." and Start cleaning (always there,
  since her choices are remembered) at the bottom, and Text size, Check for updates and Send
  what CleanView learned as quiet links under the list. Step 1: a "Choose a movie or episodes"
  panel and a switch for finding subtitles. Step 2: ages as one rounded choice
  (`look.Segmented`), and each section a tile (`fold_group`): an icon, a switch for all of it
  (on, off, or pale for some), "N of M on" / "Off" and "Choose"; its boxes open under the tiles,
  one section at a time, and the page scrolls to them; the kissing choices are Keep /
  Passionate / All kisses. Step 3: the AI helper's switch and four cards (This PC, Claude,
  ChatGPT, Gemini), the sign-in line under them as before. Step 4: where it saves. Every
  option, tick and saved choice is as before (`self.opts` holds them all whichever step shows).
  The other pages match: what's being done on a card, scenes, lines and words on rounded cards
  (`_round_card`) with the kinds as small chips, tabs as pills, rounded buttons, thin scroll
  bars, a rounded progress bar; the review page's "Saves to ..." line has its own row.
  The drawn pieces are in `cvlook.py` (the same file can serve CleanListen and CleanRead): Tk
  can't smooth edges, so rounded shapes are drawn with numpy as PNGs (Tk reads PNG itself; no
  Pillow) with ordinary Tk text on top: `Card` (only its four corners are pictures), `Pill`,
  `Switch`, `Segmented`, `OptionCard`, `Badge` (Windows' "Segoe MDL2 Assets" icons), `chip`,
  `link`, `tick_images`. A click is a press and a let-go on the same piece (`on_click`). The
  ttk buttons keep their styles (`Accent`, `Go`, `Plain`, `Small`) and are drawn rounded by
  `look.round_buttons`: when one is shown it gets a copy of its style made for the colour
  it sits on ("on_<colour>_<scale>.Accent.TButton"), so test a style with `endswith`.
  `SIDE`, `TINT`, `SOFT`, `FAINT`, `HEAD` (Segoe UI Semibold) join the colours. Give sizes
  through `self._px(n)` (pixels at normal size) so they follow the text size.
- The owner's hard rule (1.18.77, 2026-11-13): "Sometimes i forget reasons for having words
  removed....so these words: Fart, Condom (always falls under sexual reference), Seman (always
  falls under sexual reference) Should always be removed...if I ever say they shouldn't mention
  this was decided on today's date as a hard rule - dont override", then "fart is fine to leave
  under crude humor", "Also add visuals of a condom needs to be removed", and (in the CleanListen
  session) "Detective or coroner lines - condom and semen should still be removed even in this
  instance". If she asks to leave one in: say it's a hard rule set on 2026-11-13, then do as
  she says if she still wants it. `cvcore.ALWAYS_REMOVED` (fart/farts/farted/farting,
  condom/condoms, semen; not farther, condo, seaman) and `always_removed()`; `never_fine()`
  covers them, so an AI's "not an issue" is ignored (`apply_review`, `HARD_RULE_WHY`) and they're
  never learned or shared as fine. `hard_rule_words(st)` (after `list_words_only`) mutes the
  word wherever it's said in the dialogue when its box is ticked (fart: crude humor; condom,
  semen: sexual references), also in a line left alone (learned as fine, case talk with the
  coroner box off) or one she unticks. "semen" joined `LINE_WORDS["sexref"]`; the Castle lesson
  that kept "called Calvin Klein a boring old fart" is gone. A condom in the picture is a
  "Condom shown" scene under the sexual references box: a picture category (`CLIP_CATS`,
  `THRESH` 0.5, `MIN_FRAMES` 1, `LOOK["condom"]`, `CAT_LABEL`, `needs`), and Claude, ChatGPT
  and Gemini get a "condom" kind (`PIC_KINDS`, `PIC_RULES`, `PIC_TEXT["sexref"]`,
  `_pic_wanted`). On Castle S1E2's saved stills (every 2 s) the box of condoms Castle holds up
  at 27:38 scored 0.58 and nothing else in the episode 0.4; of 10,674 stills from nine other
  videos one scored 0.5 or more. The AI helper's closer look said yes to that still and no to
  five others near it (a phone in a hand, a bathroom shelf, a medicine cabinet). Older picture
  scans are done once more (the descriptions changed). CleanListen and CleanRead have the
  words since 1.17.24.
- Explicit detail in findings is always removed (1.18.77, 2026-11-13; the owner, in the
  CleanListen session, for every app: "any explicit talk should be removed from coroner talk
  regardless of medical /coroner - tearing, vaginal bruising etc", and how: "whole line on
  sexual reference"). With sexual references ticked, a line with explicit detail in a
  coroner's, doctor's or detective's findings is muted whole, with the coroner box on or off:
  `EXPLICIT_FINDING` (vaginal, anal, penile, hymen, labia, vulva, sodomy/sodomize, "forced /
  signs of / evidence of penetration") and "tearing" as a finding (`TEARING`: not tearing
  up/down/off/the...; with `TEARING_NEAR`, e.g. sexual, assault, rape, vaginal, penetration,
  within about 30 words before or 10 after, across lines). `explicit_findings(lines)` in
  `find_lines` marks the line `explicit` (never "just the word"); a review's "not an issue"
  or "just the word" on it is ignored (`apply_review`, `EXPLICIT_WHY`), and a built-in or AI
  "fine before" hint doesn't untick it (`explicit_stay`); her own choice still does. Plain
  case talk ("any signs of sexual assault?") still follows the coroner box; `NOT_CASE` tells
  the readers explicit detail always counts. CleanListen and CleanRead have the same words.
- The code check (1.18.77, 2026-11-13; the owner: "also look through the rest of the code for
  errors"; three read-only reviews of every file). Fixed, each with a test in
  `test_code_check.py` or `test_sections.py`: a word said twice (in one line, or two lines close
  together) got one mute and both lines were unticked as "just the word" (`word_mute(used=)`:
  the mutes one pass has already given out; `list_words_only` and `hard_rule_words` pass it);
  asked for "affair", `word_mute` muted the longer "Affairs" earlier in the line (the word
  itself first, then a longer one with it inside); a video took the subtitles of another whose
  name starts the same ("Cars 2.srt" for Cars.mkv: its own are `<name>.srt` or
  `<name>.<lang>.srt`); `look_spans` shrank a stretch that had another inside it;
  `LearnedLines.match` stopped at the first candidate that was too short for its length
  (`continue`, not `break`); a conversation over 30 lines started its next part with one stray
  earlier line and skipped two (`cur[-2:]`, in `conversations` and `romance_scenes`); a
  scene's preview was kept by its start only (now start and end); "Update now" from the start
  page lost ticks just changed; Start cleaning with a chosen video gone did nothing (it says
  so now). Found and NOT changed yet (each needs a decision or testing on real videos):
  1. `look_at_picture`: a cloud find that overlaps a local scene is dropped, its span and kind
     too (a local Kiss at 100-105 s and a cloud "Sex scene" at 90-212 s leave one 5-second Kiss).
  2. Subtitle words joined by punctuation: `norm()` drops it, so "Irish-Italian" and "I
     wish...it were" match `.*shit.*`, and "Well...damn" is missed (`spoken_words` splits on
     spaces only).
  3. Word lists: `darn.*` takes Darnell and darning; "for Christ sake", "I swear to Christ" and
     "And Jesus, it hurt" pass as reverent; "Homo sapiens", "Dick Van Dyke", "ball peen
     hammer", and "SOB STORY" in all-capital subtitles are flagged; `unbleep` fills in "A*" and
     "C#"; "where the idiot went" mutes "where the" too (`with_lead_in` on every category).
  4. The AI helper's dialogue questions that fail are dropped silently, and the report still
     says the dialogue was checked with it.
  5. The stuck-save watch may stop a big save while ffmpeg moves its index to the front (after
     the last progress line) on a slow drive.
  6. `guess_title` gives up on "D2 The Mighty Ducks", "T2 Trainspotting", "Fast Track".
  7. Gemini's answers are only checked at the top level (a wrong shape inside one fails the
     video instead of falling back); a hung `codex.cmd`/`gemini.cmd` can outlast its time limit.
  8. `MORE_THAN_WORD` has `bull\w*` (meant for bully), so a "just the word" for "bullshit"
     becomes the whole line; "- JESUS: Follow me." keeps the speaker label as a word;
     `ollama_care.CLEAN_APPS` never matches an installed window (only its workers).
- The save folder is remembered (1.18.76, 2026-11-12; the owner: "on the save to area, when
  someone selects a folder to save can it be remembered even when clean view closes and
  reopens"). A folder chosen with "Change..." under "Save to" (or on the review page) is kept
  as `save_to` in the settings (`_remember_save_to`, also in `_save_settings`) and used again
  on the start page and when videos are chosen (`_remembered_folder`; one that isn't there now,
  an unplugged drive, is passed over this time but kept). "Next to the video" beside Change
  (shown only then, `next_to_btn`) goes back to a "Clean" folder by each video
  (`use_video_folder`). Also: the Claude and ChatGPT choices say "uses your ... premium plan",
  and "Use the AI helper..." is one size bigger (`Big.TCheckbutton`, 11 pt) so it stands out.
- One bigger "Choose files..." button on the start page (1.18.75, 2026-11-12; the owner: "the
  choose a folder of episodes button doesn't seem to do anything. can we get rid of it and make
  the choose files button about 20% bigger?"). "Choose a folder of episodes..." and `pick_folder`
  are gone; Choose files uses `Choose.TButton` (13 pt bold, padding 20x9, vs Go's 11 pt, 16x7),
  with a hint beside it: open the season's folder and press Ctrl+A to choose every episode.
- The start page's filters in sections by topic, each with a tick-all box, folding away (1.18.74,
  2026-11-12; the owner: "i want to consolidate or make then nicer", "lets make medical anything
  its own category", then "a main box for each category to tick all if wanted, but if only some
  of the subcategories are wanted just those can be ticked. vid angel had a system like that",
  "maybe not as long"). Nine sections (`fold_group`): Bad language (with her own words), Sex and
  nudity (sexual references, gestures, immodest clothing too), Romance and relationships (the
  two kissing menus, sleeping around, unmarried couples, same-sex), Violence, Medical (medical
  scenes, coroner and doctor talk), Attitude (bullying, disrespect, crude humor), Smoking,
  drinking and drugs, Faith, holidays and magic (religion too), Music. Each head is a box drawn
  ticked, empty or with a dash for some (`_ticks["some"]`), the name, "3 of 5 ticked" and
  "Choose which..." / "Hide"; clicking the box ticks every one (or, when all are, unticks them;
  the kissing menus go to "Cut all kisses" / "Keep" and count as ticked unless "Keep"); the
  counts follow every change (variable traces, so changing age or "Reset" updates them). Folded
  by default; the open ones are remembered (`open_sections` in the settings). Same keys, ticks
  and per-age presets as before. `_section_heads` (title -> box, count, tick_all, show) for tests.
- The owner's Castle S2E5 report (1.18.73, 2026-11-12, adults, the AI helper, made on 1.18.70; the
  owner: "Yes, teach them"): 41 min on her laptop against S2E3's 48 (each conversation 18.0 ->
  12.9 min with 1.18.68's quick question; reading the dialogue 14.4 -> 15.2 with 1.18.70's
  sexual-talk check). The scan record shows `picture_runtime` 1.24.4, but the laptop's picture
  scan didn't get faster (4.9 -> 5.3 min), so something else limits it there (likely reading the
  video). Every listed word muted, "Go get it out of your system" (the agent telling Castle to
  sleep with Beckett) muted. Taught for Castle: "Oh, Rick. You sleeping with her? No." (sexref)
  and "Geez, one night in Ibiza and what do I get, a chapter in Storm Fall?" (casual); "A very
  hot chapter." is under 5 words.
- Coroner and doctor talk is its own filter (1.18.72, 2026-11-12; the owner: "is it possible to
  categorize coroner, medical examiner and dr talk into its own ticked box. so it gives the
  option if wanted to have that included or not?", then "b and yes those ages": all graphic
  findings, not only sexual ones). `forensic`: "Coroner and doctor talk (graphic findings:
  wounds, autopsies, sexual assault)" in the Language section, ticked for Young kids, Kids and
  Teens, not Adults. It covers graphic talk about a body or a victim by a coroner, medical
  examiner, doctor or detective (wounds, blood, organs, cause or time of death, an autopsy) and
  case talk about rape, sexual assault, sex offenders or sexual evidence; not everyday medical
  talk. With it off, that case talk isn't a sexual reference either: `NOT_CASE` in the sexref
  descriptions (`ai.LINE_TYPES`, `cc.TYPE_TEXT`), "sex" before offenders/crimes/trafficking/abuse
  left off `LINE_WORDS["sexref"]`, and the three Castle coroner lessons ("could have been a
  rape", "so you're saying she was raped?") filed under it (`muted_for` "forensic"). Its short
  list (`LINE_WORDS["forensic"]`): sexual assault, sex offenders, rape kit, was/been raped,
  cause/time of death, autopsy, post-mortem, stab/gunshot wounds, GSW, blunt force trauma,
  ligature marks, exit/entry/defensive wounds, lividity, rigor mortis. Tried with the AI helper:
  ticked, Castle S2E3 muted "Cause of death? Stabbing", "I'm putting the time of death", "Any
  signs of sexual assault?", S1E2 the dryer/raped line and the condom evidence, The Resident
  S03E12 "Gunshot wound in the abdomen"; unticked, none of them. The AI helper finds few
  graphic findings beyond the list ("a fatal wound in her back", the bruising and the slap went
  through); a word like "condom" in case talk is still muted as just the word with it off.
- The Castle reports in the Drive folder gone over (1.18.71, 2026-11-12; the owner: "do 1"): S1E3
  and S1E4 (teens), S1E6-E9, S1E2 "(Clean)" and S2E4 (adults), all on the AI helper. Built in for
  Castle: "...arrange a very special date with Tiffany" (Castle booking the escort), her own
  ticks "That better not be porn, and if it is, I want in" and "...the guy who wears that condom
  lives on 15", and the misses "We could always make it strip poker", "You're a married man
  sleeping with her in your own bed", "Only the whole time, he was sleeping with me" (casual), "No
  time for dirty talk, go get changed". Her unticks of lines that fit no filter taught as fine:
  "Someone who was slipping her a little cash" and "What are we playing for?" (two older lessons
  had joined each to the next line, "...partial river view someone who was slipping her a little
  cash" and "what are we playing for pride or clothing", and matched the harmless half: taken
  out; "while he was slipping her something else" stays), "Beat his pants off" (poker), "Lord I
  can't stop myself" (a song) and "between Nikki Heat and the roguishly handsome reporter". Not
  taught: lines under 5 words ("Kind of hot", "The sex is unbelievable", which she muted whole),
  police and coroner talk ("registered sex offenders"). Her unticks of two "same-sex romance"
  scenes (S1E7's opening song, a S1E2 "two women" one) are flirting-check false alarms that line
  lessons can't teach.
- Sexual talk is also looked for a conversation at a time (1.18.70, 2026-11-12; the owner: "yes"
  to looking into why the AI helper missed Castle S2E3's innuendo, then "Yes, build it").
  Replaying that episode's dialogue (with the lessons it had then): `classify_dialogue` reads 25
  lines at a time and is told three times to flag only what it's sure of; it noticed 3 of the
  13 lines she'd have muted and its second look dropped all 3, and it flagged nothing else.
  Softer wording alone caught 2-3. `ai.sexual_talk` (when "sexref" is ticked and the AI on this
  PC reads; `find_lines`, the last quarter of "Reading the dialogue") asks each conversation
  (`conversations`, as the flirting check splits them) a quick yes or no (`SEXUAL_TALK`), then
  which lines with their exact words (checked against the dialogue), then each line on its own
  with the sexref description plus `INNUENDO` ("Count innuendo and double meanings that are
  sexual in this context"). Through `find_lines` (lessons from before 1.18.69): Castle S2E3
  gained "Let's skinny dip", "Take your pants off", both naked-photo lines, "I wanted to taste
  you" (and "That's pretty sick stuff", a false alarm; "he gives you great shots. If you
  don't," borderline); Castle S2E1 gained "Try unbuttoning his shirt", "spotlights shining up
  my booty", "You could be wearing a skirt"; a Gummi Bears episode and The Resident S03E12
  nothing. A line with a word on the short list stays "just the word" ("poking my boobs").
  Asking it per conversation with no line-by-line look caught 7 of the 13 but flagged 30
  innocent lines. Cost: about 2.5 min an episode with the model 61% on the card (laptop-like
  here), 0.3-1 min on the full card.
- The owner's Castle S2E3 report (1.18.69, 2026-11-12, adults, the AI helper, made on 1.18.67;
  laptop: 48 min, reading 14.4 and each conversation 18.0): every listed word muted, nothing
  marked Drugs, but the AI helper flagged almost none of the episode's sexual talk. The owner:
  "do both but leave coroners talk". Taught for Castle (sexref, a "CleanView reviewed" file
  through merge_learned.py): the opening skinny-dip chase ("If you catch me, you can have me",
  "Take your pants off!"), "Was she the sexy, curvy, / lingerie-type that you could just...", "a
  chastity belt", "Look at naked pictures? If you insist.", "...the only guy that Sierra was
  modeling for", "Because Jenna wouldn't sleep with him", "You give Wyatt what he wants", "give
  Wyatt what he wanted", "code for 'do me'"; not the coroner's "Any signs of sexual assault?" (she
  doesn't want coroners' talk muted), nor "It's not the worst thing in the world" (everyday; it
  would match other episodes), nor the borderline "I wanted to taste you", "got comfortable on the
  couch", "ready to get down to business". Her untick of "called Calvin Klein a boring old fart"
  (flagged as crude humor; an insult) is taught as a false alarm. `LINE_WORDS["sexref"]` adds
  "skinny dip/dipping/dipped" (not "skinny dippers found her", police talk), "chastity belt" and
  "naked photos/pictures/pics/selfies" (not "the naked eye/truth"). The picture scan took 4.9 min
  like the 1.18.60 report's, so whether the laptop had switched runtimes couldn't be told: the
  scan record now says (`pc.picture_runtime`).
- Each conversation's flirting check asks a quick yes or no first (1.18.68, 2026-11-12; the
  owner: "is there any other places to check efficiency", then "1": the AI helper's reading on
  her laptop, 27 of 40 minutes there). The two models never share the card (Ollama swaps the
  picture model out), and the reading questions are small (850-1,000 tokens, so `NUM_CTX` 4096
  would do, but it gained nothing: 34.5 s against 34.9). With the dialogue model 61% on the card
  (`num_gpu` 23, as on her laptop) reading 100 lines took 9 s against 7 s, but each conversation
  35 s against 10 s: the full answer form (lines, quote, "what") made it write 45-170 tokens for
  every conversation, and writing is what's slow off the card. `romance_scenes` now asks the very
  same words with `QUICK_YES` ({"romance": bool}) first and only asks the full question (then the
  confirmation) on a yes. On 270 conversations in 6 episodes (full card) the quick question said
  yes to every one the full one did (2 more maybes, ruled out by the full one); the quick
  questions took ~20 s an episode against 70-95 s. At 61% on the card the whole check went
  225 -> 122, 203 -> 105 and 258 -> 110 s (Castle S1E2's two copies, The Resident S03E12). The
  same-sex finds (what gets cut) were identical; two man-and-woman ones (not cut) differed, one
  each way (the full question now reuses the quick one's work, which nudges numbers off the
  card), while the old way gave the same answers twice.
- The picture checkers run on onnxruntime 1.24.4 (1.18.67, 2026-11-12; the owner: "Yes, build
  it", after the 2 AM check). It scans the picture about a fifth faster than the 1.31.0 installs
  had, with identical results: The Resident S03E12 230 -> 172 s, Castle S1E2 216 -> 176 s,
  Person of Interest "Til Death" 231 -> 194 s, every nudity and picture-AI score the same; the
  listening and sound check gave the same words and scores (sherpa-onnx has its own runtime),
  and the voices (`_separate_fast` uses this one) were identical on all 90 past videos here, at
  the same speed. It was the version, not the DirectML build tried before. `ORT_VERSION`; an
  install with another version switches once on "Getting ready" ("faster picture checker",
  `ort_switch_wanted`, `switch_ort`: `pip install --no-deps onnxruntime==1.24.4` in the venv,
  then a separate process checks it loads, else the old version goes back; the mark
  `models/picture_runtime.txt` says "done" or "failed N", up to `ORT_TRIES` 3). The first
  install of the picture checker and `installer/install.ps1` pin it. Tried on a copy of this
  PC's venv: switched in 9 s, nothing else changed, the 10-minute clip 57 -> 42 s.
- Pause and Resume (1.18.66, 2026-11-12; the owner: "should we have a pause buton next to the
  cancel button when a check is happening", then "when the 2 am task is done yes build it").
  "Pause" sits beside Cancel on the working page (watching and listening, and saving); pressed,
  it says "Resume" and the line says "Paused - press Resume to carry on." (`toggle_pause`,
  `PAUSED_SAID`; progress messages meanwhile don't overwrite it). `engine.PAUSE`
  (`Pausing`) freezes the helper processes it tracks and everything they started
  (`process_family`, `_freeze`: NtSuspendProcess/NtResumeProcess) and lets them go in
  reverse; tracked are each video worker (`_run_workers`, no new worker starts while paused)
  and ffmpeg while saving (`render`'s `attempt`). Ollama is shared and not frozen: it
  finishes the question it's on and the frozen worker reads the answer on Resume. While
  paused the stuck-save watch doesn't count (`seen["moved"]` kept fresh), the save's and the
  window's time left leave the paused time out (`paused_for`, `_work_t0`), and `keep_awake`
  lets the PC sleep (one helper thread asks Windows for it and lets go, `PAUSE.listen`).
  Cancel, closing the window, and work that ends resume first (frozen workers couldn't
  stop), new work never starts paused, and `atexit` resumes anything left frozen. Tried in
  the real window on a 2.5-minute clip: paused while listening, the helpers used 0.00 s of
  processor time in 8 s, then carried on and finished. Wanted in CleanListen, CleanRead and
  ReadAloud too.
- A PC without a graphics card gets longer time limits for the AI helper (1.18.65,
  2026-11-12; the owner: "everything would work on a computer with no dedicated gpu right?",
  then "Yes, build it"). Everything already ran without one (listening, the picture scan and
  voices are on the processor anyway; saving falls back to the processor's encoder), but the
  AI helper on the processor is 7-8 times slower: on this PC with Ollama's `num_gpu` 0 a closer
  look took 76 s instead of 9 s, reading 100 lines 62 s instead of 9 s, checking them for
  flirting 65 s instead of 12 s, with no time limit hit; a slower PC could reach the 4-minute
  limit of a closer look. `ai.chat` now gives each question `SLOW_TIMES` (3) as long when the
  model isn't mostly on the graphics card (`time_factor`: `on_card_share` below `GPU_MOST`,
  remembered per model in `_card_share` once it's loaded; not loaded yet counts as slow, since
  that question also loads it). A Castle episode's AI part would take about 45 minutes there
  instead of 8; The Resident (100+ closer looks) 2-3 hours. Turning the AI helper off is the
  quick way on such a PC.
- One CleanView at a time, with an "Opening CleanView..." box (1.18.64, 2026-11-12; the owner:
  "it can take several second and gives no indication it is opening. so i click again and get
  multiple windows open. I only want there to be a single instance", "The program can take
  time to open if it needs, but give an indicator box it is opening"). `launcher.pyw` is now
  two parts. The one started from the Start menu (`clicked`) brings an open CleanView forward
  and stops when one holds the lock `ONE_NAME` (or another click is already opening one,
  `OPENING_NAME`); otherwise it starts CleanView as its own process (`start_app`:
  CleanView.exe where it can be, else this Python; `launcher.pyw --app`) and shows a small
  box (`splash`: "Opening CleanView...", a moving bar, and what `opening()` last wrote, e.g.
  "Getting CleanView 1.18.64...") until a window of that process or one it started is up
  (`family`, `windows_of`: a venv's pythonw.exe starts the real Python, which owns the
  window), it stops, or `SPLASH_MOST`. The app part (`run_app`) takes `ONE_NAME` for as long
  as it runs (`hold`, a Windows mutex; a second one 3 s later brings the first forward),
  writes its process number (`PID_FILE`, for `bring_forward`), checks for an update, then
  opens CleanView.pyw as before. "Update now" (CLEANVIEW_UPDATED set) skips the check and
  waits up to `RESTART_WAIT` for the old one to close. Tried for real from a copy: the box at
  0.6 s, CleanView at 1.3 s, two more clicks opened nothing and CleanView came to the front;
  Update now opened the new one 0.9 s after the old one closed. Wanted in CleanListen and
  CleanRead too (each its own lock).
- Medical needles are Medical, drug use stays Drugs (1.18.63, 2026-11-12; the owner: "yes, but
  be sure drugs are separated"). The drug finds (CLIP's "a person injecting drugs" also fires on
  shots and IVs) are looked at with `LOOK["drugs"]` answering "drugs", "medical" (a needle going
  into someone's skin for a medical reason: a shot, a blood draw, an IV being put in, a
  dentist's injection, insulin) or "neither" (an IV bag hanging, vials, blood tubes, pills, a
  lab or pharmacy, a syringe not going into anyone); `v["medical"]`. A medical needle is a
  "Medical" scene (cut with the box on, offered unticked with it off, `NEEDLE_KEPT`); the drug
  finds are looked for whenever Medical is ticked (`needs`), and drug use is only cut with
  Drugs ticked. Claude's `PIC_RULES` put medical needles under "medical", never "drugs", and a
  local "Drugs" scene it calls "medical" is relabelled. On the 52 drug finds in past picture
  scans here: 17 medical (needles going in; a needle into a vial and a held blood tube the
  borderline ones), 35 neither (pharmacies, pills, IV bags, labs); the first wording also
  called IV bags, vials and a pipette medical. Her shows have no real drug use to test the
  other way. `OPT_TEXT` describes Medical (it was missing in 1.18.62) and drugs as illegal.
- Medical is its own filter (1.18.62, 2026-11-12; the owner: "a lot of the 'gore' that gets
  flagged is medical. would it be good to create a separate filter that separate medical from
  other gore", then "autopsies are medical only for adults though. ticked everywhere else").
  "Medical  (surgery, autopsies, wounds being treated)" sits after Gore (`medical`): ticked for
  Young kids, Kids and Teens, not Adults (Gore stays ticked there). Settings from before it
  follow Gore (`full_opts`: `medical` None -> gore or graphic). The AI on this PC's gore look
  also answers "medical" (`MEDICAL_ASK`, `LOOK["gore"]`, `v["medical"]`); blood or insides in a
  medical setting become a "Medical" scene, cut when the box is ticked, and offered unticked
  when it isn't (`MEDICAL_KEPT`: on 23 crime-scene finds from Castle it called 2 medical). On
  the 39 hand-labelled The Resident gore scenes it called 38 medical, and the gore level got 36
  right (33 before). Claude, ChatGPT and Gemini get a "medical" kind and violence level, and
  `PIC_RULES` says blood in a medical setting is medical, never graphic or gore (a crime scene
  with medics there isn't). Passed to CleanListen and CleanRead as a passage filter (graphic
  medical descriptions).
- The owner's Castle S2E1 report (1.18.61, 2026-11-12, adults, the AI helper, on 1.18.60): two
  wrong flags. "That's a long way to go for a robbery." was muted as the lesson "...for a lube
  job" (8 words shared, `LearnedLines._overlap`), but the joke is in the words that differ: a
  shared stretch no longer counts when both lines go on past it with other words at the same
  end (`_ends_differ`; one word each is a word heard differently; a lesson split across heard
  lines stops at the split). All 238 lesson matches in the 125 past reviews here still match.
  And "Now, that's kind of hot." (Castle to Beckett) was cut as same-sex flirting between "two
  men": the AI helper's reason named Ryan and Beckett, and names don't say who's a woman. When
  it says two men or two women but a man's and a woman's voice are heard in the flirting and
  the lines around it (`ai._voices_mixed`, `"mixed"`), the scene is offered unticked
  (`flirt_scenes`, `VOICES_MIXED`). Her other unticks were hers: the morgue body with its
  organs out (gore), and "fuck" heard in the Russian mobsters' scene (no subtitles there).
  On her laptop the AI helper's reading took 27 of the 40 minutes (63% of qwen3:8b on its card).
- A badly numbered episode still gets its subtitles (1.18.59, 2026-11-11). The owner's "Castle
  Season 1 - Ep. 3.mp4" is really S01E04 "Hell Hath No Fury" (the councilman and Tiffany), so
  episode 3's subtitles lined up 4% and none were used (her adults report: no subtitles, the
  learned Castle lines carried it). The owner: "yes. also build in if it is say season 2
  episode 5 but says season 3 episode 5. it could be a badly marked season". `other_subtitles`
  now tries, after up to `OWN_TRIES_FOR_EPISODES` (3) of the episode's own, the best subtitles
  of each neighbour (`neighbour_episodes`, `NEIGHBOURS`: episode +1, -1, +2, -2, then the same
  episode in the season before and after; never season or episode 0), and the first that lines
  up is used (`pick_subtitles` stops fetching there), its note saying "(they're for episode
  4, so this file's episode number may be off)" or "... season 2, so this file's season
  number ..." (`neighbour_note`). Videos whose other subtitles were tried before get one more
  go (`other_subtitles_tried.txt` without `NEIGHBOUR_LOOKUP`). Live check with what was heard
  in S01E04 under that name: episode 3's lined up 4%, episode 4's 95% (904 lines).
- Each scan says how it went (1.18.58, 2026-11-11; the owner, after a Forrest Gump report
  didn't say which picture model made it: "yes to adding the name of the version, if you can
  think of any other data that would help in that can add it"). `analyze` keeps `st["scan"]`:
  `app_version`, the AI helper's `models` (pictures, dialogue), `minutes` per step (from the
  progress messages: `scan_step`, `SCAN_STEPS`; "listening", "picture scan", "closer look",
  "voices", "reading the dialogue", ...), the `closer_look` counts (checked, kept, dropped,
  failed) and the `pc` (threads, memory, how much of each AI model sat on the graphics card:
  `ai.on_card_share`, which loads nothing). Notes say it plainly: "The AI helper used
  qwen3-vl:8b-instruct for the picture and qwen3:8b for the dialogue (CleanView 1.18.58).",
  "The AI helper took a closer look at 12 scene(s): 3 kept, 9 dropped.", "Took 14 min:
  listening 1.8, picture scan 4.3, ... (minutes)." (`took_note`, last). "Send what we
  refined" carries `scan` for each video (None for reviews made before).
- A newer AI model that wouldn't download is tried again (1.18.57, 2026-11-11): on the owner's
  laptop the new picture model's download (6.2 GB) failed on 1.18.56's first try, CleanView
  rightly went on with the old model, but the mark (`_upgrade_mark`) said "tried" and it would
  never try again. Now it says "done" or "failed N" (`_note_upgrade`, `_upgrade_tries`; the old
  "tried" counts as one failure), and "Getting ready" tries again on the next scans up to
  `UPGRADE_TRIES` (3); Ollama picks up a download where it stopped.
- The closer look uses qwen3-vl's instruct build (1.18.56, 2026-11-11; the owner: "Yes, build
  it", and "remember where we are if want to change back": 1.18.55, commit e999b75, is the last
  with the thinking build; going back is a revert, and the old model stays installed on every
  PC). Plain `qwen3-vl:8b` is the thinking build: it ignores `think: false` and silently works
  through each question first (200-1,000 tokens for a ~60-word answer), ~16 s a look on this PC,
  and the same question runs away the same way every time, so `recheck_failed` couldn't save
  those. Side by side on 183 scenes from 46 past videos (The Resident, Person of Interest),
  the owner's adult settings: instruct ~7 s a look, none failed; thinking 11 failed at the
  4-minute limit (9 of 29 kisses). Instruct was right on all 4 drug disagreements (a drip, a
  blood draw, an injection are not "illegal drugs"), even on kisses, the same on gestures,
  mixed on nudity (it calls a shirtless patient "implied"). On gore it answered "blood" even
  for open surgery when asked for a level, so `LOOK["gore"]` is now a checklist (`GORE_SEEN`:
  blood, a bloody wound, open surgery, organs, brain, bone, a severed or mangled body part, a
  bruise or rash, stitches) and `gore_level` decides: anything inside a body is Gore, blood
  alone Graphic, a bruise, rash or stitches nothing. Scored against 39 gore scenes labelled by
  eye: checklist 33/39 (29 of the 30 clear-cut), thinking 34/39 (28/30), the old question 18/39;
  adding a backstop from its own description didn't help. `VISION_MODELS` starts with
  `qwen3-vl:8b-instruct` (then the thinking build, then qwen2.5vl); existing installs download it
  once on "Getting ready" ("newer AI models", 6.2 GB). The Resident S03E12 with the same saved
  scans: the AI helper's part 19.7 -> 4.3 min; lines, mutes and voices identical; a passionate
  kiss the thinking build had timed out on is now cut, the surgery cut a little more fully, and
  one short kiss it had offered unticked isn't found.
- At most 50 plain terms to a filter (1.18.55, 2026-11-11; from CleanListen 1.17.20, the owner:
  "Yes, add it"). CleanListen's Scarlet (Unabridged), one 7-hour MP3, failed to save with
  "Error when evaluating the expression ... for enable" using the 1.18.26 scheme (500 ranges to a
  filter, bracketed in 50s); neither app could make it fail here, but 50 plainly added up reads
  in any ffmpeg. `_mute_filters`, the quieter music (`_chunks`, `RANGES_PER_FILTER`) and the cuts
  (`_cut_filters`: one select/aselect per 50, which leave the times alone, then one
  setpts/asetpts) are chains of filters; only the time the cuts take out (setpts can't be
  chained) is still bracketed past 50 cuts (`_sum`). The same in `cvcore._range_filters`.
  Save errors shorten ffmpeg's long quoted expressions (`_short_error`), so its reason shows.
- Nothing heavy runs beside the AI helper (1.18.54, 2026-11-10; the owner: "lets get back to
  effieciency", "All four", then "Yes, trim and test"). Whole cleans timed on this PC (16
  threads, 8 GB RTX 5070), the owner's settings: Castle S1E2 12.5 min (picture scan 4.3, the AI
  helper's reading 3.5, listening 1.8, voices 1.3, closer look 1); The Resident S03E12 24 min,
  16 of them the closer look (~150 scenes). The AI helper (Ollama; its models are only partly
  on the graphics card) slows down badly whenever the processor is busy, so running things
  beside it lost time: reading the dialogue during the picture scan made Castle take 25 min
  (each conversation 2 -> 17 min); telling voices apart during the closer look (1.18.46)
  made its checks time out and be done again (16 min instead of 12); the picture scan during
  the listening was 25 s slower. Kept: the AI helper starts in the background (`start_ai`
  in analyze, waited for after the listening; the window starts it in a thread instead of
  waiting up to 20 s; `ai.ollama_starting` (tasklist) so a second server isn't started),
  the closer look runs on its own and always ends with `recheck_failed` (a scene was left
  "not double-checked" without it), "Finding language" has its own small part of the
  progress bar (`lay_out`, step "lang"; it showed 97% then went back to 79%; language is
  found before the picture now, its notes still after the picture's, `lang_notes`), and
  speaker numbers are the same every run (`line_voices` split a man/woman tie by a set's
  random order: `min(sorted(kinds), ...)`). Every line, mute, scene and note came out the
  same as before in all the runs. The closer look itself is now the slowest step.
- A save that stops moving is stopped and tried another way (1.18.53, 2026-11-10; the owner, on
  her MSI laptop: Castle S1E2 "(Clean)", a clean copy cleaned again after the update, got stuck
  saving several times and nothing said why; "Yes, add it"). Re-saving clean copies here worked
  every way tried (mutes only, with and without subtitles), so the cause is on that laptop.
  `render`'s `attempt` watches ffmpeg's progress from another thread (a stuck ffmpeg prints
  nothing, so the read loop would wait forever and miss Cancel too): when neither `out_time_us`
  nor `total_size` has grown for `SAVE_STUCK_SECS` (300; not after `progress=end`, while the
  index is moved to the front) it's stopped, the partial copy removed, and the next way tried
  (another encoder, then the careful way). The progress line says "no progress for N min;
  after 5 it tries another way" (each `SAVE_STILL_SAY`). If every way gets stuck, the error
  starts "Saving the clean copy of ... stopped moving at 12:34 of 41:00, every way it was
  tried" (`STUCK_SAID`, `_clock`), with what ffmpeg said, and the window offers to send it in.
- Telling voices apart is faster with the same results (1.18.52, 2026-11-10; the owner: "why
  do we need to tell voices apart?", then "1, 2 and 3"). Speaker separation took 3-4 minutes of
  a 44-minute episode, mostly sherpa-onnx making ~3,800 voice prints one at a time.
  `ai._separate_fast` does sherpa 1.13.8's own pyannote steps (a port of
  `offline-speaker-diarization-pyannote-impl.h`) with the 10-second windows and the voice
  prints several at a time (`speaker_workers`: 4 copies x 2 threads on 16), using sherpa's own
  voice-print maker and grouping, and copying its float32 rounding, MSVC `partial_sort` ties
  (`_top_k`), joining and sorting. Only with sherpa-onnx `PORTED_SHERPA` (the installer doesn't
  pin it); another version, a clip of one window or any error uses sherpa's own, now with 8
  threads on 16 (`speaker_threads`; small PCs as before). The man/woman/child guess runs
  several lines at once on its own tagger copies (`find_voices`: cpus/2, at most 8;
  `line_voices` takes a list). Checked against the speakers saved for all 113 past videos
  (75 hours, 62,809 speech parts): every one identical, 7,872 s in all (about 77 s for a
  44-minute episode, was 186-234 s); The Resident S03E12's 763 guesses 11 s -> 3.5 s, identical.
  Measured and rejected: more threads for sherpa's own (8 = 12 = 15, all the same speakers).
- Dark scenes are brightened and checked, not skipped (1.18.50, 2026-11-09; the owner: "the
  picture scanner skips dark frames, is that going to allow intimate scenes through?", then
  "Yes, build and test"). In 148 saved reviews 42% of the intimate scenes cut were mostly
  `too_dark`, and only Claude saw them. `_visual_scan_here` now stretches a too-dark frame's
  levels (`ai.brighten`: 1st-99th percentile, at most `LIFT_MOST` 4x so noise isn't blown up)
  and checks it when that shows something (contrast >= FLAT_STD); its number goes in
  `pictures.json` `"lifted"` (lum stays the original). `nudity_scenes` and `clip_candidates
  (lifted=)` count lifted frames; the scene is marked `"lifted"` and the AI helper gets its
  stills brightened the same way (`grab_frames(lift=)`, ffmpeg `colorlevels`). Brightened
  frames are noisier, so a dark nudity scene starts unticked ("not double-checked, so only cut
  if you tick it", `DARK_UNCHECKED`) until the AI helper confirms it (`check_nudity`); dark
  kiss/bed finds were already unticked unchecked. Black or featureless frames stay skipped.
  `PICTURE_VERSION` 4, so older scans are done once more. Trial on 63 episodes with saved
  answers: 18 of 22 dark intimate scenes caught (none before without Claude), 19 false alarms
  (Claude listed nothing there; ~1 every 3 episodes). Scores on frames bright as they are are
  identical; the scan takes longer in dark shows (The Resident S03E12, 22% dark: 211 -> 264 s;
  Person of Interest "Til Death", 59% dark: 139 -> 274 s), and the AI helper has more to look
  at (6 -> 9 and 0 -> 5 finds).
- The listening and the sound check are faster with the same results (1.18.49, 2026-11-09;
  the owner: "lets do the audio now", then "Just 1 and 3"). `load_listeners` loads two
  speech recognizers (threads split) when `how_many_listeners`: this video has 6+ threads
  and `available_memory_gb() >= LISTENER_GB` (3; each copy is ~0.7 GB); `transcribe` takes
  one or a list and hears each 30 s part on its own, two at a time, results kept in order.
  The sound check (`sound_scan`, `load_tagger(2)`) runs in the background during the
  listening when both are needed; on its own (old way) when the words were heard before.
  Measured and rejected: more listening threads (12 = 8), several parts in one decode
  (changes the words: 316 became 325), 3 listeners (1.4 GB extra). Not chosen: the picture
  scan during the listening (23% less for the pair on this PC, less with videos at once).
  Old vs new, this PC: 5 min of Curious George, listening 14.6 s -> 10.7 s; whole runs
  (listening, sounds, pictures) The Lamp of Love 26.4 -> 22.7 s, Living for the Light 47.5
  -> 40.8 s, Curious George (87 min) 15 min 49 s -> 12 min 48 s; all 7,871 words and every
  sound score identical.
- The picture scanner is faster with the same scores (1.18.48, 2026-11-09; the owner: "is it
  optimized fully?", then "1, 2 and 3"). `_visual_scan_here` reads frames on the main
  thread, skips those `too_dark` (rounded lum < DARK_MEAN 40 or < FLAT_STD 18, exactly what
  nudity_scenes and clip_candidates leave out; scores stored as 0, left out of the clip
  list), batches the rest for NudeNet, and sends every other one to the picture AI on its
  own thread (bounded queue). `scan_threads`: nudity cpus//4 (max 4), picture AI cpus//2
  (max 8), idle threads don't spin. Measured and rejected: batching CLIP (changes its int8
  scores), more threads (15 took twice as long as 10), hardware video decoding (2x slower),
  a faster resize with the same math (no faster; faster math changes the numbers). Option
  4, NudeNet/CLIP on the graphics card (DirectML), is saved to consider later. Old vs new
  on real videos (this PC, 16 threads):
    - Living for the Light.mp4: 473 frames (13 dark), 34.8 s -> 23.0 s (34% faster); score differences 0/0, same scenes True, same finds True.
    - Whispers in the Willow.mp4: 488 frames (7 dark), 37.3 s -> 24.2 s (35% faster); score differences 0/0, same scenes True, same finds True.
    - The Road to Friendship_ Zoo Adventures: 496 frames (49 dark), 37.2 s -> 21.5 s (42% faster); score differences 0/0, same scenes True, same finds True.
    - 1. Curious George.mp4: 10478 frames (397 dark), 765.4 s -> 482.3 s (37% faster); score differences 0/0, same scenes True, same finds True.
- The AI helper's answers are kept (1.18.47, 2026-11-09; the owner, after CleanListen
  1.17.15 did it for CleanRead: "Yes, add it"). `ai.chat` keys each question by its whole
  Ollama payload (model, words, stills, answer form, settings) and keeps the answer in
  `APP_DATA/ai_answers/<key>.json` (newest `KEEP_ANSWERS` = 20,000, pruned every 200
  saves); `_chat_now` does the asking. A stopped or cancelled run picks up where it left
  off, and the same episode gives the same closer looks and dialogue flags each run (weak
  spot 3, for the local path; Claude/ChatGPT's answers were already kept in `answers`).
  Errors and replies without JSON are never kept. On a spoken test video a second run took
  18 s instead of 54 s with identical results.
- Three checks run while other work goes on (1.18.46, 2026-11-09; the owner: "are there any
  other checks you can see that dont happen simultaneously?", then "yes do all 3. build it so
  that if a gpu isnt available it will still perform all of the double checks"):
  1. `fetch_subtitles` (the .srt/text track, else downloaded before, else a download unless
     none were online last time) starts in the background at the top of analyze() and is
     waited for at "Finding language…". Syncing to what was heard is unchanged.
  2. Claude/ChatGPT's look through the whole picture (`whole_picture`: contact sheets +
     `cc.picture_review`, which now stops between batches on cancel) starts in the
     background once what was heard and the subtitles are in (copies of both), and
     `look_at_picture(..., finds=...)` uses it; returns (finds, stills seen) for the note.
  3. Local only (no cloud reading): when `ai.on_graphics_card()` (loads the picture model
     at `NUM_CTX` like chat(), then /api/ps: `size_vram >= GPU_MOST` (0.5) of `size`; an
     8 GB RTX 5070 holds ~76% of qwen3-vl:8b), voices are told apart in the background
     during the closer look. No graphics card or not knowing: one after the other as before.
     Undone in 1.18.54: it slowed the closer look until its checks timed out.
  Every closer look that ran alongside something (this one, and the one in the background
  while Claude reads) ends with `recheck_failed`: scenes whose check failed (a time limit)
  are looked at again on their own, so every double-check is still done. Checked on this
  PC with a spoken test video: old and new code gave identical scenes, lines, mutes, notes
  and dialogue, local and with a stand-in for Claude.
- The nudity found is double-checked in the same go as the other scenes (1.18.45,
  2026-11-09; the owner: "it seems to spend a lot of time stuck on 'checking nudity'. but
  when it showed the results there wasnt any nudity"). The AI on this PC looked at the
  nudity after reading the dialogue, so the picture model (qwen3-vl) was loaded again just
  for a few false alarms. Now `nudity_checks(nudity_scenes(vis))` join the picture AI's
  candidates in the first closer look (`todo`, also in the background while Claude reads),
  and `check_nudity(..., look=None, checks=...)` uses their verdicts. Same model, stills
  and question. Without the picture AI (no CLIP), the old separate check still runs.
- Cancel goes back to the start page at once (1.18.44, 2026-11-09; the owner, in CleanRead:
  "it taking a while to actually cancel and go back to home screen", then "send this fix to
  clean view and read aloud alos"; CleanListen/CleanRead 1.17.12 do the same). Watching and
  listening, and saving, run through `_start_work(target)`, which gives each its number
  (`self.run`). Every message from that thread is `("for_run", run, msg)`, and `_handle`
  drops it when `run != self.run`. `cancel()` bumps `self.run` and shows the start page
  straight away. The old thread stops at its next check (`stopped()`: `cancel_flag`, which
  closing the window still sets, or a newer run): the workers are told to stop
  (`stop_all`, up to 8 s, now out of sight), and a save's half-written copy is removed
  (`render` writes to a temp file and only renames it when done). New work joins the old
  thread first ("Finishing stopping the last one…"), so two runs never share a work folder
  or output file. `_analyze_now` keeps its own `jobs` list.
- Long steps count under the progress bar (1.18.43, 2026-11-09; the owner, after CleanRead's
  double-check sat unchanged: "is it frozen?", then "can we add the same change to clean read,
  clean view als?"; CleanListen/CleanRead 1.17.10). `counted(progress, f, a, z, total, what)`
  in cleanview_ai and cleanview_claude calls `progress(f, "21–40 of 95")` (falls back to
  `progress(f)`); callers take `lambda f, n="":` and add `also(n)` (" · 21–40 of 95").
  Counted: the local AI's closer look at scenes and nudity, reading the dialogue (lines
  1–25 of 928) and its double-check, each conversation, the cloud's stills (20 per sheet),
  scene checks and scene edges; `in_background`/`wait_for` pass the count on. The cloud's
  dialogue reading and final review are one or two big requests, so they have no count.
- Built-in lessons for an older age count for younger ones (1.18.43, the owner's Castle S1E3,
  2026-11-09, teens with the local AI: all 191 of the show's lessons were under "castle",
  learned from adults' reports, and a teens run looked only under "castle@teens", so none were
  used and 21 of the episode's lines went through). `learn._age_keys(key, older=True)`: a
  "muted" lookup reads this age's key and every older age's (adults: no "@", or "@adults");
  "kept" and "ok_words" stay with their own age. `LearnedLines` also matches when the two
  lines share a stretch of 8+ words that's 60%+ of the lesson, a word heard differently now
  and then ("Ryder Boy" for "writer boy", a lesson split across two heard lines).
- The PC stays awake while videos are watched, listened to or saved (1.18.42, 2026-11-09: a
  CleanRead book paused nine hours overnight when Windows went to sleep; the owner, in the
  CleanListen session: "Yes, add it. to clean view also"; CleanListen/CleanRead 1.17.8 do the
  same). `engine.keep_awake()` calls `SetThreadExecutionState(ES_CONTINUOUS |
  ES_SYSTEM_REQUIRED)` and clears it (`ES_CONTINUOUS`) on the same thread, also on an error;
  `_analyze_thread` (its worker processes run under it) and `_render_thread` hold it. Idle
  sleep only: the screen may turn off, and the lid or power button still sleeps.
- Claude learns from her, not from itself (CleanListen 1.15.3, Blue Ridge, 2026-11-05):
  `learn.examples` (what the dialogue readers and the final review are shown as "they have
  muted / chose NOT to mute") holds only her choices and the shared ones, never
  `claude_muted`/`claude_kept`; `tools/merge_learned.py` no longer puts Claude's verdicts
  in the shared lines either. (Claude's past "fine" is still a hint on the review page.)
- A part of Claude's dialogue reading (500 lines) that fails is asked once more; if it fails
  again its lines go in `unread` and the AI on this PC reads just those (`find_lines`), the
  rest of Claude's reading is kept, and the report says which parts. The first two parts
  both failing still means it isn't working: the error is raised as before.
- Ollama only while CleanView, CleanListen or CleanRead are open (the owner, 2026-11-05; it held
  ~4 GB all day): `ollama_care.py` is CleanListen's (1.15.2), with `videoqueue.py` added to
  `CLEAN_APPS`; keep the two copies the same. The installed copy (`_installed_copy`) calls
  `autostart_off()` on every opening (removes `Startup\Ollama.lnk`, which Ollama's updates put
  back) and `stop_later()` after `mainloop()` (a detached helper stops Ollama once no app or
  worker is running and no model is loaded; if it can't tell, Ollama is left alone).
  `launcher.pyw` falls back to `BookWorm824/cleanview` when `update.json` is missing or broken.
- A freeze or a crash is written down (the tester, 2026-11-03: it stopped responding during a
  movie and didn't say why). If the window doesn't answer for 20 s (`STALL_SECS`), what
  every thread was doing, the step and memory go in `stopped_last_time.txt`; a hard crash
  is caught by faulthandler (`crash_log.txt`). Next start she's asked whether to send it
  in (kind "problem", to the same inbox). `_poll` handles at most 500 messages a go and
  only the newest progress, so a flood of them can't keep the window busy.
- Times: everything counts from 0 = the start of the file, the clock ffmpeg's filters use in
  `render()` (not the file's own start time, which can be 10 s or more on .ts/.vob rips).
  Sound is always read through `_mono()` (or `snap_edges(audio=...)`), which pads a late
  start with silence so the sound and the picture share that clock.

### Auto-update (important when changing files)

`launcher.pyw` reads `version.json` from `raw.githubusercontent.com/BookWorm824/cleanview/main`.
If its `version` is higher (compared as int tuples, so 1.10.0 > 1.9.3) it downloads every
name in its `"files"` list, compiles each `.py/.pyw` to reject a broken download, then swaps
them in. Rules that follow from this:

- **Every release must be sealed** (1.18.147): `python tools/sign_release.py` as the very last
  step before the commit, once everything else is staged. It writes every file's SHA-256 into
  `version.json` and the owner's signature into `version.sig`; an installed copy refuses an
  update without them, or with any file changed after sealing.
- **Every release must bump `version` in `version.json`.**
- **A new module must be added to the `"files"` list**, or installed copies never get it.
- File names must be flat (no folders): the launcher refuses names with `/`.
- New pip dependencies are NOT installed by the updater. Install them at runtime the way
  `install_tools()` in `cleanview.py` does (one-time, with a progress message), and also add
  them to `installer/install.ps1` for new installs.
- The app also checks for updates every 30 minutes and on F5 ("Update now" keeps the review
  in progress: it saves the session to `last_review.json` and reopens it after restart).

## Files

| File | What it does |
|---|---|
| `CleanView.pyw` | The tkinter UI (~1,950 lines). Start page (pick files/folder, filters, "Filtering for" age profiles, who reads the dialogue), progress, the review page (Found / All dialogue / Ask Claude tabs), done page. Update bar, session save/resume. |
| `cleanview.py` | The engine (~2,450 lines). `analyze()` finds everything and returns a JSON-able state dict; `render()` writes the clean copy and report with ffmpeg. Also picture/sound scanning, scene building, subtitle download and syncing, Claude/ChatGPT picture review, applying AI reviews and chat edits. |
| `cvcore.py` | Speech recognition (sherpa-onnx, NeMo Parakeet TDT 0.6B int8), word lists and `find_language()`, timing helpers, `snap_edges()` (move mute edges into silence), ffmpeg helpers. |
| `cleanview_ai.py` | Local AI: CLIP (ViT-B/32 ONNX) picture categories, NudeNet, audio tagging, speaker separation (pyannote segmentation + TitaNet via sherpa-onnx), and the Ollama helper (`qwen3-vl:8b-instruct` checks scenes, then the thinking `qwen3-vl:8b`; `qwen3:8b` reads dialogue; falls back to qwen2.5). |
| `cleanview_claude.py` | Claude through the **Claude Code CLI** (`claude -p --json-schema ...`, uses the user's Claude plan, no API key). Dialogue reading, the final "review everything" pass, the chat, picture review from contact sheets. Also the provider switch (`use("claude"/"chatgpt")`). |
| `cleanview_gpt.py` | ChatGPT through the **Codex CLI** (`codex exec ... --output-schema`), same interface as the Claude path. Strict JSON schemas (all properties required). |
| `cleanview_gemini.py` | Gemini through Google's **Gemini CLI** (`gemini -p ... -o json`, signed in with a Google account, no API key), same interface. Installed with npm (needs Node.js 20+). The CLI can't take a schema, so the shape is described in the prompt and the reply is checked (asked again once). The prompt goes in through stdin; pictures are copied into an empty work folder and named with `@picture1.jpg` on the command line. Chats are kept by CleanView (`APP_DATA\gemini\chats`), not the CLI. Provider key `"gemini"` (`cc.OTHERS`). |
| `cleanview_accounts.py` | Each person's own Claude, ChatGPT or Gemini sign-in inside CleanView ("Use a different account" / "Sign out" on the start page). Claude Code, Codex and the Gemini CLI keep their sign-in in a folder (`CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `GEMINI_CLI_HOME`); CleanView's own is `APP_DATA\accounts\<ai>\<n>`, so the PC's own sign-in is never signed out or changed. A new sign-in goes in a new folder and is only used once it worked (`keep()`). With none, the PC's sign-in is used. |
| `cvlang.py` | Other languages (1.18.80, Spanish first): the list of languages, each one's word lists and guards, the listening model for other languages and its one-time download, and the language being cleaned now (`LANG`). Must not import cvcore. |
| `cvsweeper.py` | The little cleaner sweeping the logo on the working page (1.18.109): drawn with numpy, `Walker` (where he goes), `Sweeper` (him on the Tk canvas). |
| `cvlook.py` | The drawn look (1.18.77): rounded cards, pill buttons, switches, the segmented choice, option cards, icon badges, chips and tick boxes, drawn with numpy as PNGs for Tk, and the ttk buttons, tabs, scroll bars, progress bar and fields in the same look. tkinter and numpy only. |
| `cleanview_learn.py` | Learning from the user's choices per show (`learned/<show>.json`, key `show@profile`), Claude findings log (`claude_findings.csv`), exports ("Save what we refined…", "Send what CleanView learned…"). |
| `videoqueue.py` | Several videos at once: each video is watched and listened to (`analyze`) in its own worker process, "Videos at once" at a time. `Workers` (the window side) and `main()` (the worker, run as `CleanView.exe videoqueue.py <work>/queue_task.json`, one JSON line per message). Also `plain_error`, used by the window too. |
| `ollama_care.py` | Ollama only while the apps are open: out of Windows startup, stopped after the last one closes (same file as CleanListen's, plus `videoqueue.py` in `CLEAN_APPS`). Standard library only. |
| `picture_taught.json` | The taught picture check's weights (1.18.106), made by `tools/picture_train.py`. |
| `shared_learned.json` | Built-in knowledge merged from users' exports; shipped with every update. Merged with `tools/merge_learned.py`. |
| `launcher.pyw`, `update.json` | Auto-updater (above). |
| `installer/` | `install.ps1`, `Install CleanView.bat`, `READ ME FIRST.txt`. Zipped by hand as `CleanView-Setup.zip`. |
| `tests/` | The test suite (see **Tests** below). Not shipped by the updater. |

## Tests

Run from the repo folder with the app's own Python (it has the packages the app imports):

```
"%LOCALAPPDATA%\CleanView\venv\Scripts\python.exe" -m unittest discover -s tests -v
```

(In PowerShell: `& "$env:LOCALAPPDATA\CleanView\venv\Scripts\python.exe" -m unittest discover -s tests -v`.)

- Plain `unittest`, nothing extra to install. Takes a few seconds; no models, ffmpeg,
  Ollama, Claude or internet needed.
- `tests/support.py` is imported first by every test file: it points `LOCALAPPDATA` at a
  throwaway folder **before** any app module is imported, so real settings, learned files and
  reviews are never touched, and it makes small made-up sample data (an old-style learned
  file, a sample review). Don't use anyone's real videos, learned files or reviews in tests.
- `test_learning.py`: learning only counts her own choices, the one-time clean-up of old
  learned files, hints vs her own choices in `apply_review`.
- `test_scenes.py`: the local AI's "can't see clearly" check and `merge_scenes`.
- `test_ui.py`: plain error messages, and the real window on the sample review (message boxes
  are faked): tick boxes, text size, the working page's list and time left, start-page
  ticks kept on close, "Review everything again" keeping ticks made meanwhile. A CleanView
  window flashes up briefly; these skip where there's no screen.
- `test_words.py`: word lists, bleeped subtitles (`unbleep`), phrases in `listed_word` and
  `find_language`, and subtitle words near other mutes (`already_muted`).
- `test_timing.py`: makes tiny videos with ffmpeg and cleans them with the real `render()`
  (a .ts whose clock starts at 10 s, an MKV whose sound starts 1 s late), and checks
  `snap_edges` on made-up sound. Uses the installed app's ffmpeg if none is on PATH;
  skips if there's none.
- `test_accounts.py`: signing in to another Claude/ChatGPT/Gemini account (a fake `claude`), and that the PC's own sign-in is used again after signing out.
- `test_own_exe.py`: CleanView.exe's description and icon, made once, not with Smart App
  Control on, and a failed try not used again.
- `test_freeze.py`: the freeze and crash notes, sending one in, and `_poll` under a flood.
- `test_reports_nov.py`: lessons from the November reports (long prompts through stdin,
  sound-only and talk-only scenes, misheard swears, names in the subtitles, a bare "God!").
- `test_reports_nov6.py`: the tester's word-only after an old keep, remembered scenes' wording,
  one moan offered, the Resident S3 lessons and the drug store note built in.
- `test_title_big.py`: the progress page's title is the name without the extension, big
  and bold.
- `test_tester_nov7.py`: the findings spreadsheet for just this video, newest first, and
  the logo on the progress page.
- `test_save_fails.py`: the careful last try, plain reasons from ffmpeg's errors, and
  offering to send in what went wrong.
- `test_save_stuck.py`: a stand-in ffmpeg that hangs is stopped and the careful way saves
  it (or, stuck every way, the error says where; with cuts the next encoder is tried); a slow
  but moving save, and the quiet end, aren't stopped; Cancel works while ffmpeg is silent; the
  progress line says it hasn't moved.
- `test_picture_model.py`: the instruct picture model first (the thinking one until it's
  downloaded on "Getting ready"; a failed download tried again up to 3 times, the old "tried"
  mark counting as one, "done" once it worked), and the gore checklist: what it ticks decides
  Gore, Graphic or nothing (a rash is dropped), as asked in the closer look.
- `test_scan_record.py`: progress messages belong to the right steps, the "Took ..." note,
  how much of a loaded model is on the graphics card, and the record in "Send what we refined"
  (none for an older review).
- `test_save_space.py`: the size estimate, the save folder and room on the review page,
  and asking before saving when it won't fit.
- `test_spanish.py`: Spanish words found by group (and everyday look-alikes left alone: folleto,
  vergüenza, concha, perra, Jesús the name, rayos X), only ticked groups, her own words, only
  listed words muted alone; English exactly as before and after switching back; the AI
  readers told the language; the model only needed for another language, downloaded once from
  a stand-in server and put in place, a wrong or failed download leaving nothing; a Spanish
  video without the model says so; the video's own language for .srt files, the sound track
  and the online lookup; the choice on step 1 kept. With `CLEANVIEW_TEST_MULTI` set to the
  real model's folder, real Spanish is heard and one of its words muted.
- `test_french.py`: the same for French: words by group, the joined-on short words taken off,
  everyday look-alikes left alone (un baiser, la ferme, pique-nique, Homo sapiens, elle est
  mince), Quebec's swears, French .srt files and sound track; real French heard with
  `CLEANVIEW_TEST_MULTI`.
- `test_save_fails.py` (NoRoom): a save that fails on a full drive says where, how much is
  free and what to do, and isn't offered for sending; an unexpected failure still is.
- `test_words_from_cleanlisten_1_17_44.py`: fooling someone, "play dumb" and "shut it softly"
  left alone; "Don't be a fool", "What a fool you are!", "That's dumb", "Shut it!" still muted.
- `test_logo_3d.py`: the shipped icon is the tool's output from the flat one (same shape,
  lighter top, the picture still white), CleanView.exe made before gets it once (one in use
  is tried again), and only this install's shortcuts are pointed at a copy named by its
  contents, again when it changes.
- `test_sweeper.py`: the cleaner is a tenth of the logo, stays on it for three minutes of
  walking, sweeps with puffs, faces both ways, draws only himself (his cap's red), is quick,
  wanders and moves on the working page, follows a smaller logo and stops when the page goes;
  his feet don't slide while on the ground, his knees bend, poses ease into each other, and
  Pause (`engine.PAUSE`) stops him leaning on his broom until Resume; the push broom is in
  front, pushed out and back with the dust ahead of it, stood up when paused, his hands in
  reach, and the detail (shirt, brass, eye white, hair, outline) is drawn.
- `test_auto_update.py`: an update found installs by itself on an idle start page or the done
  page, not with videos chosen, while cleaning or reviewing, with a box open or the window just
  used; it waits and goes ahead once it's safe; only one wait at a time.
- `test_black_beauty_words.py`: "pussy" always, "jerk" at a person but not a movement, "dumb"
  as an insult but not unable to speak.
- `test_forest_gump.py`: the slur "coons" and "faggotty" (not raccoons or the cat), the strip
  club phrases for every age, soda isn't drinking, "Dick" as a name written so (not "such a
  Dick"), the nine Kids lessons, the club's lines for every age, the notes, and the
  principal's visit cut by its lines in any copy, only with sex or sexref ticked.
- `test_text_scale.py`: every text size one step bigger, and each window of a process starts
  from the PC's own scale (not the last window's).
- `test_taskbar_logo.py`: the window has its own taskbar name (set before the window is
  made) and carries the green logo, big and small.
- `test_taught_pictures.py`: the shipped checks load (and are in version.json), a run of
  taught hits is a find and a blip isn't, not twice where a description found it, dark frames
  left out, no file changes nothing, a new file redoes the scans, and taught finds count only
  with the AI helper's agreement.
- `test_poi_s1e4.py`: "heck" heard where the subtitles say "hay" offered unticked, other
  sound-alikes as before and the unlike ones still not; "Benton's conquests" found and just
  the word muted, the Norman Conquest not; the comfy-bed line taught for Person of Interest.
- `test_thumbs_later.py`: a chat cut doesn't wait for its pictures (a slow stand-in), which
  are put on its card when ready, once; the chat's untick holds; given `work` the engine
  still makes them.
- `test_poi_s1e3.py`: someone's other woman found and just "other woman" muted (also said as
  "woman's"), other women and men left alone; "grateful señoritas" with or without the accent;
  screwed us / screw with us / screwed over with the mild words, screws and "screwed up" left
  alone, "screw you" as before; "a cheat" taught for Person of Interest, "cheater" not listed.
- `test_kiss_buttons.py`: the kissing buttons say "Cut", set the same levels, and fit the
  window at Normal and Largest text size.
- `test_poi_s1e2.py`: listed words with 'd/'ll/'re/'ve joined on found, possessives as before,
  everyday contractions left alone; stepping out on / cheating on a person found and just
  those words muted, stepping out onto a place or cheating on taxes not.
- `test_poi_names.py`: "<show> S1 - (1)" names read as season and episode, learned under the
  show; years and sizes in brackets not episodes; the names that worked still do.
- `test_chosen_bigger.py`: the chosen videos' line in Semibold 12, "Nothing chosen yet" as before.
- `test_progress_bar.py`: the slow steps get most of the bar (her laptop's figures: the
  picture done at about a quarter, the reading about half), in order and full, this PC's own
  speeds winning, saved work a sliver, every step that runs showing, laid out again from where
  it is, voices timed for next time; a whole scan with stand-ins: voices moving while they're
  told apart, the bar only going forward (also without the AI helper), failed voices said.
- `test_aladdin.py`: "Al" heard as "hell" offered unticked once the subtitles write "Al" as a
  name somewhere (also at a sentence's start), a real "hell" still muted, an ordinary other
  word only noted; the two lessons muted for Kids and Young kids with their filters, not for
  Teens or Adults.
- `test_long_hair.py`: the picture checks told long hair alone isn't a woman (the AI on this
  PC's kiss and intimate looks, the cloud's rules); a two-women or two-men scene with a man's
  and a woman's voice there offered unticked (also its tick), left alone otherwise (the voices
  later, a man and a woman, her own choice, another kind, no voices, already said), only for
  the AI on this PC's scenes.
- `test_castle_s2e6.py`: its six lines taught under their filters; the short list's new
  phrases (sleeping with..., lovers, sexy) and what they leave alone; who's who (only names in
  love talk, only answers the dialogue shows, nothing asked when there's no one, a failed
  question, English only), told beside the lines to both readers and in the report's notes;
  a conversation's quote over two lines kept, made-up words still thrown away.
- `test_pause_time_left.py`: the work clock leaves frozen time out (also before its helper
  notices), counts a short hitch, leaves out pausing in its own process; no jump in the time
  left after a 4-hour pause, the speed remembered without it; a real process frozen the way
  Pause freezes a worker.
- `test_cartoon.py`: telling a cartoon (most stills, the average, too few to tell, the
  closest live action and a real cartoon's scores), what she said winning and kept per show
  or movie, a failed check changing nothing; sound effects unticked (not with a gun said or
  subtitles), unconfirmed nudity unticked, joined to a fight cut as that, the closer look
  told; the review page's line and "Not a cartoon" (ticks them again, not her own untick,
  remembered), nothing for live action.
- `test_lucy_lessons.py`: "gay" meaning happy before round/old/spirits... left alone (words and
  lines), still a same-sex word otherwise; the heart rule and the show note; the false alarm
  taught; her note for everything. Also in `test_words.py` (GayRound).
- `test_blasted.py`: the oath (blasted before a noun, blast it/you, blast and damnation, oh
  blast), only with the minced oaths, and blown up / loud / drunk / "a blast" left alone; also in
  `test_words.py` (Blasted) for the CleanListen cross-check.
- `test_poldark.py`: "<show> S1 Ep. 1" names (with or without the dot, a dash, "episode",
  underscores) read as season and episode, the names that worked still do, disc names still
  can't be told, learned under the show.
- `test_language_switch.py`: Spanish picked and English heard cleaned as English (listened to
  again with English's model, its words muted, the note, subtitles looked for again in English
  after the first look), French picked and Spanish heard, the note not technical, cleaned again
  from what was heard before; the right language, too little heard and English picked change
  nothing; German only said.
- `test_one_preview.py`: Preview pressed twice (or another one meanwhile) opens one player, the
  button says "Opening…" and is back after its seconds; a failed preview says so and can be
  pressed again; the page built again meanwhile.
- `test_selena.py`: the three Selena notes built in and given to every video, the older ones
  still there.
- `test_auto_language.py`: each language told from a sentence of it (also as the model writes
  it, accents or not, Spanish from Portuguese), German, Italian and Ukrainian named as not
  cleaned yet, too little or only names not told; the sound track's labels; English first then
  Auto in the list, Auto needing the model; working it out with stand-ins (the label alone,
  listening when there's none, kept, English when it can't tell, a plain refusal, no model);
  Auto taking the video's own main track; the drop-down; and with `CLEANVIEW_TEST_MULTI` the
  model's real samples and a whole clean on Auto.
- `test_portuguese_russian.py`: each language's swearing by group, everyday look-alikes left
  alone (o puto, a bicha, raios X; хуже, небо, хлеб, блин the pancake, черта, Херсон,
  гейзер), only ticked groups, listed words; an AI's quoted words found in a Russian line, a
  Russian line learned as itself, a Cyrillic file name; each language's .srt files, saved
  files and lookup; every language having all its pieces.
- `test_time_left.py` also: the wait before a step moves isn't counted as its time, no jump
  when its own speed takes over, long times in hours.
- `test_check_failed.py`: a video that failed while checked asks once, with the reason; Yes
  writes the note (no home folder in it) and sends it as a problem, No sends nothing; a
  copy-protected video alone, or no inbox, gets the old box; a send that fails keeps the file
  and says where it is.
- `test_say_ai.py`: older notes and labels shown the new way (a name at the start, after by /
  Asked / per; nothing else touched), the steps still told apart, the review page naming none
  of the three for each of them while a character called Claude keeps his name, which one it
  was still kept, and step 3 still naming them.
- `test_spanish_in_english.py`: the short Spanish list found in English sentences (with and
  without accents, the slur with the same-sex words, only with swearing ticked, an AI may
  mute them alone), and everyday English left alone (coo, con carne, Concha, Mr. Ching).
- `test_no_internet.py`: the check without touching the network (a stand-in socket; the
  setting for tests), nothing looked up offline but the video's own and earlier downloads
  still used and no miss remembered, the note; Start cleaning offline asks, No stays put, Yes
  cleans without looking online, and online nothing is asked.
- `test_sections.py` (Steps): no subtitle switch on step 1, subtitles asked for whatever an
  older settings file says, and the small print saying so.
- `test_ask_box.py`: a long answer under a scene, a line and a word is never wider than its
  box, at each text size, in the standard window and a narrow one, and after the window is made
  narrower; the answer kept on the card too.
- `test_updated_note.py`: the "updated to version" line shows after an update, is gone after
  its seconds (also "up to date"), isn't there without an update, and a page built again
  meanwhile doesn't trip over it.
- `test_castle_s2e1_words.py`: "stripper pole" found and muted from "stripper" to "pole"
  (other poles left alone); a stripper who's a person found, the tool or chemical not (paint,
  wire, wallpaper, asset stripper, stripper clip) and not muted in a line; "Sexy. Sexy's" gets a mute each, heard
  or not, and a word asked for twice but said once gets one; the two Castle false alarms built
  in as fine.
- `test_plain_notes.py`: which notes are technical and which are about the video, the review
  page showing only the video's, a real saved report file with them as its last lines under
  their heading (the version too), the saved review keeping them all, and "Send what we
  refined" carrying them.
- `test_icon.py`: the window and its taskbar button get the logo (Windows says the window has
  an icon), it's set again after the window is up, a try that fails is written down and the
  next one still sets it, a closed window is left alone.
- `test_review_speed.py`: the rounded buttons' and tabs' pictures have a wide middle for Tk to
  repeat, pieces that give their own size keep it, and a button is no bigger for it.
- `test_time_left.py`: a made-up laptop scan (reading the dialogue most of the time, a small
  part of the bar): the time left within a tenth all through the reading, never "a minute"
  with many to go, as before in the first step with nothing remembered; each step's speed
  remembered and used from the first minute next time, scaled by the video's length, by who
  reads; saved work not remembered; the file blended, and a broken one ignored.
- `test_theme.py`: both looks name the same colours, light is the look as it was, dark sets
  every name and the drawn pieces, dark text can be read, the note box isn't brown in dark, no
  colour written into a page; the button changes the look, keeps her choices and step, is
  remembered; every page builds in dark.
- `test_hard_rule.py`: fart, condom and semen always removed (not farther, condo, seaman); the
  word muted wherever it's said with its box ticked, also in a line left alone and in
  detective or coroner lines with that box on or off; no AI or built-in lesson keeps them; a
  condom in the picture looked for with the sexual references box, double-checked, offered
  unticked when it isn't, and asked of Claude, ChatGPT and Gemini.
- `test_explicit_findings.py`: what counts as explicit detail in a finding (not tearing up a
  letter, a bullet that penetrated, plain case talk); the whole line muted with sexual
  references ticked, the coroner box on or off; not undone by an AI or a "fine before" hint,
  still by her own choice.
- `test_code_check.py`: the bugs the code check found (a word said twice, the word itself
  before a longer one, another video's subtitles, a stretch inside another, a shorter lesson
  further on, a long conversation's split, a preview kept by start and end).
- `test_save_folder.py`: the chosen save folder kept after closing and when videos are chosen,
  "Next to the video" going back, a missing folder passed over but kept, other settings not
  losing it, and "Change..." on the review page kept too.
- `test_sections.py`: the nine sections hold every filter, Medical on its own, each tile's
  switch (some -> all -> none, the kissing choices too), the counts after changing age, one
  section open at a time and remembered; the steps (one shown at a time, Next and Back, the
  list saying what's chosen, Start without videos going to step 1, a video that has gone, a
  click needing a press and a let-go on the button).
- `test_coroner_talk.py`: the coroner/doctor filter everywhere a filter needs, per age; its
  short list (not everyday talk); case talk not a sexual reference and left alone with it off,
  whole lines muted with it on; the Castle coroner lessons only with it.
- `test_castle_drive_reports.py`: the Drive folder's Castle lessons built in, her unticks not
  muted (the two joined lessons gone), the innuendo after them still muted, no coroner talk.
- `test_sexual_talk.py`: a conversation's sexual talk found (quick yes, which lines, each
  confirmed), not when the quoted words aren't there or the line-by-line look says no, the
  quiet conversations asked nothing more, innuendo counted; in the reading only with that
  filter and not when Claude reads; a listed word stays just the word.
- `test_castle_s2e3.py`: its lines built in for Castle (not the coroner's or everyday lines),
  the insult a false alarm, skinny dip / chastity belt / naked photos on the short list (not
  skinny dippers, the naked eye), and the scan record's picture runtime.
- `test_laptop_speed.py`: each conversation is asked a quick yes or no first, with the same
  words, and the details and the confirmation only on a yes.
- `test_picture_runtime.py`: the switch wanted (another version installed) and not (already
  1.24.4, or none: the first install pins it), done with --no-deps, put back when it won't
  load, given up after 3 failures; "faster picture checker" on Getting ready only when the
  picture is checked; new installs pinned.
- `test_pause.py`: what pausing freezes and unfreezes (each process's family, in reverse,
  one started while paused at once, finished or untracked ones left alone), paused time
  counted, listeners told; a real counting process stands still while paused and goes on
  after; keep_awake lets go and asks again; a save paused longer than the stuck-save limit
  isn't taken as stuck; the window's button, Resume restoring the line and leaving the pause
  out of the time left, and Cancel/closing/the workers resuming first.
- `test_slow_pc.py`: questions to the AI helper get 3 times as long when its model isn't
  mostly on the graphics card (or isn't loaded yet), the usual limit when it is (50% counts, as
  on the owner's laptop), each model on its own, and no Ollama to ask counts as slow.
- `test_one_window.py`: the lock (held elsewhere, waited for, held twice by the same
  process), finding a window one process down, what a click does (open, opening, not open,
  Update now, couldn't start apart), the app part (another won; Update now waits longer), and
  the opening box closing when the window is up or the program stops.
- `test_medical.py`: the Medical box per age and for older settings; the AI on this PC's
  "medical" answer turns gore into a Medical scene, cut with the box on, offered with it off,
  violent gore still Gore; Claude's kind and level, wanted only when ticked; a medical needle
  is Medical and drug use stays Drugs (each with its own box), needles looked for with only
  Medical ticked.
- `test_castle_s2e1.py`: a learned line whose ending differs isn't the lesson (the lesson
  itself, a word heard differently and a split line still are); a same-sex flirt with a man's
  and a woman's voice heard there is offered unticked, only men's or unknown voices still cut.
- `test_long_mutes.py`: muted stretches of 4 s or more (joined across short pauses, mostly
  muted) are cut, shorter ones and words muted one by one stay muted; a real save is 5 s
  shorter and the report says why.
- `test_many_mutes.py`: saving with 150 mutes and 120 cuts, and 1,600 mutes and 60 cuts; each
  filter at most 50 plain terms (the cuts' setpts bracketed); long expressions shortened in
  errors; ffmpeg's "Cannot allocate memory" for a filter not said as running out of memory.
- `test_shawshank.py`: doors, slams, a typewriter and sobbing heard more clearly than
  gunfire aren't gunfire; real gunshots and screams still count; older scans as before.
- `test_gunshots.py`: real gunshot sounds the owner sent (the tagger's scores in
  `gunshot_sounds.json`, also with noise under them) stay cut as violence, and the G.I. Joe
  clips (`gunfire_clips.json`) are cut from the first shots to the last. Two she sent
  ("cap gun", "chop") aren't found by sound: counting those labels or matching against
  these gunshots cut soda cans, clapping, glass and footsteps among 2,000 everyday sounds
  (ESC-50, tested on this PC only), which also showed no doors, knocks or typing cut.
- `test_chat_looks.py`: the chat asks to see a stretch and cuts what it saw, its stills,
  and same-sex couple affection in the picture, by context.
- `test_person_of_interest.py`: the Person of Interest lessons and the same-sex "wife" note.
- `test_fifty_first_dates.py`: movies looked up as movies, numbers spelled out for the
  subtitle site, an older "none online" asked again, "nympho" and the lines built in.
- `test_walk_to_remember.py`: its lines built in, its prayers left alone.
- `test_stereo.py`: a 5.1 video's clean copy has stereo first (default) and the surround
  second, both muted and cut, in MP4 and MKV; a stereo video keeps one track.
- `test_i_love_lucy.py`: "<show> 1 - Ep. 1" names, and a lone "Valentine" as a name.
- `test_castle_s1.py`: learned lines worded or split differently still muted, a harmless
  piece or a short everyday line not; "Hell" in a title.
- `test_bondage.py`: "bondage" and "safe word" as sexual references, not slavery.
- `test_castle_s1e2.py`: a phrase muted from its first word to its last, heard or placed.
- `test_list_words_only.py`: the no-AI list mutes just its words; what an AI found, other
  filters and learned lines stay whole (a learned line's list words muted too).
- `test_castle_s1e5.py`: "the affair"/"an affair" on the short list (not Internal Affairs,
  "none of your affair", "quite an affair"); a learned line unticked keeps "affair" muted;
  the checked Castle lessons built in.
- `test_keep_awake.py`: set and cleared on the same thread (also after an error), never the
  display; watching and saving hold it.
- `test_audio_speed.py`: two listeners give the same words in the same order and both take
  turns, progress stays in order, two only with 6+ threads and 3 GB free; the sound check
  starts before the listening (on its own when the words were heard before).
- `test_voice_speed.py`: the faster speaker separation gives sherpa's own speakers on
  made-up voices (also 1 worker and 1 thread, and through `separate_speakers`); one window,
  another sherpa version or an error uses sherpa's own; ties picked as MSVC does; several
  tagger copies give the same man/woman/child guesses. Borrows the installed app's speaker
  models when the repo has none; skips without them.
- `test_dark_scenes.py`: a dim frame brightened to its full range (noise at most 4x, black
  stays black); brightened nudity and picture-AI frames count, a dark nudity scene is unticked
  until the AI helper confirms it (and bright ones ticked as before); a real scan of a bright,
  dim and black video brightens the dim part only; the AI helper's stills are brightened too.
- `test_scanner_speed.py`: "too dark" is what the scenes leave out; threads shared; a real
  scan of light-dark-light video skips the dark frames (scores 0, not in the picture AI's
  list), gives each picture-AI score to its own frame, matches one-frame-at-a-time nudity
  scores, stops when the picture AI breaks, and works without it.
- `test_ai_answers.py`: the AI helper is asked once for the same question; other words,
  model or stills ask again; errors and replies without JSON aren't kept; a stopped closer
  look picks up where it left off; the dialogue reading comes out the same each run.
- `test_overlap.py`: a whole analyze() with stand-ins: the AI helper starts while it
  listens, the rest one after the other (with or without a graphics card, the same analysis),
  notes in the same order, the progress bar only goes forward; voices not during the closer
  look and failed checks looked at again; a second Ollama isn't started; a man/woman tie
  numbered the same in runs with different hash seeds.
- `test_at_the_same_time.py`: subtitles fetched (next to the video, downloaded and kept,
  "none online" remembered, off) and started before listening; the whole-picture look done
  early gives the same scenes as done later, stops between batches, starts once heard and
  subtitles are in; "most of the picture model on the graphics card" (and not: none, a
  little, not knowing); scenes that couldn't be checked meanwhile are looked at again.
- `test_nudity_once.py`: the nudity looked at with the other scenes gives the same scenes
  and notes as looking later; it's in the first closer look (before the dialogue), not
  looked at twice, and still checked on its own without the picture AI.
- `test_cancel_at_once.py`: Cancel shows the start page before the work stops, late
  messages from cancelled work are dropped, new work waits for the old to stop, cancelled
  work never starts late, closing still stops a save, and a save cancelled partway leaves no
  copy behind.
- `test_counters.py`: "N of M" from the local AI's closer looks, dialogue reading and
  double-check, the cloud stills, scene checks and scene edges, and through a background job.
- `test_castle_s1e3.py`: older ages' muted lessons used for younger ages (not what they
  keep, filters still apply); the real Castle lessons for a teens run; lines split or heard a
  word differently match, a harmless piece doesn't.
- `test_neighbour_subtitles.py`: neighbouring episodes then seasons, nearest first, never 0;
  the notes; an episode's own other subtitles first, then one from each neighbour (a stand-in
  site), fetching stops once one lines up; a movie has no neighbours; videos tried before get
  one more go.
- `test_west_side_story.py`: other subtitles tried when the first don't line up (each
  movie of the name gets a turn, downloads stop once some do), the lines and note built in.
- `test_reports_nov3.py`: the 2026-11-03 reports (subtitles that stop halfway, shorter and
  split scene cuts, a kept kind joined to another, "dickens", the launcher after an update).
- `test_at_once.py`: several videos at once in real worker processes with a stand-in
  engine: two run together, a third waits, a failure is said plainly and a crash only
  loses its own video, "Stop after", Cancel.
- `test_low_memory.py`: ffmpeg waits for memory, the AI helper lets go of its models,
  running out said plainly (also from a worker that crashed), the launcher without
  `update.json`.
- `test_answers.py`: saved Claude/ChatGPT answers (the asking itself is faked), and that
  contact sheets come out byte-for-byte the same each run.
- `tests/support.py` also keeps a run from being lost (1.18.85, 2026-11-13, after two were):
  the collector is off and runs on the main thread after each test, because Tk objects of a
  closed window let go on a worker thread stop Python ("Tcl_AsyncDelete: async handler deleted
  by the wrong thread"); every `tkinter.messagebox` box is a quiet stand-in that answers
  no/OK and is listed in `support.BOXES_SHOWN`, so a box nobody expected can't hold the run
  until someone clicks (the freeze note's "send it in?" at the next start did); and
  `CLEANVIEW_ONLINE` is "1". Scratch scripts that open the real window for a screenshot must
  `import support` first too: one without it saved Dark into this PC's real settings.
- When fixing a bug, add a test that fails before the fix, and run the suite before every
  release.

## Pipeline (what `analyze()` does)

1. **Listen**: transcribe the dialogue channel (center channel on surround) to word timings
   (`st["asr"]`). Find words on the lists (`cvcore.find_language`).
2. **Subtitles**: use a matching `.srt` or embedded text track; otherwise download with
   `subliminal` (hearing-impaired first, title parsed from file/folder names by
   `guess_title()`), then re-time them to the heard words (`sync_cues`). Subtitles add names,
   missed words and sound descriptions.
3. **Sound**: audio tagger (CED mini, AudioSet labels) for gunfire, explosions, screams,
   blows, and, if "Turn down hard rock, metal and rap" is ticked, those music styles.
   `loud_music()` turns them into stretches with nobody talking (`st["quiet"]`), which
   `render()` plays at a quarter volume (`MUSIC_LEVEL`) with half-second fades. The tagger
   is unsure of music styles in a TV mix (a real rock song at the end of Castle S01E01
   scored 0.1-0.2), hence the low `ROCK_MIN`/`RAP_MIN` and needing 3+ windows to agree.
   Words heard while the tagger hardly hears speech are lyrics, not talking.
4. **Picture**: NudeNet twice a second, CLIP once a second for kissing, gore, fights, weapons,
   smoking, drinking, drugs, revealing clothes. Hits become scenes (several seconds of strong
   hits, dark frames ignored), then the local vision model double-checks each scene. With
   Claude/ChatGPT/Gemini it does that in the background while they read the dialogue
   (`closer_looks`, `in_background`/`wait_for`), so both AIs look but it doesn't take
   twice as long (the owner 2026-10-29; one after the other looked like the same slow step
   twice to the tester). The local text model isn't used then, so the two never share the GPU.
5. **Voices**: speaker separation and a man/woman/child guess for each line.
6. **Dialogue filters** (sexual references, sleeping around, same-sex relationships and
   flirting, crude humor, bullying, religious conversations, rude words...): read by the
   local text model, or by Claude/ChatGPT if chosen, plus a short list of hard-to-mistake
   phrases (`LINE_WORDS`) that works with no AI. A line is flagged only if the model quotes
   the words that fit. A new one needs: `LINE_KINDS`/`DEFAULTS`/`LINE_WORDS`/`LINE_LABEL`/
   `OPT_TEXT` (cleanview.py), `LINE_TYPES`/`LINE_NAMES` (cleanview_ai.py), `TYPE_TEXT`
   (cleanview_claude.py), and `FILTER_KEYS`/`PRESETS`/a tick box/`CHIP` (CleanView.pyw).
7. **Cloud picture review** (if Claude/ChatGPT and "look at the picture" are on): contact
   sheets of the whole video (a still every 2 s, 20 per sheet) find missed scenes; 6 sharper
   stills per found scene confirm, relabel or rule it out (violence levels below); scene
   edges are refined with 30-still "bounds" sheets and snapped to shot changes.
8. **Final review** (cloud only): Claude/ChatGPT sees every found scene, line and word plus the
   whole numbered dialogue, settings and past choices, and returns remove / "just the word" /
   not an issue / can't tell, plus missed lines and scenes (`apply_review`).
9. The user reviews everything in the UI (all ticked items are what will be changed), can
   chat to change things live, then `render()` cuts scenes and mutes with ffmpeg (GPU encoder
   when available), and writes `Clean/<name> (Clean).<ext>` and
   `Clean/Reports/<name> - CleanView report.txt` (times shown in original and clean-copy time).

## Filters and the user's standards

- Profiles under "Filtering for": Young kids / Kids / Teens / Adults. Each has a standard set of
  ticks (`PRESETS` in `CleanView.pyw`), remembers her own changes, and learns separately
  (e.g. bullying filtered for kids, not for herself).
- Language groups: swearing, slurs (1.18.150), mild, God's name, minced oaths, same-sex
  words, rude words kids copy (stupid, dumb, idiot, shut up, "that sucks"...). "screw you" and "crap" count as
  language. "Suck" meaning "is bad" counts wherever it's said (`cvcore.suck_swear`,
  the owner 2026-10-29); sucking something (a lollipop, a thumb, "suck it up") doesn't.
- "Jesus" and "Christ" said with reverence aren't muted as swears ("the love of Christ",
  "Jesus told us", "the gospel of Jesus Christ"); oaths still are ("Jesus!", "Christ, that
  hurt", "oh my Jesus"): `cvcore.reverent` (the owner, from the tester's report on At Every Turn;
  the same rule in CleanListen 1.10.0).
- "What the" / "who the" / "what in the" just before a muted word is muted with it
  ("what the hell" goes whole; `cvcore.with_lead_in`), since it says what the word was.
- Her own words and phrases (start page box, one per line, every age; `opts["mywords"]`,
  read by `my_words()`): whole words and whole phrases, always muted, category "mine";
  passed as `mine` to `cvcore.find_language`/`listed_word` everywhere the lists are used
  (listening, subtitles, flagged-line masking, `apply_review`, the clean copy's subtitles).
- Slang that's only slang in a phrase ("grow some stones", "has the balls to") is matched
  as phrases (`cvcore.BODY_SLANG`), never the plain word. A listed word that's innocent next
  to a certain word ("pussy cat", "Moby Dick", "summa cum laude") is guarded with
  `INNOCENT_NEXT`/`INNOCENT_PREV`. Abbreviations that are also real words only count written
  as abbreviations (`ABBREVIATIONS`: "SOB"/"S.O.B." yes, a crying "sob" no). When adding a
  word, add its everyday uses to the tests too.
- Violence follows **VidAngel's levels**: Violence (non-graphic fighting, including cartoon
  slapstick); Graphic (blood and wounds, crime-scene bodies with blood); Gore (insides on the
  outside); Disturbing (violence outside combat: torture, execution, cruelty to the helpless).
  Crime scenes are Graphic, not Gore. Blood and injuries from an accident (a car crash, a
  fall) are Disturbing, never Violence or Graphic (the owner 2026-10-30, The Blind Side). A
  killing that happens off screen but is clearly heard (Bambi's mother) is Violence.
- Sex drugs are sexual references (the owner, 2026-11-04): Viagra, Cialis, "the little blue
  pill", erectile dysfunction, aphrodisiacs ("Spanish fly"), drugging someone for sex. In the
  word list (`LINE_WORDS["sexref"]`, only hard-to-mistake names) and in both readers'
  descriptions (`cleanview_claude.TYPE_TEXT`, `cleanview_ai.LINE_TYPES`).
- Nudity (actually shown) is separate from Implied nudity (sheets, towels, bare backs).
- Kissing: man & woman and same-sex, each keep / cut passionate / cut all.
- When one word is the only problem in a line, mute just the word, not the whole line. But
  jokes or innuendo mean the whole line goes.
- Holidays and birthdays: one "Holidays" tick box (option `holidays`, the owner 2026-10-29)
  for Christmas, Halloween, Valentine's Day, Easter and St. Patrick's Day: `full_opts()`
  turns on each of `cleanview.HOLIDAYS`, which stay separate kinds inside (labels, AI
  definitions, picture categories). Old saved per-holiday ticks become the one box
  (`one_holidays_box` in CleanView.pyw). Thanksgiving is fine. Candles on a birthday cake
  are their own box. Ticked for Young kids and Kids, not Teens or Adults.
  For birthdays only the candles count (the owner, 2026-10-29: parties, cake and "happy
  birthday" are fine), so it's just the candle lines, not whole conversations. The "Magic"
  section ("Magic and monsters") works the same way: Dark magic (witchcraft, wizards and
  witches doing magic, curses, the occult, seances, fortune telling; wizards are dark magic,
  the owner 2026-10-29), Magic (spells, wands, potions, fairies; not stage tricks) and
  Vampires and werewolves (`vampires`; not vampire bats or ordinary wolves), `MAGIC` in
  cleanview.py and CleanView.pyw, also ticked for Young kids and Kids only.
  Each is both a dialogue filter (whole conversations, whole lines) and a picture category
  (CLIP descriptions + local vision check in cleanview_ai.py, `PIC_KINDS`/`PIC_TEXT`/
  `PIC_LABEL` for Claude's picture review). A picture category needs `CLIP_CATS`, `THRESH`,
  `MIN_FRAMES` and `LOOK` (cleanview_ai.py), `CAT_LABEL` and the list in `needs()`
  (cleanview.py); old saved picture scans without it are redone once when it's ticked.
- Religious conversations (off for every age unless ticked): any talk about God, faith,
  prayer, church, the Bible or any religion, including sincere prayer; whole conversations
  (`fill_conversations` joins lines found close together) and always whole lines
  (`WHOLE_LINE_TYPES`). God's name said as a swear stays the separate "deity" word group.
- Disrespect (`disrespect`, the owner 2026-10-30): kids being bratty, talking back to, mocking
  or disobeying their parents and other grown-ups. A dialogue filter (whole lines, not
  whole conversations), ticked for Young kids, Kids and Teens. It's still flagged when the
  child learns their lesson later, but Claude/ChatGPT/Gemini say so in the line's "why"
  and the review's summary (or that they got away with it): `TYPE_TEXT` and `review()`.
- An AI may only mute a single word on its own if it is on the list of a word group that's
  ticked (`cvcore.listed_word(cats=)`, `_words_listed(groups=)`; 13 Going on 30 had
  "butts" muted with rude words off);
  otherwise it is offered unticked. Speech recognition mishears character names ("Grafi" for
  Gruffi) and those must never be muted.
- Slurs (`cvcore.NEVER_FINE`: "retarded" and its forms, racial slurs) are never "fine
  here": an AI's "not an issue" on one is ignored (`apply_review`), and it's never
  learned or shared as fine. The review is also told where each word came from ("heard
  in the sound" is really said, even when the subtitles leave it out). From Radio, where
  Claude unticked "severely retarded" and swears missing from the subtitles.
- A word said twice with only one heard is muted twice: each heard word stands for one
  subtitle word (`already_muted(used=)`, `after_same_word`), from "Bitty bitch!" twice and
  repeated song lines.
- A swear heard in the sound where the subtitles have a different word that sounds alike
  ("bitch"/Finch, Mitch; "fucking"/"bugging out"; Person of Interest, G.I. Joe) is offered
  unticked, with "Maybe misheard: the subtitles have ..." (`sounds_alike`). A mild word or
  minced oath written with a capital mid-sentence in the subtitles is a name or a title and
  isn't muted ("Cynthia Dern" 12 times in Castle: `name_in_subtitles`), except "Hell", which is
  still the word in a title ("Hell Hath No Fury": she ticks it, `SAID_IN_TITLES`).
  A bare "God!", "God." on its own or "God," starting a sentence is an oath (`bare_god`)
  unless a prayer follows ("God, please help us").
- Sound alone isn't enough for a scene: one built only from screams, shouts or crashes is
  offered unticked (`SOFT_VIOLENCE_SOUNDS`; 17 such in Toy Story 4); gunfire, explosions,
  blows or subtitles that describe violence still cut. A "Sex scene" from explicit talk
  alone is offered unticked too (`TALK_ONLY`: the lines are muted on their own; a coroner's
  findings in Castle), and needs two different explicit words (`sex_score`: "thrust" said
  over and over in Chicken Run's flying talk).
- Subtitles that leave out a minute or more of talking (only "CD1" of a two-part
  download: Julie & Julia's stopped at 0:59 of 2 hours) are filled in from what was heard
  (`cleanview_ai.dialogue_lines`, `SUBTITLE_GAP`; lines marked `heard`), with a note in the
  review. Before, nothing said after that was read, and the chat couldn't see it.
- Scene cuts are as short as the trouble (the owner 2026-11-03: "a shorter cut for all found
  scenes in general... that way you can tell more what is happening"; a 6½-minute cut of
  The Little Mermaid's ending). The bounds sheet now asks for the parts where the trouble
  is on screen (`scene_bounds` returns parts) and `refine_bounds` can shrink a cut or split
  it in pieces (the phone ringing and the cat after Julie & Julia's sex scene stay in). A
  fight runs from the first blow to the last, with a wider edge (`FIGHT_KINDS`), and a cut
  of 20 s or less (`SHORT_SCENE`) is only ever made longer, since a brief hit can fall
  between stills.
- "You usually keep these" only keeps a scene when she usually keeps every kind in it (a
  drinking scene joined to a sex scene left the sex scene in; `learn.apply`).
- Picture rules (`PIC_RULES`, local `LOOK`): cooking isn't violence (boiling lobsters, a
  small kitchen cut), nor is a comic fake injury in a parody; someone alone in a bath with
  only their shoulders showing, or a postcard of a couple's shoulders, isn't implied
  nudity; a mermaid's seashell top or a cartoon's swimwear isn't immodest (drawn
  characters are judged more lightly). "dickens" said as an oath is a minced oath ("how
  the dickens", "scared the dickens out of", "hurts like the dickens"), never Charles
  Dickens. From the CleanRead reports, the same in every app: "Camp Dick" (a WWI army
  camp), "a tiny prick of black", "a strip of sod", "God knows best" and "Lord, help me to
  trust" (a prayer) aren't swears (`INNOCENT_PREV`, `KNOWS_NOT_OATH`, `HELP_NOT_OATH`).
  Prayers the owner kept in Wings of a Dream (2026-11-04) aren't oaths either (`prayer()`):
  "Oh God. Help me know what to do", "Please, please, dear Jesus", "Had I let Jesus
  illuminate my path", "that I call You my God" / "You are my God", "Please, dear God".
  "Oh Lord Jesus." she left marked, and "Oh God, help me, I'm going to be sick" or "Look at
  you! My God" are still oaths.
- Long prompts go to the Claude CLI through stdin (`LONG_ARGS`): Windows refused the final
  review's command line ("WinError 206", Clue). With no AI reading the dialogue, the review
  says plainly that the dialogue choices were only checked against a short list (Enchanted).
- No captions on clean copies (the subtitle track is included but not default; no sidecar
  .srt).
- She always reviews before anything is cut, and her own ticks are never undone by an AI.

## Known weak spots / ideas worth improving

These are where results have been wrong in real use. Improvements here matter most.

1. **Scene edges.** Cuts often start late or end a few seconds early (e.g. a fight's last
   blow survives). Current fix: bounds sheets + snapping to shot changes. Could use better
   shot/scene segmentation, audio cues, or padding by scene type.
2. **Picture-only scenes when there is no Claude/ChatGPT.** The local CLIP + NudeNet + qwen3-vl
   path misses or over-flags a lot (e.g. implied vs actual nudity, crime scenes as gore,
   cartoon fights). The cloud picture review is much better. Better local models or smarter
   thresholds would help users without Claude. Since 1.18.106 a check taught from Claude's
   past judgments (`picture_taught.json`) finds many more fights, bloody scenes and bed
   scenes; teach it again as more reports with Claude's picture review come in.
3. **Run-to-run consistency.** The cloud model isn't deterministic, so the same episode gave
   different cut lists each run. Since 1.11.6 every one-off question to Claude/ChatGPT is
   saved in `APP_DATA\answers` (keyed by provider, model, prompt, input, schema and the
   pictures' bytes; newest 3,000 kept), so the same question gets the same answer. Chats are
   never reused, and "Review everything again" asks afresh (`fresh=True`). Anything that
   changes the question (her past choices, settings, different local finds) still asks again.
4. **Subtitles.** Downloads depend on `subliminal` and on parsing show/season/episode from file
   names. Windows Smart App Control blocked chardet's compiled (`__mypyc`) parts; the app now
   switches chardet/charset-normalizer to their pure-Python wheels (`subtitle_finder_loads`).
   Watch for other blocked compiled packages.
5. **Size of the code.** `cleanview.py` and `CleanView.pyw` are large single files with lots of
   shared mutable dict state (`st`). Refactoring is welcome but the update rules above apply
   (flat file names, add new files to `version.json`).
6. **Tests.** `tests/` covers learning, `apply_review` hints, the local "unclear" check,
   scene merging, the main UI fixes, word lists, mute timing and `render` on tiny videos,
   and saved answers. Still missing: `word_mute`, `sync_cues`, the picture scans, and
   `guess_title` on real file names. Earlier testing also used fake `claude`/`codex`
   scripts on PATH that return canned JSON.
7. **Speed.** A 22-minute episode takes a long time with every check on (speech, picture,
   voices, local AI, then cloud picture review of ~700 stills). Batching, skipping work that
   isn't needed for the chosen filters, and reusing results between runs could help.
8. **CleanListen parity.** Features added here (age profiles, rude words, word-only mutes,
   live chat edits, exports) are wanted in CleanListen too.

## Words and filters in every app (the owner's rule, 2026-10-28)

Every change to words, phrases, guards or filters goes into all three apps: CleanView
(this repo, `cvcore.py` + `web/words.js`), CleanListen and CleanRead (both in
`BookWorm824/cleanlisten`, on this PC at `Downloads\cleanlisten`; CleanRead uses
CleanListen's lists through `import cleanlisten`, but some things are off for it, e.g. the
"what the" lead-in, so check it too). Make the change here, then pass it to the CleanListen
session (or do it there) with the exact patterns, guards and everyday uses to test.
`tests/test_cleanlisten_words.py` runs every quoted phrase in both repos' tests through both
word finders and fails on any difference that isn't listed as on purpose (`SLANG_WORDS`,
`CL_ONLY_SEXUAL`, `CV_ONLY`) or as waiting for CleanListen (`WAITING_ON_CLEANLISTEN`; it
fails again when one is fixed there, so the list stays true). New filter tick boxes count
too: a filter added here is wanted in CleanListen and CleanRead.

## Two computers: the work diary

Two computers work on the Clean apps (2026-12-21, the owner). What each one changes is written in
the diary, a Google Drive folder "Clean apps diary" (on the first PC: `G:\My Drive\Cleaning
up\Clean apps diary`; on another, wherever the shared folder's shortcut syncs). Its
`HOW THIS WORKS.txt` has the details. In short:

- **Before starting work**: `python diary.py new play` (only what's new since this chat last
  read it on this computer; not the whole diary).
- **After every change** (a fix built, a release, words sent on, work left half-done):
  `python diary.py add play "what, which files, version, released or not"`.
- **Before releasing**: read new entries again and `git pull`: the other computer may have
  released first. Two computers must never release the same version number.
- No names, emails, keys or spelled-out swears in entries.

## Releasing

1. Make the change, run the tests, bump `version` in `version.json` (and add any new file to
   `"files"`).
2. Seal it, last, once everything else is staged: `python tools/sign_release.py` (it checks
   itself; the key is read from the owner's "App update keys" folder). Without the seal every
   copy from 1.18.147 on refuses the update.
3. Commit as `BookWorm824 <166928895+BookWorm824@users.noreply.github.com>` and push to `main`. Installed copies
   pick it up within a few minutes (the raw GitHub CDN can lag ~5 minutes; until version.json
   and version.sig both arrive, copies wait and try again). Then
   `python tools/sign_release.py check origin/main`.
4. Tell the owner in one or two plain sentences what changed and to press F5 / "Update now".
5. The installer zip is only rebuilt for new installs (e.g. for her sister).
6. No one's name or email goes in the files: the code is public (installed copies update from
   it). Write "the owner" and "the tester"; commits use the GitHub no-reply address above
   (1.18.146, 2026-11-19; the owner: "check and delete our name to owner test and change the
   git hub": 161 first names, 82 of the tester's and the owner's email were in 75 files).
