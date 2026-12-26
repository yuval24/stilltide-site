"""English content for getstilltide.com. See scripts/build.py for how this is used.

Translators: copy this file to es.py, pt.py, fr.py or he.py, translate the values, keep the keys.
"title", "description", "alt", "aria" and everything in "strings" are plain text; other values may be HTML.
"""

LANG = {
    "name": "English",       # the language's own name, shown in the language menu
    "lang": "en",            # html lang attribute, for example "pt-BR"
    "hreflang": "en",        # normally the bare language: "es", "pt", "fr", "he"
    "og_locale": "en_US",
    "dir": "ltr",            # "rtl" for Hebrew
}

# Shared by all pages
UI = {
    "skip": "Skip to content",
    "nav_main": "Main",
    "nav_footer": "Footer",
    "language": "Language",
    "home": "Home",
    "how": "How it works",
    "guides": "Guides",
    "questions": "Questions",
    "test": "Attention test",
    "about": "About",
    "support": "Support",
    "privacy": "Privacy",            # other languages: add "(in English)"
    "terms": "Terms of Service",     # other languages: add "(in English)"
    "get_app": "Get the app",
    "get_store": "Get it on the App Store",
    "get_store_long": "Get Stilltide on the App Store",
    # Empty in English only. Every other language must say here that the app itself is in English.
    "app_language_note": "",
    "keep_reading": "Keep reading",
    "updated": "Updated {date}.",
    "og_image_alt": "Stilltide, with its wave logo and a phone showing the app",
}

PAGES = {}

PAGES["home"] = {
    "title": "Stilltide: Stop Doomscrolling and Rebuild Your Focus",
    "description": "A free iPhone app that measures your attention in 4 minutes, sets a short-video budget that steps down each week and trains your focus. No account, no ads.",
    "og_title": "Stilltide: less scrolling, deeper focus",
    "app_description": "A free iPhone app that measures your attention, sets a short-video budget that steps down each week and trains your focus with short reps.",
    "date": "2026-12-25",
    "h1": "Your feed is loud. Let it settle.",
    "lede": "Stilltide is a free iPhone app that helps you stop doomscrolling. It measures your attention in four minutes, sets a daily short-video budget that gets a little smaller each week, and trains your focus back with short, calm reps.",
    "hero_test_link": "Try the one-minute attention test",
    "hero_meta": "Free for iPhone. No account, no ads.",
    "hero_alt": "Stilltide's Proof screen with example data: attention level rising from 54 to 71 over five weeks while short video falls from 85 to 44 minutes a day",
    "hero_caption": "Example data. The video line arrives with Screen Time, in an update.",
    "how_h": "Four steps, one week at a time",
    "how_intro": "No cold turkey and no guilt. You start from where you are and go down one step at a time.",
    "steps": [
        {
            "title": "Find your starting point",
            "text": "A four-minute test in three short parts: sustained focus, impulse control and reading. You get an attention score to beat. It's a self-tracking estimate, not a medical test. <a href=\"{{url:test}}\">Try a one-minute version in your browser</a>.",
            "alt": "The attention test: tap the circle for every number except 3",
        },
        {
            "title": "Get a budget that steps down",
            "text": "Tell Stilltide roughly how much short video you watch a day. It builds an eight-week plan that trims a little each week. Until app blocking arrives, the budget is a target you keep yourself.",
            "alt": "The step-down plan, from 75 down to 10 minutes a day over 8 weeks",
        },
        {
            "title": "Train in short reps",
            "text": "Read, study or work for two minutes, then three, then up to fifteen. Leaving the app counts as a switch, so your progress stays honest. Finish a rep cleanly and the next one gets a little longer.",
            "alt": "A 6-minute focus rep timer",
        },
        {
            "title": "Retest every week",
            "text": "Take the test again each week and watch the line move. See where you grew: focus, impulse control or reading.",
            "alt": "The proof chart: attention score rising from 54 to 71 over five weeks",
        },
    ],
    "stair_h": "From 75 minutes to 10, without the crash",
    "stair_text": "Quitting all at once can be hard to keep up. Stilltide lowers your daily short-video budget a step each week, so the change feels small every time and adds up over two months.",
    "stair_aria": "Example plan: 75, 60, 50, 35, 25, 20, 15 and 10 minutes a day over eight weeks",
    "stair_first": "Week 1",
    "stair_unit": "Minutes a day (example)",
    "stair_last": "Week 8",
    "private_h": "Private by design",
    "private": [
        {"title": "No account", "text": "Open the app and start. There's nothing to sign up for."},
        {"title": "No ads, no tracking", "text": "No analytics or advertising code inside the app."},
        {"title": "Stays on your iPhone", "text": "Your scores and plan never leave your phone. <a href=\"{{url:privacy}}\">Read the privacy policy</a>."},
    ],
    "faq": [
        {"q": "Is Stilltide free?", "a": "Yes. Stilltide is free to download and use, with no ads."},
        {"q": "Can it block Instagram, TikTok or YouTube?", "a": "Not yet. Blocking apps uses Apple's Screen Time and is coming in an update. On iPhone, Screen Time works on whole apps, so Stilltide will be able to pause an app when your daily budget runs out, but not only the Reels or Shorts inside it."},
        {"q": "Is the attention score a medical test?", "a": "No. It's an estimate for tracking your own progress over time. It doesn't diagnose anything."},
        {"q": "Which phones does it run on?", "a": "iPhone with iOS 16 or later."},
        {"q": "How do I get help?", "a": "Visit the <a href=\"{{url:support}}\">support page</a>."},
    ],
    "still_h": "Let the water settle.",
    "still_text": "Notice how still it got while you were reading? That's the idea.",
}

