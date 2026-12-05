"""
Year 4 French Mid-Year Examination Prep — French Secret Agent Training & Exam Pack
All structured curriculum, missions, flashcards, sentence puzzles, trap drills,
mock exams, and trophy definitions.
"""

SECRET_RULES = [
    {
        "title": "Rule 1 — Ninja Letters (Silent Letters) 🥷",
        "summary": "French loves hiding silent letters at the end of words (and 'h' at the start). You WRITE them, you DON'T say them!",
        "examples": [
            "se[p]t (silent p)",
            "[h]uit (silent h)",
            "salu[t] (silent t)",
            "ver[t] (silent t)",
            "blan[c] (silent c)",
        ],
    },
    {
        "title": "Rule 2 — Letter Hats (Accents) 🎩",
        "summary": "Those tiny marks on letters (é, è, â, ô, û, À, ç) are called accents. The exam specifically tests spelling and accents—treat them like superheroes' hats that must never be forgotten!",
        "examples": [
            "zéro (é)",
            "février (é)",
            "août (û)",
            "À bientôt (À, ô)",
            "Quel âge as-tu ? (â)",
            "Comment ça va ? (ç)",
            "très bien (è)",
        ],
    },
    {
        "title": "Rule 3 — No Capitals for Days or Months 🔡",
        "summary": "In English we write 'Monday' and 'January'. In French, days (lundi) and months (janvier) start with a SMALL letter unless they start a sentence.",
        "examples": [
            "lundi, mardi, mercredi...",
            "janvier, février, mars...",
            "Mon anniversaire, c'est le 5 mai.",
        ],
    },
]

COACH_RULES = [
    (
        "1. Short Bursts Only ⏱️",
        "Do 1 or 2 Missions per sitting (10–15 minutes max), then take a real 10-minute break to move around, grab water, or play.",
    ),
    (
        "2. Add Movement & Action 🏃",
        "Let him stand up, toss a soft ball while counting, act out greetings, or run to touch colours. Physical movement wakes up the brain and boosts memory!",
    ),
    (
        "3. Instant Wins (Dopamine Boosts) ⚡",
        "Praise effort immediately after every mini-game and let him collect his points, stars, and trophies right away!",
    ),
    (
        "4. Say It → See It → Write It 🗣️",
        "Always explain the English meaning and memory trick first, say the French word out loud together (use the 🔊 button!), and only then look at the spelling.",
    ),
    (
        "5. Hands-On Practice 🧩",
        "Use the Interactive Flashcards and Clickable Sentence Puzzle Tiles—moving tiles around works 10x better than staring at a static page!",
    ),
]

STUDY_PLAN = [
    {
        "day": "Day 1 (20 mins)",
        "burst1": "Burst 1 (10m): Mission 1 (Introducing Yourself) + fill out his Secret Agent ID Card.",
        "burst2": "Burst 2 (10m): Mission 2 (Greetings) + Mission 3 (Numbers 0–10) with ball toss.",
    },
    {
        "day": "Day 2 (20 mins)",
        "burst1": "Burst 1 (10m): Mission 4 (Days of the Week) rhythm chant + Mission 5 (Months).",
        "burst2": "Burst 2 (10m): Mission 6 (Colours) + Colour Sprint game around the room.",
    },
    {
        "day": "Day 3 (25 mins)",
        "burst1": "Burst 1 (10m): Play with the Flashcards + Sentence Puzzle Strips.",
        "burst2": "Burst 2 (15m): Review the Trap Sheet + Take Mock Exam 1 (take a 2-min stretch halfway!).",
    },
    {
        "day": "Day 4 (25 mins)",
        "burst1": "Burst 1 (5m): Quick flashcard drill on any words missed in Mock Exam 1.",
        "burst2": "Burst 2 (20m): Take Mock Exam 2 (Final Boss Exam) + celebrate his Agent Rank & Trophies!",
    },
]

EXAM_FORMATS = [
    ("1. Multiple Choice", "Choosing the correct English or French meaning."),
    ("2. True or False", "Reading short French sentences/instructions and deciding if a statement is right or wrong."),
    ("3. Matching", "Connecting French words and phrases to their English meanings."),
    ("4. Circling the Correct Spelling", "Spotting the 100% accurate French spelling—including accents and silent letters."),
    ("5. Sentence Ordering", "Putting jumbled French words back into the right order."),
    ("6. Fill in the Blanks", "Completing French sentences with the right vocabulary word."),
]