PAGES["test"] = {
    "slug": "attention-test",
    "title": "Free Attention Test: 1 Minute, No Sign-Up | Stilltide",
    "description": "Take a free attention test in your browser. Two short tasks, about one minute, no sign-up. Your result stays on your device. For self-tracking, not a medical test.",
    "date": "2026-12-25",
    "h1": "Free one-minute attention test",
    "lede": "Two short tasks: one for staying focused, one for ignoring distractions. No sign-up, and your result stays in this browser tab.",
    # The test itself, in the order people see it
    "stage": {
        "aria": "Attention test",
        "noscript": "The test needs JavaScript. Turn it on in your browser and reload the page.",
        "part1": "Part 1 of 2",
        "numbers_h": "Tap for every number except <em>3</em>",
        "numbers_text": "Numbers appear one at a time, about one a second. Tap the circle for each one. When you see a 3, do nothing.",
        "numbers_keys": "On a keyboard, press Space.",
        "practise": "Do a practice round",
        "skip_practice": "Skip the practice",
        "ready_h": "That was the practice",
        "go": "Start the test",
        "practise_again": "Another practice round",
        "numbers_ask": "Tap for every number except <em>3</em>",
        "circle_aria": "Tap for every number except 3",
        "pause": "Pause",
        "part2": "Part 2 of 2",
        "arrows_h": "Follow the middle arrow",
        "arrows_text": "You'll see five arrows in a row. Choose the side the middle one points to and ignore the other four.",
        "example_aria": "Example: the middle arrow points left, the other four point right",
        "example_text": "In this example, the answer is left.",
        "arrows_keys": "On a keyboard, press the left or right arrow key.",
        "arrows_ask": "Which way does the middle arrow point?",
        "left": "Left",
        "right": "Right",
        "paused_h": "Paused",
        "paused_text": "Take your time. When you continue, you'll pick up at the same point.",
        "resume": "Continue",
        "stop": "Stop the test",
        "invalid_h": "No score this time",
        "invalid_text": "There were too few answers to work out a fair score. Try again when you have a quiet minute.",
        "result_label": "Your estimate",
        "result_outof": "out of 100",
        "focus": "Staying focused",
        "impulse": "Ignoring distractions",
        "result_text": "This is a short version, so treat the number as a rough estimate for your own tracking. It isn't a medical test, and it can't be compared with the four-minute score in the Stilltide app.",
        "retry": "Try again",
        "share": "Share this test",
        "share_score": "Include my score",
        "copy_aria": "Text to copy",
    },
    # Text the test fills in while it runs
    "strings": {
        "count": "{n} of {total}",
        "practice": "Practice",
        "hint_no_go": "That was a 3. Let it pass.",
        "hint_missed": "Tap for that one.",
        "hint_right": "Correct.",
        "hint_wrong": "Look only at the middle arrow.",
        "hint_slow": "Too slow. Answer as soon as you see it.",
        "ready_good": "You've got it. The real one lasts about 35 seconds.",
        "ready_no_go": "You tapped on the 3. That's the one to let pass. The real one lasts about 35 seconds.",
        "ready_missed": "You missed a number or two. Tap for each one, even if you're not sure. The real one lasts about 35 seconds.",
        "ready_arrows": "The real one has 12 rows and takes about 15 seconds. Only the middle arrow counts.",
        "focus_note": "Taps on a 3: {slips} of {no_go}. Other numbers tapped: {hits} of {go}.",
        "impulse_note": "Correct: {correct} of {total}.",
        "said_paused": "Test paused.",
        "share_title": "Free one-minute attention test",
        "share_text": "A free one-minute attention test you can take in your browser.",
        "share_text_score": "I got {score} out of 100 on this one-minute attention test. It's a rough estimate, not a medical test.",
        "copied": "Copied. Paste it wherever you like.",
        "copy_failed": "Copy this text to share the test.",
    },
    "body": """
<h2>What does the test measure?</h2>
<p>The two tasks are short versions of tasks used in attention research, and they're the first two parts of the test in the Stilltide app.</p>
<ul>
<li><strong>Staying focused.</strong> Tapping for almost every number quickly becomes automatic. Holding back on the 3 takes attention, which is why it's easy to slip.</li>
<li><strong>Ignoring distractions.</strong> The outer arrows sometimes point the wrong way. You have to answer the middle one without following the rest.</li>
</ul>

<h2>How is the score worked out?</h2>
<p>Each part gets a score from 0 to 100, using the same formulas as the app:</p>
<ul>
<li><strong>Staying focused:</strong> half of the score is for not tapping on a 3, 35% is for tapping the other numbers, and 15% is for speed.</li>
<li><strong>Ignoring distractions:</strong> 45% is for correct answers overall, 35% is for the rows where the arrows disagree, and 20% is for speed.</li>
</ul>
<p>Your estimate combines the two, with a little more weight on the first (four parts to three). The app also has a reading part, takes four minutes and uses more trials, so its score is a different number.</p>

<h2>What is a good score?</h2>
<p>We don't know what's typical, and we won't invent an average. We don't collect results, so there's nothing to compare yours with. The useful comparison is with yourself: same device, about the same time of day, once a week. One result can jump around because of sleep, noise or a stray notification.</p>

<h2>Can it tell me if I have ADHD?</h2>
<p>No. This isn't a medical or psychological test, and no result here means that something is or isn't wrong. If trouble focusing affects your work, studies or relationships, speak to a doctor.</p>

<h2>What happens to my result?</h2>
<p>Nothing leaves your device. The test runs in your browser, and your taps and score aren't sent to us or saved. They're gone when you close or reload the page. If you use the share button, you choose who gets the link, and your score is only added if you tick the box. More in the <a href="{{url:privacy}}">privacy policy</a>.</p>

<h2>Is it accessible?</h2>
<p>You can take it with touch, a mouse or a keyboard, and pause at any point. It's a visual test with a time limit, so it doesn't work well with a screen reader.</p>

<h2>Track it for longer</h2>
<p>Stilltide is a free iPhone app with the full four-minute test. It keeps your weekly results on your phone, builds a plan to step down your short-video time and trains your focus with short reps.</p>
{{store_button}}
""",
}

PAGES["about"] = {
    "slug": "about",
    "title": "About Stilltide and the Company Behind It",
    "description": "Stilltide is a free iPhone app published by Shakamize LTD, Israel. What it does, what it doesn't do, how the attention score works and how to reach us.",
    "date": "2026-12-25",
    "h1": "About Stilltide",
    "sub": "Published by Shakamize LTD, Israel.",
    "body": """
<p>Stilltide is an iPhone app for people who want to spend less time on short videos and get their focus back. It measures your attention, lowers your short-video budget a step each week over eight weeks, and trains your focus with short timed reps.</p>

<h2>What it isn't</h2>
<ul>
<li><strong>Not a medical product.</strong> Stilltide doesn't diagnose or treat anything, and nothing in the app or on this site is medical advice. If you're worried about your attention or mood, talk to a doctor.</li>
<li><strong>Not an app blocker yet.</strong> Pausing apps through Apple's Screen Time is planned for an update. Until then, the weekly budget is a target you keep yourself.</li>
<li><strong>Not a promise.</strong> Everyone's attention is different. We can show you your own numbers, but we can't tell you how much they'll change.</li>
</ul>

<h2>How the attention score works</h2>
<p>The test in the app takes about four minutes and has three parts:</p>
<ul>
<li><strong>Sustained focus, 40% of the score.</strong> Tap for every number except 3.</li>
<li><strong>Impulse control, 30%.</strong> Choose the direction of the middle arrow and ignore the others.</li>
<li><strong>Reading, 30%.</strong> Read a short story at your own pace, then answer three questions about it.</li>
</ul>
<p>The result is a number from 0 to 100. It's an estimate for comparing yourself with yourself, week by week. It isn't a ranking against other people. You can <a href="{{url:test}}">try a one-minute version</a> in your browser.</p>

<h2>How it's funded</h2>
<p>Stilltide is currently free. There's nothing to buy in the app, it shows no ads, and we don't collect your data, so there is none to sell. If we ever add paid features, you'll see the price and terms in the app before you pay.</p>

<h2>How we write our guides</h2>
<p>We link to the source when we quote research, and we say so when the evidence is unclear. If you find a mistake, tell us and we'll check it.</p>

<h2>Contact</h2>
<p>Write to {{email}}, or see the <a href="{{url:support}}">support page</a> for common questions.</p>
<p>Your privacy and our terms: <a href="{{url:privacy}}">Privacy Policy</a> and <a href="{{url:terms}}">Terms of Service</a>.</p>
""",
}