MISSIONS = [
    {
        "id": "m1",
        "number": 1,
        "title": "Introducing Yourself",
        "subtitle": "The Agent ID Card",
        "emoji": "🪪",
        "coach_explain": (
            'Tell him: "In French, you only need 4 questions and 4 answers to introduce yourself. '
            "You don't have to memorize every single letter at once—just spot the CLUE WORD inside "
            'each question so you immediately know what it\'s asking!"'
        ),
        "vocab": [
            {
                "topic": "Asking someone's name",
                "french": "Comment tu t'appelles ?",
                "answer": "Je m'appelle ____.",
                "clue": "t'appelles = called",
                "pronunciation": "Koh-mahn too tah-pell? / Zhuh mah-pell ___",
                "tts": "Comment tu t'appelles ? Je m'appelle",
            },
            {
                "topic": "Asking how someone is",
                "french": "Comment ça va ?",
                "answer": "Ça va bien. (Good) | Ça va très bien. (Very good) | Ça va mal. (Bad) | Comme ci, comme ça. (So-so)",
                "clue": "ça va = going",
                "pronunciation": "Koh-mahn sah vah? / Sah vah byan / tray byan / mahl / Kohm see, kohm sah",
                "tts": "Comment ça va ? Ça va très bien. Comme ci, comme ça.",
            },
            {
                "topic": "Asking someone's age",
                "french": "Quel âge as-tu ?",
                "answer": "J'ai neuf ans. (I am 9 years old)",
                "clue": "âge = age!",
                "pronunciation": "Kell ahzh ah-too? / Zhay nuff ahn",
                "tts": "Quel âge as-tu ? J'ai neuf ans.",
            },
            {
                "topic": "Asking about a birthday",
                "french": "C'est quand ton anniversaire ?",
                "answer": "Mon anniversaire, c'est le ____.",
                "clue": "anniversaire = birthday",
                "pronunciation": "Say kahn tohn ah-nee-vair-sair? / Mohn ah-nee-vair-sair, say luh...",
                "tts": "C'est quand ton anniversaire ? Mon anniversaire, c'est le cinq mai.",
            },
        ],
        "memory_tricks": [
            "**Age Trick:** In French you don't say 'I AM 9', you say 'I HAVE 9 years' (`J'ai neuf ans.`). Make it his personal catchphrase!",
            "**Hand Signals for 'Comment ça va ?':** 👍 = `Ça va bien` | 👍👍 = `Ça va très bien` | 👎 = `Ça va mal` | 🤚 Wobbly Hand = `Comme ci, comme ça`.",
        ],
        "active_game": {
            "title": "2-Minute Game: Build Your Official Secret Agent ID Card!",
            "instructions": "Fill out the interactive Secret Agent ID Card below with his real name, age (neuf!), birthday, and how he feels today.",
        },
        "quiz": [
            {
                "id": "m1_q1",
                "q": "What does 'Quel âge as-tu ?' mean?",
                "options": ["What is your name?", "How old are you?", "When is your birthday?"],
                "answer": "How old are you?",
                "hint": "Spot the clue word: âge = age!",
            },
            {
                "id": "m1_q2",
                "q": "How do you say 'I am 9 years old' in French?",
                "options": ["Je m'appelle neuf.", "J'ai neuf ans.", "Ça va neuf."],
                "answer": "J'ai neuf ans.",
                "hint": "Remember the Age Trick: 'I HAVE 9 years'!",
            },
            {
                "id": "m1_q3",
                "q": "Which hand signal matches 'Comme ci, comme ça'?",
                "options": ["Two Thumbs Up (Very good)", "Thumbs Down (Bad)", "Wobbly Hand (So-so / Okay)"],
                "answer": "Wobbly Hand (So-so / Okay)",
                "hint": "Comme ci, comme ça means so-so / okay!",
            },
        ],
    },
    {
        "id": "m2",
        "number": 2,
        "title": "Greetings",
        "subtitle": "Hello & Goodbye Codes",
        "emoji": "👋",
        "coach_explain": (
            'Tell him: "Look for the word \'Bon\' or \'Bonne\'—it means GOOD! '
            'Just look at the second half of the word to know what time of day it is '
            '(jour = day, soir = evening, nuit = night)."'
        ),
        "vocab": [
            {"french": "Bonjour", "english": "Hello / Good morning", "pronunciation": "Bohn-zhoor", "hook": "Bon (good) + jour (day)"},
            {"french": "Bonsoir", "english": "Good evening", "pronunciation": "Bohn-swahr", "hook": "Bon (good) + soir (evening—stars come out!)"},
            {"french": "Bonne nuit", "english": "Good night", "pronunciation": "Bohn nwee", "hook": "Nuit sounds like NIGHT!"},
            {"french": "Salut", "english": "Hi / Bye (informal)", "pronunciation": "Sah-loo", "hook": "Give a quick SALUTE to a friend! (Ninja silent 't')"},
            {"french": "Au revoir", "english": "Goodbye", "pronunciation": "Oh ruh-vwahr", "hook": "Means 'until we see each other again'"},
            {"french": "À bientôt", "english": "See you soon", "pronunciation": "Ah byan-toh", "hook": "TWO hats (À and ô) + Ninja silent 't' at the end!"},
        ],
        "memory_tricks": [
            "`Bon` / `Bonne` = GOOD. `jour` = day, `soir` = evening, `nuit` = night!",
            "`Salut` has a Ninja silent `t` at the end (`salu[t]`), and `À bientôt` has TWO hats (`À`, `ô`) plus a Ninja silent `t`!",
        ],
        "active_game": {
            "title": "2-Minute Active Game: Time-of-Day Acting!",
            "instructions": "Shout out a scene and have him jump up, act it out, and shout the French greeting!",
            "scenes": [
                ("🏫 You just walked into school in the morning!", "Bonjour !"),
                ("🛏️ You're tucking into bed with your pillow!", "Bonne nuit !"),
                ("🖐️ You high-five your best friend!", "Salut !"),
                ("🍽️ You're arriving at dinner at 7 PM!", "Bonsoir !"),
                ("👋 You're waving bye to your cousin and you'll see them next week!", "À bientôt !"),
            ],
        },
        "quiz": [
            {
                "id": "m2_q1",
                "q": "It's 7 PM and you arrive at dinner. What do you say?",
                "options": ["Bonjour", "Bonsoir", "Bonne nuit"],
                "answer": "Bonsoir",
                "hint": "Bon (good) + soir (evening)!",
            },
            {
                "id": "m2_q2",
                "q": "Which greeting means 'See you soon' (and wears TWO Letter Hats)?",
                "options": ["Au revoir", "Salut", "À bientôt"],
                "answer": "À bientôt",
                "hint": "Look for the À and ô hats!",
            },
            {
                "id": "m2_q3",
                "q": "What does 'Salut' mean?",
                "options": ["Good night", "Hi / Bye (informal)", "Good morning"],
                "answer": "Hi / Bye (informal)",
                "hint": "Give a quick SALUTE to a friend!",
            },
        ],
    },
    {
        "id": "m3",
        "number": 3,
        "title": "Numbers 0 to 10",
        "subtitle": "The Countdown",
        "emoji": "🚀",
        "coach_explain": (
            'Tell him: "Let\'s learn these in two fast chunks: 0 to 5 first, then 6 to 10. '
            'Watch out for Ninja silent letters hiding at the ends of words!"'
        ),
        "vocab": [
            {"digit": "0", "french": "zéro", "pronunciation": "zay-roh", "hook": "Same as English, just wears a hat on the é!"},
            {"digit": "1", "french": "un", "pronunciation": "uhn", "hook": "Like UNicorn (1 horn!) or Uno"},
            {"digit": "2", "french": "deux", "pronunciation": "duh", "hook": "Ends with a Ninja silent 'x'"},
            {"digit": "3", "french": "trois", "pronunciation": "trwah", "hook": "Like a TRIangle (3 sides). Ninja silent 's'"},
            {"digit": "4", "french": "quatre", "pronunciation": "kah-truh", "hook": "Like a QUAD bike (4 wheels) or a quarter"},
            {"digit": "5", "french": "cinq", "pronunciation": "sank", "hook": "Picture 5 boats that SANK! Ends in 'q' (no u!)"},
            {"digit": "6", "french": "six", "pronunciation": "sees", "hook": "Spelled the exact same as English!"},
            {"digit": "7", "french": "sept", "pronunciation": "set", "hook": "Like SEPTember—hides a Ninja silent 'p'!"},
            {"digit": "8", "french": "huit", "pronunciation": "weet", "hook": "Starts with a Ninja silent 'h'! Sounds like 'wheat'"},
            {"digit": "9", "french": "neuf", "pronunciation": "nuff", "hook": '"Nine is eNOUGH (neuf)!" — and YOUR age!'},
            {"digit": "10", "french": "dix", "pronunciation": "dees", "hook": "Rhymes with six (sees / dees)!"},
        ],
        "memory_tricks": [
            "**Ninja Letters in Numbers:** `deu[x]`, `troi[s]`, `se[p]t`, `[h]uit`, `di[x]`!",
            "**Rocket Countdown:** Count backwards from `dix` down to `zéro` and jump like a rocket launch!",
        ],
        "active_game": {
            "title": "2-Minute Active Game: Ball Toss & Finger Flash!",
            "instructions": (
                "1. Toss a soft ball back and forth counting 0 to 10 in French (then BACKWARDS from 10 to 0 like a rocket launch!).\n"
                "2. Use the Random Finger Flash button below and see how fast he can shout the French number!"
            ),
        },
        "quiz": [
            {
                "id": "m3_q1",
                "q": "Which number is 'sept' (with the Ninja silent 'p')?",
                "options": ["6", "7", "8"],
                "answer": "7",
                "hint": "Like SEPTember!",
            },
            {
                "id": "m3_q2",
                "q": "Which French number starts with a Ninja silent 'h' and sounds like 'wheat'?",
                "options": ["cinq", "huit", "neuf"],
                "answer": "huit",
                "hint": "[h]uit = 8!",
            },
            {
                "id": "m3_q3",
                "q": "What is deux + sept in French?",
                "options": ["huit (8)", "neuf (9)", "dix (10)"],
                "answer": "neuf (9)",
                "hint": "2 + 7 = 9 (neuf)!",
            },
        ],
    },
    {
        "id": "m4",
        "number": 4,
        "title": "Days of the Week",
        "subtitle": "The Planet Days",
        "emoji": "🪐",
        "coach_explain": (
            'Tell him: "Six out of seven French days end in \'-di\' (which means DAY!). '
            'Only Sunday (dimanche) is the weekend rebel—it puts \'di\' at the FRONT! '
            'And remember: NO capital letters!"'
        ),
        "vocab": [
            {"french": "lundi", "english": "Monday", "pronunciation": "luhn-dee", "hook": "LUNar = MOON-day (Monday)"},
            {"french": "mardi", "english": "Tuesday", "pronunciation": "mahr-dee", "hook": "MARs day — Mardi Gras is always on Tuesday!"},
            {"french": "mercredi", "english": "Wednesday", "pronunciation": "mair-kruh-dee", "hook": "MERCury — the longest word, right in the middle!"},
            {"french": "jeudi", "english": "Thursday", "pronunciation": "zhuh-dee", "hook": "Jupiter — starts with J"},
            {"french": "vendredi", "english": "Friday", "pronunciation": "vahn-druh-dee", "hook": 'Venus — "Very happy it\'s Friday!"'},
            {"french": "samedi", "english": "Saturday", "pronunciation": "sahm-dee", "hook": "Starts with 'Sa' just like SAturday!"},
            {"french": "dimanche", "english": "Sunday", "pronunciation": "dee-mahnsh", "hook": "The weekend rebel! 'di' moves to the FRONT!"},
        ],
        "memory_tricks": [
            "6 days end in `-di`, and `dimanche` (Sunday) is the rebel with `di` at the front!",
            "Always **lowercase** unless at the start of a sentence (`lundi`, NOT `Lundi`).",
        ],
        "active_game": {
            "title": "2-Minute Active Game: Beat the Rhythm!",
            "instructions": (
                'Clap a steady beat on your knees and chant together: "lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche!" '
                'Then shout "FREEZE!" and ask: "What day comes AFTER mercredi?" or "Which day is Friday?"'
            ),
        },
        "quiz": [
            {
                "id": "m4_q1",
                "q": "Which day is the 'weekend rebel' that puts 'di' at the FRONT?",
                "options": ["samedi", "dimanche", "vendredi"],
                "answer": "dimanche",
                "hint": "Sunday = dimanche!",
            },
            {
                "id": "m4_q2",
                "q": "What day comes right AFTER 'mercredi'?",
                "options": ["mardi", "jeudi", "vendredi"],
                "answer": "jeudi",
                "hint": "lundi, mardi, mercredi, JEUDI!",
            },
            {
                "id": "m4_q3",
                "q": "Which day is 'vendredi'?",
                "options": ["Thursday", "Friday", "Saturday"],
                "answer": "Friday",
                "hint": "Very happy it's Friday!",
            },
        ],
    },
    {
        "id": "m5",
        "number": 5,
        "title": "Months of the Year",
        "subtitle": "Twin Months & Boss Spellers",
        "emoji": "📅",
        "coach_explain": (
            'Tell him: "Great news! Almost all 12 French months look like English twins! '
            'Just remember two rules: (1) NO capital letters, and (2) the \'-ber\' months flip their ending to \'-bre\'! '
            'Let\'s spot the 4 Boss-Level Spellers (★) so they can\'t trick you!"'
        ),
        "vocab": [
            {"french": "janvier", "english": "January", "pronunciation": "zhahn-vyay", "hook": "Easy twin! Lowercase 'j'", "boss": False},
            {"french": "février", "english": "February", "pronunciation": "fay-vree-ay", "hook": "★ BOSS SPELLER: 'v' (not b) + hat on the first é!", "boss": True},
            {"french": "mars", "english": "March", "pronunciation": "mahrs", "hook": "Just like the planet Mars!", "boss": False},
            {"french": "avril", "english": "April", "pronunciation": "ah-vreel", "hook": "Twin with a 'v' instead of 'p'", "boss": False},
            {"french": "mai", "english": "May", "pronunciation": "may", "hook": "Ends in 'i' instead of 'y'", "boss": False},
            {"french": "juin", "english": "June", "pronunciation": "zhwan", "hook": "Twin—watch the 'ui' in the middle!", "boss": False},
            {"french": "juillet", "english": "July", "pronunciation": "zhwee-yay", "hook": "★ BOSS SPELLER: double 'll' + Ninja silent 't'", "boss": True},
            {"french": "août", "english": "August", "pronunciation": "oot", "hook": "★ BOSS SPELLER: wildest spelling! a-o-û-t (hat on û!)", "boss": True},
            {"french": "septembre", "english": "September", "pronunciation": "sep-tahm-bruh", "hook": "Flip '-er' to '-re' at the end!", "boss": False},
            {"french": "octobre", "english": "October", "pronunciation": "ok-toh-bruh", "hook": "Flip '-er' to '-re' at the end!", "boss": False},
            {"french": "novembre", "english": "November", "pronunciation": "noh-vahm-bruh", "hook": "Flip '-er' to '-re' at the end!", "boss": False},
            {"french": "décembre", "english": "December", "pronunciation": "day-sahm-bruh", "hook": "★ BOSS SPELLER: hat on the first é + ends in '-re'!", "boss": True},
        ],
        "memory_tricks": [
            "**4 Boss Spellers (★):** `février` (v + é), `juillet` (double ll + silent t), `août` (a-o-û-t), `décembre` (é + -re).",
            "**Flip Rule:** `septembre`, `octobre`, `novembre`, `décembre` all end in `-re` (NOT `-er`).",
        ],
        "active_game": {
            "title": "2-Minute Active Game: Birthday Detective!",
            "instructions": (
                "Ask him to name the French month for:\n"
                "1. His own birthday (update his Agent ID Card in Mission 1!)\n"
                "2. Your birthday\n"
                "3. Halloween (`octobre`)\n"
                "4. Christmas (`décembre`)\n"
                "5. New Year's Day (`janvier`)"
            ),
        },
        "quiz": [
            {
                "id": "m5_q1",
                "q": "Which Boss Speller is spelled 100% correctly for August?",
                "options": ["aout", "august", "août"],
                "answer": "août",
                "hint": "Remember the pointy roof hat on û: a-o-û-t!",
            },
            {
                "id": "m5_q2",
                "q": "Which month is 'juillet'?",
                "options": ["June", "July", "January"],
                "answer": "July",
                "hint": "juin = June, juillet = July!",
            },
            {
                "id": "m5_q3",
                "q": "How do you spell December in French?",
                "options": ["december", "decembre", "décembre"],
                "answer": "décembre",
                "hint": "Hat on the first é AND flip -er to -re!",
            },
        ],
    },
    {
        "id": "m6",
        "number": 6,
        "title": "Colours",
        "subtitle": "Spy the Colour!",
        "emoji": "🎨",
        "coach_explain": (
            'Tell him: "Four of these are Easy Twins (orange, rose, violet, bleu—just watch out because '
            '\'bleu\' flips the \'e\' and \'u\'!). The other 7 are our new Secret Colour Codes. '
            'Look at the colour boxes to lock them into your brain!"'
        ),
        "vocab": [
            {"french": "rouge", "english": "RED", "hex": "#E53935", "text_hex": "#FFFFFF", "pronunciation": "roozh", "hook": "Starts with R just like Red!"},
            {"french": "bleu", "english": "BLUE", "hex": "#1E88E5", "text_hex": "#FFFFFF", "pronunciation": "bluh", "hook": "TRAP! Flips the last two letters: bl-EU (not blue!)"},
            {"french": "vert", "english": "GREEN", "hex": "#43A047", "text_hex": "#FFFFFF", "pronunciation": "vair", "hook": "Ninja silent 't'! Think of VERy green grass"},
            {"french": "jaune", "english": "YELLOW", "hex": "#FDD835", "text_hex": "#1A1A1A", "pronunciation": "zhohn", "hook": "Picture a bright yellow Jacket"},
            {"french": "orange", "english": "ORANGE", "hex": "#FB8C00", "text_hex": "#FFFFFF", "pronunciation": "oh-rahnzh", "hook": "Easy Twin! Spelled the exact same as English!"},
            {"french": "rose", "english": "PINK", "hex": "#EC407A", "text_hex": "#FFFFFF", "pronunciation": "rohz", "hook": "Easy Twin! Like a pink ROSE"},
            {"french": "noir", "english": "BLACK", "hex": "#212121", "text_hex": "#FFFFFF", "pronunciation": "nwahr", "hook": "Dark as the Night (Noir)"},
            {"french": "blanc", "english": "WHITE", "hex": "#F5F5F5", "text_hex": "#1A1A1A", "pronunciation": "blahn", "hook": "Like a BLANK white page! (Ninja silent 'c')"},
            {"french": "gris", "english": "GREY", "hex": "#757575", "text_hex": "#FFFFFF", "pronunciation": "gree", "hook": "Starts with GR like GRey! (Ninja silent 's')"},
            {"french": "violet", "english": "PURPLE", "hex": "#8E24AA", "text_hex": "#FFFFFF", "pronunciation": "vee-oh-lay", "hook": "Easy Twin! Like a purple violet (Ninja silent 't')"},
            {"french": "marron", "english": "BROWN", "hex": "#6D4C41", "text_hex": "#FFFFFF", "pronunciation": "mah-rohn", "hook": "TRAP! Looks like 'maroon', means BROWN (chocolate!)"},
        ],
        "memory_tricks": [
            "**Biggest Colour Traps:** `bleu` (E before U, NOT blue!) and `marron` (means BROWN, like chocolate!).",
            "**Ninja Letters in Colours:** `ver[t]`, `blan[c]`, `gri[s]`, `viole[t]`!",
        ],
        "active_game": {
            "title": "2-Minute Active Game: COLOUR SPRINT (FAN FAVOURITE!)",
            "instructions": (
                'Click "Spin Next Colour!" below, shout out the French colour, and start a 5-second countdown: '
                '"Touch something VERT! 5, 4, 3, 2, 1!" He races to touch an object of that colour in the room and shouts the French word back!'
            ),
        },
        "quiz": [
            {
                "id": "m6_q1",
                "q": "What colour is 'marron'?",
                "options": ["Red", "Brown", "Purple"],
                "answer": "Brown",
                "hint": "Trap word! Looks like maroon, means BROWN (chocolate!).",
            },
            {
                "id": "m6_q2",
                "q": "How do you spell BLUE in French?",
                "options": ["blue", "blew", "bleu"],
                "answer": "bleu",
                "hint": "French flips the last two letters: E before U!",
            },
            {
                "id": "m6_q3",
                "q": "What colour is 'jaune'?",
                "options": ["Green", "Yellow", "Orange"],
                "answer": "Yellow",
                "hint": "Picture a bright yellow Jacket!",
            },
        ],
    },
]