PAGES["doomscrolling"] = {
    "slug": "how-to-stop-doomscrolling",
    "title": 'How to Stop Doomscrolling: 7 Changes That Help | Stilltide',
    "description": 'How to stop doomscrolling without quitting your phone: find your trigger times, add friction, set a limit that steps down, and give the urge somewhere to go.',
    "h1": 'How to stop doomscrolling',
    "sub": 'Seven changes that make the feed easier to put down, starting tonight.',
    "published": "2026-12-25",
    "date": "2026-12-25",
    "date_text": "December 25, 2026",
    "body": """
<p>Doomscrolling is scrolling a feed long after you stopped enjoying it. A feed has no last page, so nothing tells you to stop. That makes it a design problem as much as a willpower problem, and the fix is to put the stopping points back in.</p>
<p class="note">The short version: find out when you scroll, make the app slower to open at those times, lower your daily limit a little each week, and decide in advance what you'll do instead.</p>

<h2>1. Look at your real number</h2>
<p>On iPhone, open Settings, then Screen Time, and look at your activity for the week. Note two things: which app takes the most time, and which hours it happens in. Most people find one or two danger zones, such as in bed or right after work. You only need to fix those.</p>

<h2>2. Turn off the invitations</h2>
<p>Many sessions start with a notification, not a decision. In Settings, then Notifications, turn off alerts for every feed app. Keep messages from real people.</p>

<h2>3. Add a few seconds of friction</h2>
<p>Automatic habits depend on speed. Move feed apps off your home screen, log out after each session, or delete the app and use the website. You can still get in. You just have to mean it.</p>

<h2>4. Keep the phone out of bed</h2>
<p>Charge it across the room and use a separate alarm clock. If your worst hour is the last one of the day, this one change may do more than all the others.</p>

<h2>5. Step down instead of quitting</h2>
<p>If you scroll for 75 minutes a day, a limit of zero is easy to break and easy to abandon. Try 60 this week and 50 the next. Small cuts feel manageable, and they add up over two months. Our guide to <a href="{{url:reels}}">cutting down Reels and Shorts</a> has a full eight-week example.</p>

<h2>6. Choose the replacement first</h2>
<p>The urge to scroll usually arrives when you're bored, tired or avoiding something. Pick one easy thing for each: a book by the bed, a short walk, two minutes on the task you're putting off. Decide now, because you won't decide well in the moment.</p>

<h2>7. Plan for the bad day</h2>
<p>You'll have an evening where the limit goes out of the window. One bad day doesn't undo a good week. Go back to the same limit tomorrow, and don't cut it further as a punishment.</p>

<h2>How long does it take?</h2>
<p>It varies a lot from person to person, so be wary of anyone who promises a number of days. Track your weekly average instead. If it's lower than last month, it's working.</p>

<h2>How Stilltide helps</h2>
<p>Stilltide is a free iPhone app built around steps 5 and 6. It builds an eight-week plan that lowers your short-video budget a little each week and gives you short focus reps to do instead. App blocking through Apple's Screen Time is coming in an update; until then, the budget is a target you keep yourself.</p>
{{store_button}}

<h2>When it's more than a habit</h2>
<p>If scrolling is tied to anxiety, low mood or poor sleep that won't lift, talk to a doctor or another qualified professional. An app isn't a substitute for that.</p>
""",
}