TRAP_ZONES = {
    "zone1_hats": [
        {"correct": "zéro", "meaning": "0", "watch": "Hat leans UP to the right on é (NOT zero)"},
        {"correct": "février", "meaning": "February", "watch": "Hat on the first é + letter 'v' (NOT febrier / fevrier)"},
        {"correct": "août", "meaning": "August", "watch": "Pointy roof hat on û (NOT aout)"},
        {"correct": "décembre", "meaning": "December", "watch": "Hat on the first é + ends in -re (NOT december)"},
        {"correct": "À bientôt", "meaning": "See you soon", "watch": "TWO hats: À at the start, pointy ô in bientôt + silent t"},
        {"correct": "Quel âge as-tu ?", "meaning": "How old are you?", "watch": "Pointy roof hat on â in âge"},
        {"correct": "Comment ça va ?", "meaning": "How are you?", "watch": "Little tail under ç (makes an 's' sound!)"},
        {"correct": "Ça va très bien.", "meaning": "Very well", "watch": "Hat leans DOWN to the left on è in très"},
    ],
    "zone2_flips": [
        {"correct": "bleu", "mistake": "NOT 'blue'", "rule": "French flips the last two letters: E comes before U!"},
        {"correct": "septembre, octobre, novembre, décembre", "mistake": "NOT '-er'", "rule": "All four months flip English '-er' into French '-re'!"},
        {"correct": "mai / avril", "mistake": "NOT 'may' / 'april'", "rule": "May swaps y → i (mai); April swaps p → v (avril)."},
    ],
    "zone3_ninjas": [
        {"topic": "Numbers", "words": "deu[x]  •  troi[s]  •  se[p]t  •  [h]uit  •  di[x]"},
        {"topic": "Greetings", "words": "salu[t]  •  À bientô[t]"},
        {"topic": "Colours", "words": "ver[t]  •  blan[c]  •  gri[s]  •  viole[t]"},
        {"topic": "Months", "words": "juille[t]  •  aoû[t] (sometimes silent t)"},
    ],
}

TRAP_DRILL_QUESTIONS = [
    {"id": "td1", "clue": "0 (Watch the Letter Hat!)", "options": ["zero", "zéro", "zèro"], "answer": "zéro"},
    {"id": "td2", "clue": "Blue (Watch the Flipped Letters!)", "options": ["blue", "bleu", "blew"], "answer": "bleu"},
    {"id": "td3", "clue": "February (Boss Speller!)", "options": ["fevrier", "febrier", "février"], "answer": "février"},
    {"id": "td4", "clue": "August (Pointy Roof Hat!)", "options": ["aout", "août", "august"], "answer": "août"},
    {"id": "td5", "clue": "See you soon (TWO Hats + Ninja t!)", "options": ["A bientot", "À bientô", "À bientôt"], "answer": "À bientôt"},
    {"id": "td6", "clue": "7 (Ninja silent p!)", "options": ["set", "sept", "septe"], "answer": "sept"},
    {"id": "td7", "clue": "8 (Ninja silent h!)", "options": ["uit", "huit", "huite"], "answer": "huit"},
    {"id": "td8", "clue": "How are you? (Little tail under ç!)", "options": ["Comment ca va ?", "Coment ça va ?", "Comment ça va ?"], "answer": "Comment ça va ?"},
]

FLASHCARD_DECKS = {
    "Deck 1: Introductions": [
        {"front": "Comment tu t'appelles ?", "back": "What is your name?", "say": "Koh-mahn too tah-pell?"},
        {"front": "Je m'appelle ____.", "back": "My name is ____.", "say": "Zhuh mah-pell..."},
        {"front": "Comment ça va ?", "back": "How are you?", "say": "Koh-mahn sah vah?"},
        {"front": "Ça va très bien.", "back": "I'm doing very well.", "say": "Sah vah tray byan"},
        {"front": "Ça va mal.", "back": "I'm not doing well / Bad.", "say": "Sah vah mahl"},
        {"front": "Comme ci, comme ça.", "back": "So-so / Okay.", "say": "Kohm see, kohm sah"},
        {"front": "Quel âge as-tu ?", "back": "How old are you?", "say": "Kell ahzh ah-too?"},
        {"front": "J'ai neuf ans.", "back": "I am 9 years old.", "say": "Zhay nuff ahn"},
    ],
    "Deck 2: Birthdays & Greetings": [
        {"front": "C'est quand ton anniversaire ?", "back": "When is your birthday?", "say": "Say kahn tohn ah-nee-vair-sair?"},
        {"front": "Mon anniversaire, c'est le...", "back": "My birthday is on...", "say": "Mohn ah-nee-vair-sair, say luh..."},
        {"front": "Bonjour", "back": "Hello / Good morning", "say": "Bohn-zhoor"},
        {"front": "Bonsoir", "back": "Good evening", "say": "Bohn-swahr"},
        {"front": "Bonne nuit", "back": "Good night", "say": "Bohn nwee"},
        {"front": "Salut", "back": "Hi / Bye (informal)", "say": "Sah-loo (silent t!)"},
        {"front": "Au revoir", "back": "Goodbye", "say": "Oh ruh-vwahr"},
        {"front": "À bientôt", "back": "See you soon", "say": "Ah byan-toh (À & ô!)"},
    ],
    "Deck 3: Numbers (0–10) & Days": [
        {"front": "zéro / un", "back": "0 / 1", "say": "zay-roh (é!) / uhn"},
        {"front": "deux / trois", "back": "2 / 3", "say": "duh (silent x) / trwah (silent s)"},
        {"front": "quatre / cinq", "back": "4 / 5", "say": "kah-truh / sank"},
        {"front": "six / sept", "back": "6 / 7", "say": "sees / set (silent p!)"},
        {"front": "huit / neuf / dix", "back": "8 / 9 / 10", "say": "weet (silent h) / nuff / dees"},
        {"front": "lundi / mardi", "back": "Monday / Tuesday", "say": "luhn-dee / mahr-dee"},
        {"front": "mercredi / jeudi", "back": "Wednesday / Thursday", "say": "mair-kruh-dee / zhuh-dee"},
        {"front": "vendredi / samedi / dimanche", "back": "Friday / Saturday / Sunday", "say": "vahn-druh-dee / sahm-dee / dee-mahnsh"},
    ],
    "Deck 4: Months & Colours": [
        {"front": "janvier / février", "back": "January / February", "say": "zhahn-vyay / fay-vree-ay (é!)"},
        {"front": "mars / avril", "back": "March / April", "say": "mahrs / ah-vreel"},
        {"front": "mai / juin", "back": "May / June", "say": "may / zhwan"},
        {"front": "juillet / août", "back": "July / August", "say": "zhwee-yay / oot (û!)"},
        {"front": "septembre / octobre", "back": "September / October", "say": "sep-tahm-bruh / ok-toh-bruh (-re!)"},
        {"front": "novembre / décembre", "back": "November / December", "say": "noh-vahm-bruh / day-sahm-bruh (é & -re!)"},
        {"front": "rouge / bleu / vert", "back": "red / blue / green", "say": "roozh / bluh (eu!) / vair (silent t)"},
        {"front": "jaune / orange / rose", "back": "yellow / orange / pink", "say": "zhohn / oh-rahnzh / rohz"},
        {"front": "noir / blanc / gris", "back": "black / white / grey", "say": "nwahr / blahn (silent c) / gree (silent s)"},
        {"front": "violet / marron", "back": "purple / brown", "say": "vee-oh-lay (silent t) / mah-rohn"},
    ],
}