PAGES["reels"] = {
    "slug": "how-to-stop-watching-reels-and-shorts",
    "title": 'How to Stop Watching Reels and Shorts on iPhone | Stilltide',
    "description": 'Can you block Reels, Shorts or TikTok on iPhone? What Screen Time can and can’t do, how to set a daily limit, and an eight-week plan to cut down.',
    "h1": 'How to stop watching Reels and Shorts on iPhone',
    "sub": 'The settings that help, what they can’t do, and a week-by-week way to cut down.',
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "December 26, 2026",
    "body": """
<p>Short videos are hard to stop because each one is over before you've decided whether to watch it, and the next has already started. Here's what your iPhone can do about it, what it can't, and how to cut down without going cold turkey.</p>

<h2>Can you block only Reels or Shorts?</h2>
<p>Not with Apple's own tools. Screen Time works on whole apps, so it can limit Instagram or YouTube but not the Reels or Shorts inside them.</p>
<p>YouTube now has its own setting. In the app, tap <strong>You</strong>, <strong>Settings</strong>, <strong>Time management</strong>, then <strong>Shorts feed limit</strong>, and <a href="https://support.google.com/youtube/answer/16671528?hl=en">choose zero</a>. You can still dismiss it, and single Shorts may still appear. Here is <a href="{{url:turn-off-shorts}}">how to turn off YouTube Shorts</a> in full. Instagram has no such switch, but you can <a href="{{url:block-reels}}">hide most Reels</a>.</p>
<p>For everything else, there are three practical options:</p>
<ul>
<li><strong>Limit the whole app.</strong> Simplest, and it works well if short video is most of what you do there.</li>
<li><strong>Delete the app and use the website.</strong> You keep messages and search, and the slower experience takes away a lot of the pull.</li>
<li><strong>Split the jobs.</strong> Watch long videos on a computer or TV, and keep YouTube off your phone.</li>
</ul>

<h2>How to set a daily limit on iPhone</h2>
<h3>On iOS 27</h3>
<ol>
<li>Open <strong>Settings</strong>, tap <strong>Screen Time</strong>, then <strong>Time Allowances</strong>.</li>
<li>Tap a category, such as Social Media, and <a href="https://support.apple.com/guide/iphone/iphb0c7313c9/27/ios/27">set the time for each day</a>. The limit covers every app in that category.</li>
<li>Go back to Screen Time, open <strong>Passcode &amp; Management</strong> and lock your settings with a passcode. Some people ask a partner or friend to choose it.</li>
</ol>
<h3>On iOS 26 and earlier</h3>
<ol>
<li>Open <strong>Settings</strong> and tap <strong>Screen Time</strong>. Turn on App &amp; Website Activity if it's off.</li>
<li>Tap <strong>App Limits</strong>, then <strong>Add Limit</strong>.</li>
<li>Choose the apps, such as TikTok, Instagram and YouTube, and tap <strong>Next</strong>.</li>
<li>Set the time and tap <strong>Add</strong>.</li>
<li>Go back and set a <strong>Screen Time passcode</strong>. Without one, you can tap past the limit. Some people ask a partner or friend to choose it.</li>
</ol>

<h2>Lower the limit a step each week</h2>
<p>Start from what you really watch now, not from what you'd like to watch. This example starts at 75 minutes a day. Stilltide steps its plans down in the same way, from a starting budget of 30, 45, 60 or 90 minutes:</p>
<table><thead><tr><th scope="col">Week</th><th scope="col">Minutes a day</th></tr></thead><tbody><tr><td>1</td><td>75</td></tr><tr><td>2</td><td>60</td></tr><tr><td>3</td><td>50</td></tr><tr><td>4</td><td>35</td></tr><tr><td>5</td><td>25</td></tr><tr><td>6</td><td>20</td></tr><tr><td>7</td><td>15</td></tr><tr><td>8</td><td>10</td></tr></tbody></table>
<p>If a week is too hard, repeat it. The direction matters more than the speed.</p>

<h2>Make the first video less likely</h2>
<ul>
<li>Turn off notifications from every short-video app.</li>
<li>Move the apps off your home screen, so opening one takes a search.</li>
<li>Don't open them in bed or in the bathroom. Those sessions are easy to lose track of.</li>
<li>Clear your watch history now and then, so the feed knows less about what hooks you.</li>
</ul>

<h2>How Stilltide helps</h2>
<p>Stilltide is a free iPhone app that builds the step-down plan for you, tests your attention every week and gives you short focus reps to replace the scrolling. It can't block apps yet: that uses Apple's Screen Time and is coming in an update. When it does, it will pause whole apps, for the same reason as above.</p>
{{store_button}}
""",
}