SENTENCE_PUZZLES = [
    {
        "id": "p1",
        "title": "Puzzle 1: Asking a Name",
        "english": "What is your name?",
        "shuffled": ["t'appelles", "Comment", "?", "tu"],
        "correct": ["Comment", "tu", "t'appelles", "?"],
    },
    {
        "id": "p2",
        "title": "Puzzle 2: Saying Your Name",
        "english": "My name is Léo.",
        "shuffled": ["m'appelle", "Je", "Léo."],
        "correct": ["Je", "m'appelle", "Léo."],
    },
    {
        "id": "p3",
        "title": "Puzzle 3: Asking How Someone Is",
        "english": "How are you?",
        "shuffled": ["ça", "Comment", "?", "va"],
        "correct": ["Comment", "ça", "va", "?"],
    },
    {
        "id": "p4",
        "title": "Puzzle 4: Saying Your Age",
        "english": "I am 9 years old.",
        "shuffled": ["ans.", "J'ai", "neuf"],
        "correct": ["J'ai", "neuf", "ans."],
    },
    {
        "id": "p5",
        "title": "Puzzle 5: Asking Someone's Age",
        "english": "How old are you?",
        "shuffled": ["as-tu", "âge", "Quel", "?"],
        "correct": ["Quel", "âge", "as-tu", "?"],
    },
    {
        "id": "p6",
        "title": "Puzzle 6: Asking About a Birthday",
        "english": "When is your birthday?",
        "shuffled": ["anniversaire", "ton", "C'est", "?", "quand"],
        "correct": ["C'est", "quand", "ton", "anniversaire", "?"],
    },
    {
        "id": "p7",
        "title": "Puzzle 7: Saying Your Birthday",
        "english": "My birthday is on May 5th.",
        "shuffled": ["le 5 mai.", "anniversaire,", "c'est", "Mon"],
        "correct": ["Mon", "anniversaire,", "c'est", "le 5 mai."],
    },
]

MOCK_EXAM_1 = {
    "id": "exam1",
    "title": "Mock Exam 1: Secret Agent Training Simulation",
    "subtitle": "Warm-Up Practice Test • Covers all 6 real exam question types",
    "total_points": 35,
    "pass_points": 20,
    "part_a": [
        {"id": "e1_a1", "q": "1. What does 'Bonsoir' mean?", "options": ["Good morning", "Good evening", "Goodbye"], "answer": "Good evening"},
        {"id": "e1_a2", "q": "2. What colour is 'jaune'?", "options": ["Green", "Brown", "Yellow"], "answer": "Yellow"},
        {"id": "e1_a3", "q": "3. What does 'Quel âge as-tu ?' mean?", "options": ["What is your name?", "How old are you?", "When is your birthday?"], "answer": "How old are you?"},
        {"id": "e1_a4", "q": "4. Which number is 'huit'?", "options": ["7", "8", "9"], "answer": "8"},
        {"id": "e1_a5", "q": "5. Which day of the week is 'jeudi'?", "options": ["Tuesday", "Thursday", "Friday"], "answer": "Thursday"},
        {"id": "e1_a6", "q": "6. Which month is 'avril'?", "options": ["August", "March", "April"], "answer": "April"},
    ],
    "part_b": [
        {"id": "e1_b1", "sentence": '"Bonjour ! Je m\'appelle Léo et j\'ai neuf ans."', "statement": "Léo is eight years old.", "answer": "FALSE", "note": "neuf = 9, not 8!"},
        {"id": "e1_b2", "sentence": '"Salut ! Ça va mal."', "statement": "This person is feeling very good.", "answer": "FALSE", "note": "mal = bad!"},
        {"id": "e1_b3", "sentence": '"Mon anniversaire, c\'est le 5 mai."', "statement": "Their birthday is on May 5th.", "answer": "TRUE", "note": "mai = May!"},
        {"id": "e1_b4", "sentence": '"Au revoir ! À bientôt !"', "statement": "This person is saying goodbye and see you soon.", "answer": "TRUE", "note": "Spot on!"},
        {"id": "e1_b5", "sentence": '"Le ballon est rouge et blanc."', "statement": "The ball is red and white.", "answer": "TRUE", "note": "rouge = red, blanc = white!"},
    ],
    "part_c": {
        "options": ["Wednesday", "Pink", "See you soon", "Sunday", "Brown", "Four (4)"],
        "items": [
            {"id": "e1_c1", "french": "1. À bientôt", "answer": "See you soon"},
            {"id": "e1_c2", "french": "2. marron", "answer": "Brown"},
            {"id": "e1_c3", "french": "3. mercredi", "answer": "Wednesday"},
            {"id": "e1_c4", "french": "4. rose", "answer": "Pink"},
            {"id": "e1_c5", "french": "5. dimanche", "answer": "Sunday"},
            {"id": "e1_c6", "french": "6. quatre", "answer": "Four (4)"},
        ],
    },
    "part_d": [
        {"id": "e1_d1", "clue": "1. (0)", "options": ["zero", "zéro", "zèro"], "answer": "zéro"},
        {"id": "e1_d2", "clue": "2. (Blue)", "options": ["blue", "blew", "bleu"], "answer": "bleu"},
        {"id": "e1_d3", "clue": "3. (February)", "options": ["fevrier", "février", "febrier"], "answer": "février"},
        {"id": "e1_d4", "clue": "4. (August)", "options": ["aout", "august", "août"], "answer": "août"},
        {"id": "e1_d5", "clue": "5. (December)", "options": ["décembre", "december", "decembre"], "answer": "décembre"},
        {"id": "e1_d6", "clue": "6. (7)", "options": ["set", "septe", "sept"], "answer": "sept"},
    ],
    "part_e": [
        {"id": "e1_e1", "label": "1.", "shuffled": ["t'appelles", "Comment", "?", "tu"], "correct": "Comment tu t'appelles ?"},
        {"id": "e1_e2", "label": "2.", "shuffled": ["ans.", "J'ai", "neuf"], "correct": "J'ai neuf ans."},
        {"id": "e1_e3", "label": "3.", "shuffled": ["va", "très", "Ça", "bien."], "correct": "Ça va très bien."},
        {"id": "e1_e4", "label": "4.", "shuffled": ["anniversaire", "ton", "C'est", "?", "quand"], "correct": "C'est quand ton anniversaire ?"},
    ],
    "part_f": {
        "word_bank": ["m'appelle", "vert", "ans", "samedi", "ça va"],
        "items": [
            {"id": "e1_f1", "before": "1. Bonjour ! Je", "after": "Tom.", "answer": "m'appelle"},
            {"id": "e1_f2", "before": "2. Comment", "after": "? — Ça va bien !", "answer": "ça va"},
            {"id": "e1_f3", "before": "3. J'ai dix", "after": ".", "answer": "ans"},
            {"id": "e1_f4", "before": "4. Vendredi,", "after": ", dimanche.", "answer": "samedi"},
            {"id": "e1_f5", "before": "5. Grass is green. In French, green is", "after": ".", "answer": "vert"},
        ],
    },
    "bonus_type": "about_yourself",
}