PAGES["attention"] = {
    "slug": "how-to-increase-attention-span",
    "title": 'How to Increase Your Attention Span: A Simple Plan | Stilltide',
    "description": 'How to increase your attention span: what research says about short video and focus, and a practical plan of short, growing focus sessions you can start today.',
    "h1": 'How to increase your attention span',
    "sub": 'What the research does and doesn’t show, and a simple training plan.',
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "December 26, 2026",
    "body": """
<p>If a page of a book feels longer than it used to, you're not alone. The useful part is that how long you stay with one thing is partly a habit, and you can practise it.</p>

<h2>Does short video hurt your attention?</h2>
<p>There is a link, but the cause isn't settled. A <a href="https://pubmed.ncbi.nlm.nih.gov/41231585/">2025 review of 71 studies</a> and more than 98,000 people looked at short video, thinking skills and mental health. In the studies that measured it, heavier use went along with poorer attention and impulse control. Studies like these can't show which came first. Short video may wear attention down, or people who already struggle to focus may watch more of it.</p>
<p>Either way, the experiment is cheap. In a <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11834938/">2025 trial</a>, people who agreed to block mobile internet on their phones for two weeks got slightly better at sustained attention, though most didn't keep the block on the whole time. Watch less for a few weeks, practise focusing, and see what changes for you.</p>

<h2>1. Measure where you are</h2>
<p>Pick something you can repeat. Read a book and note how many minutes pass before you reach for your phone. Do it three times and take the average. That's your starting point.</p>
<p>For a quick second measure, take our <a href="{{url:test}}">free one-minute attention test</a> on the same day each week.</p>

<h2>2. Train just past that point</h2>
<p>Set a timer for slightly longer than your average, even if that's only three minutes. Do one thing until it ends. When you finish cleanly, add a minute or two next time. When you don't, repeat the same length.</p>
<table><thead><tr><th scope="col">Stage</th><th scope="col">Session length</th><th scope="col">Move on when</th></tr></thead><tbody><tr><td>Start</td><td>2 to 3 minutes</td><td>You finish without switching</td></tr><tr><td>Build</td><td>5 to 8 minutes</td><td>It feels ordinary</td></tr><tr><td>Hold</td><td>10 to 15 minutes</td><td>You can do it most days</td></tr></tbody></table>

<h2>3. Count switches, not minutes</h2>
<p>An hour with ten glances at your phone isn't an hour of focus. Put the phone in another room, close spare tabs, and count each time you switch. Getting that number down is the real training.</p>

<h2>4. Cut the fastest feeds</h2>
<p>It's hard to practise staying with one thing for ten minutes a day while practising the opposite for two hours. You don't have to quit. <a href="{{url:reels}}">Lower your short-video time a step each week</a>.</p>

<h2>5. Protect the basics</h2>
<p>Focus is harder when you're short on sleep. Before you blame your attention, look at the last few nights, then at how long you've gone without a break.</p>

<h2>6. Check again every week</h2>
<p>Repeat your test on the same day each week, at about the same time. Single results jump around, so look at the trend over a month.</p>

<h2>How Stilltide helps</h2>
<p>Stilltide is a free iPhone app that does the measuring and the planning. A four-minute test covers focus, impulse control and reading. Reps start at two minutes and grow to fifteen, and leaving the app counts as a switch. The score is an estimate for tracking yourself, not a medical test.</p>
{{store_button}}

<h2>When to talk to someone</h2>
<p>If trouble focusing is long-standing, or is affecting your work, studies or relationships, speak to a doctor. Conditions such as ADHD, anxiety and depression can affect attention, and they need proper assessment.</p>
""",
}