MOCK_EXAM_2 = {
    "id": "exam2",
    "title": "Mock Exam 2: The Final Boss Exam",
    "subtitle": "Full Exam Challenge • All New Questions & Tricky Traps!",
    "total_points": 40,
    "pass_points": 22,
    "part_a": [
        {"id": "e2_a1", "q": "1. How do you say 'Good night' in French?", "options": ["Bonsoir", "Bonne nuit", "Bonjour"], "answer": "Bonne nuit"},
        {"id": "e2_a2", "q": "2. What does 'Comme ci, comme ça' mean?", "options": ["Very well", "So-so / Okay", "Bad"], "answer": "So-so / Okay"},
        {"id": "e2_a3", "q": "3. Which number is 'cinq'?", "options": ["5", "6", "4"], "answer": "5"},
        {"id": "e2_a4", "q": "4. What colour is 'gris'?", "options": ["Green", "Grey", "Black"], "answer": "Grey"},
        {"id": "e2_a5", "q": "5. Which day comes right AFTER 'lundi'?", "options": ["mercredi", "dimanche", "mardi"], "answer": "mardi"},
        {"id": "e2_a6", "q": "6. Which month is 'juillet'?", "options": ["June", "July", "January"], "answer": "July"},
        {"id": "e2_a7", "q": "7. What does 'Salut' mean?", "options": ["Hi / Bye (informal)", "Good evening", "See you soon"], "answer": "Hi / Bye (informal)"},
    ],
    "part_b": [
        {"id": "e2_b1", "sentence": '"Bonsoir ! Je m\'appelle Sara et j\'ai dix ans."', "statement": "Sara is 10 years old.", "answer": "TRUE", "note": "dix = 10!"},
        {"id": "e2_b2", "sentence": '"Mon anniversaire, c\'est le 3 octobre."', "statement": "Their birthday is on October 3rd.", "answer": "TRUE", "note": "octobre = October!"},
        {"id": "e2_b3", "sentence": '"Aujourd\'hui, c\'est vendredi."', "statement": "Today is Thursday.", "answer": "FALSE", "note": "vendredi = Friday, not Thursday!"},
        {"id": "e2_b4", "sentence": '"Le chien est noir et marron."', "statement": "The dog is black and brown.", "answer": "TRUE", "note": "noir = black, marron = brown!"},
        {"id": "e2_b5", "sentence": '"Comment ça va ? — Ça va très bien !"', "statement": "The person is feeling very bad.", "answer": "FALSE", "note": "très bien = very good!"},
        {"id": "e2_b6", "sentence": '"Deux + sept = neuf."', "statement": "This French math sum is correct (2 + 7 = 9).", "answer": "TRUE", "note": "2 + 7 = 9!"},
    ],
    "part_c": {
        "options": ["Goodbye", "January", "Purple", "Monday", "Three (3)", "White", "November"],
        "items": [
            {"id": "e2_c1", "french": "1. violet", "answer": "Purple"},
            {"id": "e2_c2", "french": "2. Au revoir", "answer": "Goodbye"},
            {"id": "e2_c3", "french": "3. janvier", "answer": "January"},
            {"id": "e2_c4", "french": "4. trois", "answer": "Three (3)"},
            {"id": "e2_c5", "french": "5. lundi", "answer": "Monday"},
            {"id": "e2_c6", "french": "6. blanc", "answer": "White"},
            {"id": "e2_c7", "french": "7. novembre", "answer": "November"},
        ],
    },
    "part_d": [
        {"id": "e2_d1", "clue": "1. (See you soon)", "options": ["A bientot", "À bientôt", "À bientô"], "answer": "À bientôt"},
        {"id": "e2_d2", "clue": "2. (How old are you?)", "options": ["Quel age as-tu ?", "Quel âge as-tu ?", "Quel âje as-tu ?"], "answer": "Quel âge as-tu ?"},
        {"id": "e2_d3", "clue": "3. (8)", "options": ["uit", "huite", "huit"], "answer": "huit"},
        {"id": "e2_d4", "clue": "4. (October)", "options": ["october", "octobre", "oktobre"], "answer": "octobre"},
        {"id": "e2_d5", "clue": "5. (Green)", "options": ["vert", "ver", "verte"], "answer": "vert"},
        {"id": "e2_d6", "clue": "6. (July)", "options": ["juilet", "juillet", "julliet"], "answer": "juillet"},
        {"id": "e2_d7", "clue": "7. (How are you?)", "options": ["Comment ca va ?", "Coment ça va ?", "Comment ça va ?"], "answer": "Comment ça va ?"},
    ],
    "part_e": [
        {"id": "e2_e1", "label": "1.", "shuffled": ["m'appelle", "Je", "Adam."], "correct": "Je m'appelle Adam."},
        {"id": "e2_e2", "label": "2.", "shuffled": ["as-tu", "âge", "Quel", "?"], "correct": "Quel âge as-tu ?"},
        {"id": "e2_e3", "label": "3.", "shuffled": ["ça", "Comment", "?", "va"], "correct": "Comment ça va ?"},
        {"id": "e2_e4", "label": "4.", "shuffled": ["le 8 juin.", "anniversaire,", "c'est", "Mon"], "correct": "Mon anniversaire, c'est le 8 juin."},
        {"id": "e2_e5", "label": "5.", "shuffled": ["ci,", "comme", "Comme", "ça."], "correct": "Comme ci, comme ça."},
    ],
    "part_f": {
        "word_bank": ["neuf", "bleu", "Bonjour", "dimanche", "décembre", "anniversaire"],
        "items": [
            {"id": "e2_f1", "before": "1.", "after": "! Comment tu t'appelles ?", "answer": "Bonjour"},
            {"id": "e2_f2", "before": "2. C'est quand ton", "after": "?", "answer": "anniversaire"},
            {"id": "e2_f3", "before": "3. Six, sept, huit,", "after": ", dix !", "answer": "neuf"},
            {"id": "e2_f4", "before": "4. The sky is blue. In French, blue is", "after": ".", "answer": "bleu"},
            {"id": "e2_f5", "before": "5. The last day of the week (Sunday) is", "after": ".", "answer": "dimanche"},
            {"id": "e2_f6", "before": "6. The last month of the year (December) is", "after": ".", "answer": "décembre"},
        ],
    },
    "bonus_type": "translation",
}

FRENCH_MONTHS_LOWER = [
    "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre",
]

TROPHIES = [
    # --- Exam Rank Trophies ---
    {
        "id": "bronze_agent",
        "name": "Bronze Agent Cup",
        "category": "Exam Rank",
        "tier": "bronze",
        "icon": "cup",
        "description": "Passed a Mock Exam (55%+). You're officially an Agent in Action!",
        "how_to_unlock": "Score 55% or higher on Mock Exam 1 or Mock Exam 2.",
    },
    {
        "id": "silver_spy",
        "name": "Silver Spy Trophy",
        "category": "Exam Rank",
        "tier": "silver",
        "icon": "cup",
        "description": "Scored 70%+ on a Mock Exam! Sharp eyes and speedy French skills!",
        "how_to_unlock": "Score 70% or higher on Mock Exam 1 or Mock Exam 2.",
    },
    {
        "id": "gold_operative",
        "name": "Gold Operative Trophy",
        "category": "Exam Rank",
        "tier": "gold",
        "icon": "cup",
        "description": "Scored 85%+ on a Mock Exam! Almost unstoppable!",
        "how_to_unlock": "Score 85% or higher on Mock Exam 1 or Mock Exam 2.",
    },
    {
        "id": "diamond_master",
        "name": "Diamond Master Secret Agent",
        "category": "Exam Rank",
        "tier": "diamond",
        "icon": "crown",
        "description": "Scored 90%+ (36/40+) on the Final Boss Exam or 95%+ on Exam 1! Ready to CRUSH the real exam!",
        "how_to_unlock": "Score 36+/40 on Mock Exam 2 or 33+/35 on Mock Exam 1.",
    },
    # --- Special Achievement Trophies ---
    {
        "id": "official_id",
        "name": "Official Agent ID Badge",
        "category": "Mission Award",
        "tier": "emerald",
        "icon": "badge",
        "description": "Completed your Official French Secret Agent ID Card!",
        "how_to_unlock": "Save your Secret Agent ID Card in Mission 1.",
    },
    {
        "id": "colour_champion",
        "name": "Colour Sprint Champion",
        "category": "Mission Award",
        "tier": "rainbow",
        "icon": "star",
        "description": "Mastered Mission 6 Colours and conquered the Colour Spy quiz!",
        "how_to_unlock": "Complete Mission 6 Quick Agent Check.",
    },
    {
        "id": "mission_commander",
        "name": "Mission Commander Shield",
        "category": "Mission Award",
        "tier": "gold",
        "icon": "shield",
        "description": "Completed ALL 6 French Secret Agent Training Missions!",
        "how_to_unlock": "Finish the Quick Check in all 6 Training Missions.",
    },
    {
        "id": "ninja_master",
        "name": "Ninja Letter & Hat Master",
        "category": "Skill Trophy",
        "tier": "purple",
        "icon": "ninja",
        "description": "Aced the Spelling & Accent Trap Drill with 6+ out of 8!",
        "how_to_unlock": "Score at least 6/8 on the Trap Sheet Rapid-Fire Drill.",
    },
    {
        "id": "puzzle_architect",
        "name": "Sentence Puzzle Architect",
        "category": "Skill Trophy",
        "tier": "sapphire",
        "icon": "puzzle",
        "description": "Solved all 7 French Sentence Puzzle Strips!",
        "how_to_unlock": "Assemble all 7 Sentence Puzzles correctly.",
    },
    {
        "id": "flashcard_hero",
        "name": "Flashcard Turbo Hero",
        "category": "Skill Trophy",
        "tier": "emerald",
        "icon": "bolt",
        "description": "Mastered 15+ flashcards in training!",
        "how_to_unlock": "Mark at least 15 flashcards as 'I Got It!'",
    },
    {
        "id": "streak_fire",
        "name": "Unstoppable 5x Streak Flame",
        "category": "Momentum",
        "tier": "flame",
        "icon": "flame",
        "description": "Got 5 correct answers in a row without missing!",
        "how_to_unlock": "Build a 5x correct answer streak anywhere in the app.",
    },
    {
        "id": "grand_legend",
        "name": "Grand French Legend Crown",
        "category": "Ultimate",
        "tier": "diamond",
        "icon": "legend",
        "description": "Passed 3+ Practice Papers! Certified Year 4 French Legend!",
        "how_to_unlock": "Pass at least 3 Examination Papers.",
    },
    {
        "id": "five_paper_champion",
        "name": "5-Paper Booklet Champion",
        "category": "Ultimate",
        "tier": "gold",
        "icon": "shield",
        "description": "Passed ALL 5 Official Mid-Year Examination Papers!",
        "how_to_unlock": "Pass Papers 1, 2, 3, 4, and 5.",
    },
    {
        "id": "perfect_ace",
        "name": "Perfect 40/40 Ace Diamond",
        "category": "Ultimate",
        "tier": "diamond",
        "icon": "star",
        "description": "Achieved a FLAWLESS 100% score (40/40) on an Examination Paper!",
        "how_to_unlock": "Score 40/40 on any Examination Paper.",
    },
    {
        "id": "streak_legend",
        "name": "10x Supernova Streak Trophy",
        "category": "Momentum",
        "tier": "flame",
        "icon": "flame",
        "description": "10 correct answers in a row! Unstoppable focus!",
        "how_to_unlock": "Reach a 10x correct answer streak anywhere in the app.",
    },
]