PAGES["support"] = {
    "slug": "support",
    "title": 'Support and Common Questions | Stilltide',
    "description": 'Get help with the Stilltide iPhone app: how the attention score works, when app blocking arrives, how to reset your data and how to contact us.',
    "h1": 'Support',
    "sub": 'Help with Stilltide for iPhone.',
    "date": "2026-12-25",
    "body": """
<p class="note">Report a problem or ask a question at {{email}}. We usually reply within a few days.</p>
<p>If something isn't working, tell us your iPhone model, your iOS version and what you saw. Please don't send medical details.</p>

<h2>How is my attention score calculated?</h2>
<p>The four-minute test has three parts: focus (tap for every number except 3), impulse control (the direction of the middle arrow) and reading (comprehension and pace). Your score combines them. It's a self-tracking estimate, not a medical test.</p>

<h2>Why is my score on this website different?</h2>
<p>The <a href="{{url:test}}">one-minute attention test</a> on this site is a shorter version without the reading part. Its score can't be compared with the one in the app.</p>

<h2>Why can't I block apps yet?</h2>
<p>Blocking apps uses Apple's Screen Time and switches on in an upcoming update. Until then your weekly budget is a target you keep yourself, and your tests and reps still count.</p>

<h2>Can Stilltide block only Reels or Shorts inside an app?</h2>
<p>No. On iPhone, Screen Time works on whole apps, so Stilltide will be able to pause an app, but not a section inside it.</p>

<h2>How do I start over?</h2>
<p>Open Settings in the app (the gear on the home screen) and choose Reset all data.</p>

<h2>Is my data private?</h2>
<p>Yes. Everything stays on your iPhone. Read the <a href="{{url:privacy}}">Privacy Policy</a> and <a href="{{url:terms}}">Terms of Service</a>.</p>
""",
}

# English only: other languages link to these pages. Leave this out of a translation.
ENGLISH_ONLY = {}

ENGLISH_ONLY["privacy"] = {
    "title": 'Privacy Policy | Stilltide',
    "description": 'How the Stilltide iPhone app and getstilltide.com handle your information: no account, no analytics, no tracking. Everything stays on your iPhone.',
    "h1": 'Privacy Policy',
    "date": "2026-12-25",
    "body": """
<p class="updated">Last updated: December 25, 2026</p>
<p>This policy explains how the Stilltide app for iPhone and the website getstilltide.com handle your information. Stilltide is published by Shakamize LTD, Israel ("we", "us").</p>
<p class="note">The short version: Stilltide doesn't collect your personal data. Everything you do in the app stays on your iPhone. There are no accounts, no analytics, no advertising and no tracking.</p>

<h2>What the app stores, and where</h2>
<p>To work, the app saves your attention-test results, your short-video estimate and weekly plan, your focus sessions and your settings. All of this stays in the app's private storage on your iPhone. It is never sent to us or anyone else.</p>

<h2>Screen Time</h2>
<p>If you turn on app shields (when that feature is available), Stilltide uses Apple's Screen Time frameworks (FamilyControls, DeviceActivity and ManagedSettings). Apple gives Stilltide the apps you choose as anonymous tokens, and usage minutes stay on your device. This information never leaves your iPhone.</p>

<h2>Notifications</h2>
<p>Stilltide may schedule reminders, such as your weekly retest, as local notifications on your device. No push-notification service or device identifier is used.</p>

<h2>Data we collect</h2>
<p>None through the app. We don't collect names, email addresses, identifiers, location, contacts, usage data or diagnostics. If you have chosen in your iPhone settings to share crash reports and app statistics with developers, Apple may share anonymous reports with us under Apple's privacy policy.</p>

<h2>This website</h2>
<p>getstilltide.com has no cookies, analytics, ads or tracking, and its fonts are hosted on the site itself. The site is hosted by GitHub, which may keep standard server logs (such as IP addresses) for security, under GitHub's privacy statement.</p>
<p>The <a href="{{url:test}}">attention test</a> on this site runs entirely in your browser. Your taps and your result aren't sent to us or stored, and they're gone when you close or reload the page. If you use its share button, your browser copies the link or passes it to the app you choose, with your score only if you tick that option.</p>

<h2>When you email us</h2>
<p>If you write to {{email}}, we receive your email address and whatever you include in your message. We use them only to answer you. We don't add you to a mailing list, and we don't sell or share your message. Like any email, it passes through the email services that deliver and store it.</p>

<h2>Third parties</h2>
<p>The app contains no third-party analytics, advertising or tracking software and doesn't share data with third parties.</p>

<h2>Deleting your data</h2>
<p>You can delete all Stilltide data at any time in the app under Settings, Reset all data, or by deleting the app. Because we hold no copy of it, there is nothing else to delete on our side.</p>

<h2>Children</h2>
<p>Stilltide is not directed at children under 13, and the app doesn't collect information from anyone.</p>

<h2>Changes</h2>
<p>If this policy changes, we'll update this page and the date above. If the app ever starts collecting data, we'll say so here and in the App Store privacy details before that happens.</p>

<h2>Contact</h2>
<p>Questions about privacy? Write to {{email}} or see our <a href="{{url:support}}">support page</a>.</p>
""",
}

ENGLISH_ONLY["terms"] = {
    "title": 'Terms of Service | Stilltide',
    "description": 'The Terms of Service for the Stilltide iPhone app and getstilltide.com, provided by Shakamize LTD.',
    "h1": 'Terms of Service',
    "date": "2026-12-25",
    "body": """
<p class="updated">Last updated: December 25, 2026</p>
<p>These terms apply to the Stilltide app for iPhone and to this website, getstilltide.com (together, "Stilltide"). Stilltide is provided by Shakamize LTD, a company registered in Israel ("we", "us"). By downloading or using Stilltide you agree to these terms. If you don't agree, please don't use it.</p>

<h2>1. Using the app</h2>
<p>Stilltide helps you track your attention, follow a plan to reduce short-form video, and practise focus. We give you a personal, non-exclusive, non-transferable licence to use the app on Apple devices you own or control, under these terms and Apple's Licensed Application End User License Agreement. If the two conflict, these terms apply where the law allows.</p>
<p>You may not copy, modify, reverse engineer or resell the app, or use it in a way that breaks the law or interferes with how it works.</p>

<h2>2. Not medical advice</h2>
<p>Stilltide is a self-improvement tool. The attention score is an estimate for tracking your own progress. It is not a medical, psychological or diagnostic test, and nothing in Stilltide is medical advice. If you're worried about your attention, mood or screen habits, talk to a qualified professional.</p>

<h2>3. Your data</h2>
<p>Stilltide keeps your data on your device. We don't run accounts or collect your personal data through the app. Our <a href="{{url:privacy}}">Privacy Policy</a> explains this in full and forms part of these terms.</p>

<h2>4. Screen Time features</h2>
<p>Where Stilltide uses Apple's Screen Time to pause apps, it depends on Apple's frameworks and your device settings. We can't guarantee that every app will be paused every time, and you can turn these features off at any time in the app or in iOS Settings. You're responsible for how you set your limits.</p>

<h2>5. Price and changes</h2>
<p>Stilltide is currently free. If we ever offer paid features, we'll show the price and terms in the app before you pay, and purchases will be handled by Apple. We may update, change or stop parts of Stilltide at any time.</p>

<h2>6. Ownership</h2>
<p>Stilltide, its design, text, graphics and software belong to Shakamize LTD or its licensors. These terms don't give you any rights to our name, logo or other brand features.</p>

<h2>7. No warranty</h2>
<p>Stilltide is provided "as is" and "as available". To the extent the law allows, we make no promises that it will be error-free, uninterrupted or that it will achieve any particular result for you.</p>

<h2>8. Limitation of liability</h2>
<p>To the extent the law allows, Shakamize LTD will not be liable for any indirect, incidental, special or consequential damages, or for loss of data, arising from your use of Stilltide. Because the app is free, our total liability to you for any claim is limited to 100 US dollars. Nothing in these terms limits rights you have under consumer protection laws that can't be excluded.</p>

<h2>9. Apple</h2>
<p>These terms are between you and Shakamize LTD, not Apple. Apple is not responsible for the app or its content, has no obligation to provide maintenance or support, and is not responsible for any claims relating to the app. Apple and its subsidiaries are third-party beneficiaries of these terms and may enforce them against you.</p>

<h2>10. Ending these terms</h2>
<p>You can stop using Stilltide at any time by deleting the app. We may end your licence if you break these terms.</p>

<h2>11. Governing law</h2>
<p>These terms are governed by the laws of the State of Israel. The competent courts in Tel Aviv-Jaffa have exclusive jurisdiction, unless the law where you live gives you the right to bring a claim there.</p>

<h2>12. Changes to these terms</h2>
<p>We may update these terms. When we do, we'll change the date at the top of this page. If you keep using Stilltide after a change, the updated terms apply.</p>

<h2>13. Contact</h2>
<p>Questions about these terms? See our <a href="{{url:support}}">support page</a>.</p>
""",
}

ENGLISH_ONLY["404"] = {
    "title": "Page not found | Stilltide",
    "h1": "This page drifted off.",
    "body": """<p>The link may be old or mistyped. <a href="{{url:home}}">Go to the Stilltide home page</a>, or read a guide:</p>""",
}
