"""
YEAR 4 — FRENCH MID-YEAR EXAMINATION PRACTICE PAPER BOOKLET
5 Complete Examination Papers • 40 Marks Each • All Official Question Formats:
  Section 1: Multiple Choice (8 marks)
  Section 2: True or False — Reading & Visual Colour Check (6 marks)
  Section 3: Matching (7 marks)
  Section 4: Circle the Correct Spelling (6 marks)
  Section 5: Sentence Ordering (5 marks)
  Section 6: Fill in the Blanks (6 marks)
  Section 7: Short French Writing (2 marks)
Total = 40 Marks per paper.
"""

EXAM_PAPERS = [
    # =========================================================================
    # PAPER 1 — Foundation & Confidence
    # =========================================================================
    {
        "id": "paper1",
        "number": 1,
        "title": "Paper 1: Foundation & Confidence",
        "focus": "Foundation & Confidence",
        "total_marks": 40,
        "pass_marks": 22,
        "sec1_mc": [
            {"id": "p1_s1_1", "q": "1. What does 'Bonjour' mean?", "options": ["Good night", "Hello / Good morning", "Goodbye"], "answer": "Hello / Good morning"},
            {"id": "p1_s1_2", "q": "2. What colour is 'jaune'?", "options": ["Green", "Brown", "Yellow"], "answer": "Yellow"},
            {"id": "p1_s1_3", "q": "3. What does 'Quel âge as-tu ?' mean?", "options": ["What is your name?", "How old are you?", "When is your birthday?"], "answer": "How old are you?"},
            {"id": "p1_s1_4", "q": "4. Which number is 'huit'?", "options": ["7", "8", "9"], "answer": "8"},
            {"id": "p1_s1_5", "q": "5. Which day of the week is 'jeudi'?", "options": ["Tuesday", "Thursday", "Friday"], "answer": "Thursday"},
            {"id": "p1_s1_6", "q": "6. Which month is 'avril'?", "options": ["August", "March", "April"], "answer": "April"},
            {"id": "p1_s1_7", "q": "7. How do you say 'Goodbye' in French?", "options": ["Au revoir", "Bonsoir", "Salut"], "answer": "Au revoir"},
            {"id": "p1_s1_8", "q": "8. What colour is 'noir'?", "options": ["White", "Black", "Grey"], "answer": "Black"},
        ],
        "sec2_tf": [
            {"id": "p1_s2_1", "text": '"Bonjour ! Je m\'appelle Léo et j\'ai neuf ans."', "statement": "Léo is eight years old.", "answer": "FALSE", "note": "neuf = 9, not 8!"},
            {"id": "p1_s2_2", "text": '"Salut ! Ça va mal."', "statement": "This person is feeling very good.", "answer": "FALSE", "note": "mal = bad!"},
            {"id": "p1_s2_3", "text": '"Mon anniversaire, c\'est le 5 mai."', "statement": "Their birthday is on May 5th.", "answer": "TRUE", "note": "mai = May!"},
            {"id": "p1_s2_4", "text": '"La couleur est rouge."', "colour_hex": "#E53935", "colour_name": "RED", "statement": "The French sentence matches the colour box.", "answer": "TRUE", "note": "rouge = red!"},
            {"id": "p1_s2_5", "text": '"La couleur est vert."', "colour_hex": "#1E88E5", "colour_name": "BLUE", "statement": "The French sentence matches the colour box.", "answer": "FALSE", "note": "The box is BLUE (bleu), not green (vert)!"},
            {"id": "p1_s2_6", "text": '"Au revoir ! À bientôt !"', "statement": "This person is saying goodbye and see you soon.", "answer": "TRUE", "note": "Au revoir = goodbye, À bientôt = see you soon!"},
        ],
        "sec3_match": {
            "options": ["Wednesday", "Pink", "See you soon", "Sunday", "Brown", "Good evening", "Four (4)"],
            "items": [
                {"id": "p1_s3_1", "french": "1. À bientôt", "answer": "See you soon"},
                {"id": "p1_s3_2", "french": "2. marron", "answer": "Brown"},
                {"id": "p1_s3_3", "french": "3. mercredi", "answer": "Wednesday"},
                {"id": "p1_s3_4", "french": "4. rose", "answer": "Pink"},
                {"id": "p1_s3_5", "french": "5. dimanche", "answer": "Sunday"},
                {"id": "p1_s3_6", "french": "6. quatre", "answer": "Four (4)"},
                {"id": "p1_s3_7", "french": "7. Bonsoir", "answer": "Good evening"},
            ],
        },
        "sec4_spell": [
            {"id": "p1_s4_1", "clue": "1. 0", "options": ["zero", "zéro", "zèro"], "answer": "zéro"},
            {"id": "p1_s4_2", "clue": "2. Blue", "options": ["blue", "blew", "bleu"], "answer": "bleu"},
            {"id": "p1_s4_3", "clue": "3. February", "options": ["fevrier", "février", "febrier"], "answer": "février"},
            {"id": "p1_s4_4", "clue": "4. August", "options": ["aout", "august", "août"], "answer": "août"},
            {"id": "p1_s4_5", "clue": "5. December", "options": ["décembre", "december", "decembre"], "answer": "décembre"},
            {"id": "p1_s4_6", "clue": "6. 7", "options": ["set", "septe", "sept"], "answer": "sept"},
        ],
        "sec5_order": [
            {"id": "p1_s5_1", "label": "1.", "shuffled": ["t'appelles", "Comment", "?", "tu"], "correct": ["Comment", "tu", "t'appelles", "?"]},
            {"id": "p1_s5_2", "label": "2.", "shuffled": ["ans.", "J'ai", "neuf"], "correct": ["J'ai", "neuf", "ans."]},
            {"id": "p1_s5_3", "label": "3.", "shuffled": ["va", "très", "Ça", "bien."], "correct": ["Ça", "va", "très", "bien."]},
            {"id": "p1_s5_4", "label": "4.", "shuffled": ["anniversaire", "ton", "C'est", "?", "quand"], "correct": ["C'est", "quand", "ton", "anniversaire", "?"]},
            {"id": "p1_s5_5", "label": "5.", "shuffled": ["m'appelle", "Tom.", "Je"], "correct": ["Je", "m'appelle", "Tom."]},
        ],
        "sec6_blanks": {
            "word_bank": ["m'appelle", "vert", "ans", "samedi", "ça va", "janvier"],
            "items": [
                {"id": "p1_s6_1", "before": "1. Bonjour ! Je", "after": "Léo.", "answer": "m'appelle"},
                {"id": "p1_s6_2", "before": "2. Comment", "after": "? — Ça va bien !", "answer": "ça va"},
                {"id": "p1_s6_3", "before": "3. J'ai dix", "after": ".", "answer": "ans"},
                {"id": "p1_s6_4", "before": "4. Vendredi,", "after": ", dimanche.", "answer": "samedi"},
                {"id": "p1_s6_5", "before": "5. Grass is green. In French, green is", "after": ".", "answer": "vert"},
                {"id": "p1_s6_6", "before": "6. The first month of the year (January) is", "after": ".", "answer": "janvier"},
            ],
        },
        "sec7_writing": [
            {"id": "p1_s7_1", "prompt": "1. Write your own name in a full French sentence.", "placeholder": "e.g. Je m'appelle Adam.", "check_type": "name", "model": "Je m'appelle [Your Name]."},
            {"id": "p1_s7_2", "prompt": "2. Write your own age in a full French sentence.", "placeholder": "e.g. J'ai neuf ans.", "check_type": "age", "model": "J'ai neuf ans."},
        ],
    },
    # =========================================================================
    # PAPER 2 — Core Vocabulary & Grammar
    # =========================================================================
    {
        "id": "paper2",
        "number": 2,
        "title": "Paper 2: Core Vocabulary & Grammar",
        "focus": "Core Vocabulary & Grammar",
        "total_marks": 40,
        "pass_marks": 22,
        "sec1_mc": [
            {"id": "p2_s1_1", "q": "1. How do you say 'Good night' in French?", "options": ["Bonsoir", "Bonne nuit", "Bonjour"], "answer": "Bonne nuit"},
            {"id": "p2_s1_2", "q": "2. What does 'Comme ci, comme ça.' mean?", "options": ["Very well", "So-so / Okay", "Bad"], "answer": "So-so / Okay"},
            {"id": "p2_s1_3", "q": "3. Which number is 'cinq'?", "options": ["5", "6", "4"], "answer": "5"},
            {"id": "p2_s1_4", "q": "4. What colour is 'gris'?", "options": ["Green", "Grey", "Black"], "answer": "Grey"},
            {"id": "p2_s1_5", "q": "5. Which day comes right AFTER 'lundi'?", "options": ["mercredi", "dimanche", "mardi"], "answer": "mardi"},
            {"id": "p2_s1_6", "q": "6. Which month is 'juillet'?", "options": ["June", "July", "January"], "answer": "July"},
            {"id": "p2_s1_7", "q": "7. What does 'Salut' mean?", "options": ["Hi / Bye (informal)", "Good evening", "See you soon"], "answer": "Hi / Bye (informal)"},
            {"id": "p2_s1_8", "q": "8. What colour is 'blanc'?", "options": ["Black", "Brown", "White"], "answer": "White"},
        ],
        "sec2_tf": [
            {"id": "p2_s2_1", "text": '"Bonsoir ! Je m\'appelle Sara et j\'ai dix ans."', "statement": "Sara is 10 years old.", "answer": "TRUE", "note": "dix = 10!"},
            {"id": "p2_s2_2", "text": '"Mon anniversaire, c\'est le 3 octobre."', "statement": "Their birthday is on October 3rd.", "answer": "TRUE", "note": "octobre = October!"},
            {"id": "p2_s2_3", "text": '"Aujourd\'hui, c\'est vendredi."', "statement": "Today is Thursday.", "answer": "FALSE", "note": "vendredi = Friday, not Thursday!"},
            {"id": "p2_s2_4", "text": '"La couleur est jaune."', "colour_hex": "#FDD835", "colour_name": "YELLOW", "statement": "The French sentence matches the colour box.", "answer": "TRUE", "note": "jaune = yellow!"},
            {"id": "p2_s2_5", "text": '"La couleur est marron."', "colour_hex": "#8E24AA", "colour_name": "PURPLE", "statement": "The French sentence matches the colour box.", "answer": "FALSE", "note": "The box is PURPLE (violet), not brown (marron)!"},
            {"id": "p2_s2_6", "text": '"Deux + sept = neuf."', "statement": "This French math sum is correct (2 + 7 = 9).", "answer": "TRUE", "note": "2 + 7 = 9!"},
        ],
        "sec3_match": {
            "options": ["Goodbye", "January", "Purple", "Monday", "Three (3)", "White", "November"],
            "items": [
                {"id": "p2_s3_1", "french": "1. violet", "answer": "Purple"},
                {"id": "p2_s3_2", "french": "2. Au revoir", "answer": "Goodbye"},
                {"id": "p2_s3_3", "french": "3. janvier", "answer": "January"},
                {"id": "p2_s3_4", "french": "4. trois", "answer": "Three (3)"},
                {"id": "p2_s3_5", "french": "5. lundi", "answer": "Monday"},
                {"id": "p2_s3_6", "french": "6. blanc", "answer": "White"},
                {"id": "p2_s3_7", "french": "7. novembre", "answer": "November"},
            ],
        },
        "sec4_spell": [
            {"id": "p2_s4_1", "clue": "1. See you soon", "options": ["A bientot", "À bientôt", "À bientô"], "answer": "À bientôt"},
            {"id": "p2_s4_2", "clue": "2. How old are you?", "options": ["Quel age as-tu ?", "Quel âge as-tu ?", "Quel âje as-tu ?"], "answer": "Quel âge as-tu ?"},
            {"id": "p2_s4_3", "clue": "3. 8", "options": ["uit", "huite", "huit"], "answer": "huit"},
            {"id": "p2_s4_4", "clue": "4. October", "options": ["october", "octobre", "oktobre"], "answer": "octobre"},
            {"id": "p2_s4_5", "clue": "5. Green", "options": ["vert", "ver", "verte"], "answer": "vert"},
            {"id": "p2_s4_6", "clue": "6. July", "options": ["juilet", "juillet", "julliet"], "answer": "juillet"},
        ],
        "sec5_order": [
            {"id": "p2_s5_1", "label": "1.", "shuffled": ["m'appelle", "Je", "Adam."], "correct": ["Je", "m'appelle", "Adam."]},
            {"id": "p2_s5_2", "label": "2.", "shuffled": ["as-tu", "âge", "Quel", "?"], "correct": ["Quel", "âge", "as-tu", "?"]},
            {"id": "p2_s5_3", "label": "3.", "shuffled": ["ça", "Comment", "?", "va"], "correct": ["Comment", "ça", "va", "?"]},
            {"id": "p2_s5_4", "label": "4.", "shuffled": ["le 8 juin.", "anniversaire,", "c'est", "Mon"], "correct": ["Mon", "anniversaire,", "c'est", "le 8 juin."]},
            {"id": "p2_s5_5", "label": "5.", "shuffled": ["ci,", "comme", "Comme", "ça."], "correct": ["Comme", "ci,", "comme", "ça."]},
        ],
        "sec6_blanks": {
            "word_bank": ["Bonjour", "anniversaire", "neuf", "bleu", "dimanche", "décembre"],
            "items": [
                {"id": "p2_s6_1", "before": "1.", "after": "! Comment tu t'appelles ?", "answer": "Bonjour"},
                {"id": "p2_s6_2", "before": "2. C'est quand ton", "after": "?", "answer": "anniversaire"},
                {"id": "p2_s6_3", "before": "3. Six, sept, huit,", "after": ", dix !", "answer": "neuf"},
                {"id": "p2_s6_4", "before": "4. The sky is blue. In French, blue is", "after": ".", "answer": "bleu"},
                {"id": "p2_s6_5", "before": "5. The last day of the week (Sunday) is", "after": ".", "answer": "dimanche"},
                {"id": "p2_s6_6", "before": "6. The last month of the year (December) is", "after": ".", "answer": "décembre"},
            ],
        },
        "sec7_writing": [
            {"id": "p2_s7_1", "prompt": "1. Answer this question in French: Comment ça va ?", "placeholder": "e.g. Ça va très bien.", "check_type": "feeling", "model": "Ça va bien. / Ça va très bien. / Comme ci, comme ça."},
            {"id": "p2_s7_2", "prompt": "2. Write your birthday in a full French sentence.", "placeholder": "e.g. Mon anniversaire, c'est le 5 mai.", "check_type": "birthday", "model": "Mon anniversaire, c'est le [day] [month]."},
        ],
    },
    # =========================================================================
    # PAPER 3 — Days, Months & Accents Focus
    # =========================================================================
    {
        "id": "paper3",
        "number": 3,
        "title": "Paper 3: Days, Months & Accents Focus",
        "focus": "Days, Months & Accents Focus",
        "total_marks": 40,
        "pass_marks": 22,
        "sec1_mc": [
            {"id": "p3_s1_1", "q": "1. What does 'Ça va très bien.' mean?", "options": ["I feel bad", "I feel very good", "So-so"], "answer": "I feel very good"},
            {"id": "p3_s1_2", "q": "2. Which month is 'mars'?", "options": ["May", "March", "April"], "answer": "March"},
            {"id": "p3_s1_3", "q": "3. Which number is 'six'?", "options": ["6", "7", "10"], "answer": "6"},
            {"id": "p3_s1_4", "q": "4. What colour is 'orange'?", "options": ["Red", "Orange", "Pink"], "answer": "Orange"},
            {"id": "p3_s1_5", "q": "5. Which day of the week is 'vendredi'?", "options": ["Wednesday", "Thursday", "Friday"], "answer": "Friday"},
            {"id": "p3_s1_6", "q": "6. What does 'Comment tu t'appelles ?' mean?", "options": ["How are you?", "What is your name?", "How old are you?"], "answer": "What is your name?"},
            {"id": "p3_s1_7", "q": "7. Which month is 'août'?", "options": ["April", "October", "August"], "answer": "August"},
            {"id": "p3_s1_8", "q": "8. What colour is 'rouge'?", "options": ["Red", "Pink", "Brown"], "answer": "Red"},
        ],
        "sec2_tf": [
            {"id": "p3_s2_1", "text": '"Salut ! Je m\'appelle Noah et j\'ai sept ans."', "statement": "Noah is 7 years old.", "answer": "TRUE", "note": "sept = 7!"},
            {"id": "p3_s2_2", "text": '"Comment ça va ? — Comme ci, comme ça."', "statement": "This person feels terrible / very bad.", "answer": "FALSE", "note": "Comme ci, comme ça = so-so / okay!"},
            {"id": "p3_s2_3", "text": '"Mon anniversaire, c\'est le 10 février."', "statement": "Their birthday is on February 10th.", "answer": "TRUE", "note": "février = February!"},
            {"id": "p3_s2_4", "text": '"La couleur est gris."', "colour_hex": "#757575", "colour_name": "GREY", "statement": "The French sentence matches the colour box.", "answer": "TRUE", "note": "gris = grey!"},
            {"id": "p3_s2_5", "text": '"La couleur est orange."', "colour_hex": "#EC407A", "colour_name": "PINK", "statement": "The French sentence matches the colour box.", "answer": "FALSE", "note": "The box is PINK (rose), not orange!"},
            {"id": "p3_s2_6", "text": '"lundi, mardi, jeudi, mercredi"', "statement": "These four days are in the correct order.", "answer": "FALSE", "note": "mercredi comes BEFORE jeudi!"},
        ],
        "sec3_match": {
            "options": ["Good night", "Tuesday", "When is your birthday?", "Zero (0)", "Green", "February", "September"],
            "items": [
                {"id": "p3_s3_1", "french": "1. zéro", "answer": "Zero (0)"},
                {"id": "p3_s3_2", "french": "2. février", "answer": "February"},
                {"id": "p3_s3_3", "french": "3. mardi", "answer": "Tuesday"},
                {"id": "p3_s3_4", "french": "4. vert", "answer": "Green"},
                {"id": "p3_s3_5", "french": "5. Bonne nuit", "answer": "Good night"},
                {"id": "p3_s3_6", "french": "6. C'est quand ton anniversaire ?", "answer": "When is your birthday?"},
                {"id": "p3_s3_7", "french": "7. septembre", "answer": "September"},
            ],
        },
        "sec4_spell": [
            {"id": "p3_s4_1", "clue": "1. How are you?", "options": ["Comment ca va ?", "Coment ça va ?", "Comment ça va ?"], "answer": "Comment ça va ?"},
            {"id": "p3_s4_2", "clue": "2. Very well", "options": ["Ça va tres bien.", "Ça va très bien.", "Ca va très bien."], "answer": "Ça va très bien."},
            {"id": "p3_s4_3", "clue": "3. White", "options": ["blan", "blank", "blanc"], "answer": "blanc"},
            {"id": "p3_s4_4", "clue": "4. November", "options": ["november", "novembre", "novambre"], "answer": "novembre"},
            {"id": "p3_s4_5", "clue": "5. 3", "options": ["troi", "trois", "trwa"], "answer": "trois"},
            {"id": "p3_s4_6", "clue": "6. Wednesday", "options": ["mercredi", "mercrudi", "mercredie"], "answer": "mercredi"},
        ],
        "sec5_order": [
            {"id": "p3_s5_1", "label": "1.", "shuffled": ["bien.", "va", "Ça"], "correct": ["Ça", "va", "bien."]},
            {"id": "p3_s5_2", "label": "2.", "shuffled": ["huit", "ans.", "J'ai"], "correct": ["J'ai", "huit", "ans."]},
            {"id": "p3_s5_3", "label": "3.", "shuffled": ["va", "ça", "Bonjour !", "?", "Comment"], "correct": ["Bonjour !", "Comment", "ça", "va", "?"]},
            {"id": "p3_s5_4", "label": "4.", "shuffled": ["c'est", "Mon", "le 4 mars.", "anniversaire,"], "correct": ["Mon", "anniversaire,", "c'est", "le 4 mars."]},
            {"id": "p3_s5_5", "label": "5.", "shuffled": ["Lina.", "Je", "m'appelle"], "correct": ["Je", "m'appelle", "Lina."]},
        ],
        "sec6_blanks": {
            "word_bank": ["Bonsoir", "quatre", "juin", "rouge", "lundi", "âge"],
            "items": [
                {"id": "p3_s6_1", "before": "1.", "after": "! (You say this in the evening.)", "answer": "Bonsoir"},
                {"id": "p3_s6_2", "before": "2. Deux, trois,", "after": ", cinq.", "answer": "quatre"},
                {"id": "p3_s6_3", "before": "3. Mai,", "after": ", juillet.", "answer": "juin"},
                {"id": "p3_s6_4", "before": "4. A strawberry is red. In French, red is", "after": ".", "answer": "rouge"},
                {"id": "p3_s6_5", "before": "5. The first day of the school week (Monday) is", "after": ".", "answer": "lundi"},
                {"id": "p3_s6_6", "before": "6. Quel", "after": "as-tu ?", "answer": "âge"},
            ],
        },
        "sec7_writing": [
            {"id": "p3_s7_1", "prompt": '1. Translate into French: "Hello! My name is Max."', "placeholder": "e.g. Bonjour ! Je m'appelle Max.", "check_type": "exact_keywords", "keywords": ["bonjour", "m'appelle", "max"], "model": "Bonjour ! Je m'appelle Max."},
            {"id": "p3_s7_2", "prompt": '2. Translate into French: "Goodbye! See you soon!"', "placeholder": "e.g. Au revoir ! À bientôt !", "check_type": "exact_keywords", "keywords": ["au revoir", "bient"], "model": "Au revoir ! À bientôt !"},
        ],
    },
    # =========================================================================
    # PAPER 4 — Silent Letters & Reading Challenge
    # =========================================================================
    {
        "id": "paper4",
        "number": 4,
        "title": "Paper 4: Silent Letters & Reading Challenge",
        "focus": "Silent Letters & Reading Challenge",
        "total_marks": 40,
        "pass_marks": 22,
        "sec1_mc": [
            {"id": "p4_s1_1", "q": "1. Which number is 'un'?", "options": ["1", "0", "2"], "answer": "1"},
            {"id": "p4_s1_2", "q": "2. Which day of the week is 'dimanche'?", "options": ["Saturday", "Sunday", "Monday"], "answer": "Sunday"},
            {"id": "p4_s1_3", "q": "3. What colour is 'violet'?", "options": ["Blue", "Pink", "Purple"], "answer": "Purple"},
            {"id": "p4_s1_4", "q": "4. Which month is 'décembre'?", "options": ["November", "December", "September"], "answer": "December"},
            {"id": "p4_s1_5", "q": "5. What does 'Ça va mal.' mean?", "options": ["I'm doing great", "I'm doing okay", "I'm not doing well / Bad"], "answer": "I'm not doing well / Bad"},
            {"id": "p4_s1_6", "q": "6. Which number is 'trois'?", "options": ["2", "3", "4"], "answer": "3"},
            {"id": "p4_s1_7", "q": "7. Which month is 'juin'?", "options": ["June", "July", "January"], "answer": "June"},
            {"id": "p4_s1_8", "q": "8. What colour is 'marron'?", "options": ["Black", "Brown", "Red"], "answer": "Brown"},
        ],
        "sec2_tf": [
            {"id": "p4_s2_1", "text": '"Bonjour ! Je m\'appelle Maya et j\'ai six ans."', "statement": "Maya is 9 years old.", "answer": "FALSE", "note": "six = 6, not 9!"},
            {"id": "p4_s2_2", "text": '"Mon anniversaire, c\'est le 2 août."', "statement": "Their birthday is on August 2nd.", "answer": "TRUE", "note": "août = August!"},
            {"id": "p4_s2_3", "text": '"Bonne nuit !"', "statement": "You say this when you arrive at school in the morning.", "answer": "FALSE", "note": "Bonne nuit = Good night (bedtime)!"},
            {"id": "p4_s2_4", "text": '"La couleur est noir."', "colour_hex": "#212121", "colour_name": "BLACK", "statement": "The French sentence matches the colour box.", "answer": "TRUE", "note": "noir = black!"},
            {"id": "p4_s2_5", "text": '"La couleur est rouge."', "colour_hex": "#43A047", "colour_name": "GREEN", "statement": "The French sentence matches the colour box.", "answer": "FALSE", "note": "The box is GREEN (vert), not red (rouge)!"},
            {"id": "p4_s2_6", "text": '"Cinq + cinq = dix."', "statement": "This French math sum is correct (5 + 5 = 10).", "answer": "TRUE", "note": "5 + 5 = 10!"},
        ],
        "sec3_match": {
            "options": ["May", "Yellow", "How old are you?", "Hi / Bye (informal)", "Eight (8)", "Saturday", "October"],
            "items": [
                {"id": "p4_s3_1", "french": "1. huit", "answer": "Eight (8)"},
                {"id": "p4_s3_2", "french": "2. mai", "answer": "May"},
                {"id": "p4_s3_3", "french": "3. samedi", "answer": "Saturday"},
                {"id": "p4_s3_4", "french": "4. jaune", "answer": "Yellow"},
                {"id": "p4_s3_5", "french": "5. Salut", "answer": "Hi / Bye (informal)"},
                {"id": "p4_s3_6", "french": "6. Quel âge as-tu ?", "answer": "How old are you?"},
                {"id": "p4_s3_7", "french": "7. octobre", "answer": "October"},
            ],
        },
        "sec4_spell": [
            {"id": "p4_s4_1", "clue": "1. Brown", "options": ["maron", "marron", "maroon"], "answer": "marron"},
            {"id": "p4_s4_2", "clue": "2. September", "options": ["september", "septembre", "setembre"], "answer": "septembre"},
            {"id": "p4_s4_3", "clue": "3. 2", "options": ["deu", "deux", "deus"], "answer": "deux"},
            {"id": "p4_s4_4", "clue": "4. Grey", "options": ["gri", "grey", "gris"], "answer": "gris"},
            {"id": "p4_s4_5", "clue": "5. Hi / Bye", "options": ["Salu", "Salut", "Salute"], "answer": "Salut"},
            {"id": "p4_s4_6", "clue": "6. April", "options": ["april", "avrile", "avril"], "answer": "avril"},
        ],
        "sec5_order": [
            {"id": "p4_s5_1", "label": "1.", "shuffled": ["mal.", "Ça", "va"], "correct": ["Ça", "va", "mal."]},
            {"id": "p4_s5_2", "label": "2.", "shuffled": ["ans.", "dix", "J'ai"], "correct": ["J'ai", "dix", "ans."]},
            {"id": "p4_s5_3", "label": "3.", "shuffled": ["tu", "?", "Comment", "t'appelles"], "correct": ["Comment", "tu", "t'appelles", "?"]},
            {"id": "p4_s5_4", "label": "4.", "shuffled": ["anniversaire,", "le 6 avril.", "Mon", "c'est"], "correct": ["Mon", "anniversaire,", "c'est", "le 6 avril."]},
            {"id": "p4_s5_5", "label": "5.", "shuffled": ["à bientôt !", "revoir,", "Au"], "correct": ["Au", "revoir,", "à bientôt !"]},
        ],
        "sec6_blanks": {
            "word_bank": ["cinq", "vendredi", "rose", "février", "Bonne nuit", "bien"],
            "items": [
                {"id": "p4_s6_1", "before": "1. Trois, quatre,", "after": ", six.", "answer": "cinq"},
                {"id": "p4_s6_2", "before": "2. Jeudi,", "after": ", samedi.", "answer": "vendredi"},
                {"id": "p4_s6_3", "before": "3. A flamingo is pink. In French, pink is", "after": ".", "answer": "rose"},
                {"id": "p4_s6_4", "before": "4. Janvier,", "after": ", mars.", "answer": "février"},
                {"id": "p4_s6_5", "before": "5. It is bedtime! You say:", "after": "!", "answer": "Bonne nuit"},
                {"id": "p4_s6_6", "before": "6. Comment ça va ? — Ça va très", "after": "!", "answer": "bien"},
            ],
        },
        "sec7_writing": [
            {"id": "p4_s7_1", "prompt": "1. Answer in a full French sentence: Comment tu t'appelles ?", "placeholder": "e.g. Je m'appelle Adam.", "check_type": "name", "model": "Je m'appelle [Your Name]."},
            {"id": "p4_s7_2", "prompt": "2. Answer in a full French sentence: Quel âge as-tu ?", "placeholder": "e.g. J'ai neuf ans.", "check_type": "age", "model": "J'ai neuf ans."},
        ],
    },
    # =========================================================================
    # PAPER 5 — Final Dress Rehearsal (Full Exam Simulation)
    # =========================================================================
    {
        "id": "paper5",
        "number": 5,
        "title": "Paper 5: Final Dress Rehearsal (Full Simulation)",
        "focus": "Final Dress Rehearsal (Full Exam Simulation)",
        "total_marks": 40,
        "pass_marks": 22,
        "sec1_mc": [
            {"id": "p5_s1_1", "q": "1. What does 'À bientôt' mean?", "options": ["Good morning", "See you soon", "Good evening"], "answer": "See you soon"},
            {"id": "p5_s1_2", "q": "2. Which number is 'neuf'?", "options": ["8", "9", "10"], "answer": "9"},
            {"id": "p5_s1_3", "q": "3. Which day of the week is 'mercredi'?", "options": ["Monday", "Wednesday", "Friday"], "answer": "Wednesday"},
            {"id": "p5_s1_4", "q": "4. Which month is 'février'?", "options": ["January", "February", "April"], "answer": "February"},
            {"id": "p5_s1_5", "q": "5. What colour is 'bleu'?", "options": ["Blue", "White", "Black"], "answer": "Blue"},
            {"id": "p5_s1_6", "q": "6. What does 'Mon anniversaire, c'est le...' mean?", "options": ["My name is...", "My age is...", "My birthday is on..."], "answer": "My birthday is on..."},
            {"id": "p5_s1_7", "q": "7. Which number is 'sept'?", "options": ["6", "7", "8"], "answer": "7"},
            {"id": "p5_s1_8", "q": "8. Which month is 'novembre'?", "options": ["September", "October", "November"], "answer": "November"},
        ],
        "sec2_tf": [
            {"id": "p5_s2_1", "text": '"Salut ! Je m\'appelle Hugo. J\'ai neuf ans et ça va très bien."', "statement": "Hugo is 9 years old and feeling very well.", "answer": "TRUE", "note": "neuf = 9, très bien = very well!"},
            {"id": "p5_s2_2", "text": '"Mon anniversaire, c\'est le 7 juillet."', "statement": "Their birthday is on June 7th.", "answer": "FALSE", "note": "juillet = July, not June (juin)!"},
            {"id": "p5_s2_3", "text": '"Bonsoir !"', "statement": "You say this greeting in the evening.", "answer": "TRUE", "note": "Bonsoir = Good evening!"},
            {"id": "p5_s2_4", "text": '"La couleur est marron."', "colour_hex": "#6D4C41", "colour_name": "BROWN", "statement": "The French sentence matches the colour box.", "answer": "TRUE", "note": "marron = brown!"},
            {"id": "p5_s2_5", "text": '"La couleur est noir."', "colour_hex": "#F5F5F5", "colour_name": "WHITE", "statement": "The French sentence matches the colour box.", "answer": "FALSE", "note": "The box is WHITE (blanc), not black (noir)!"},
            {"id": "p5_s2_6", "text": '"Trois + quatre = huit."', "statement": "This French math sum is correct (3 + 4 = 8).", "answer": "FALSE", "note": "3 + 4 = 7 (sept), NOT 8 (huit)!"},
        ],
        "sec3_match": {
            "options": ["August", "Grey", "Hello / Good morning", "How are you?", "Thursday", "Ten (10)", "December"],
            "items": [
                {"id": "p5_s3_1", "french": "1. Comment ça va ?", "answer": "How are you?"},
                {"id": "p5_s3_2", "french": "2. dix", "answer": "Ten (10)"},
                {"id": "p5_s3_3", "french": "3. jeudi", "answer": "Thursday"},
                {"id": "p5_s3_4", "french": "4. août", "answer": "August"},
                {"id": "p5_s3_5", "french": "5. gris", "answer": "Grey"},
                {"id": "p5_s3_6", "french": "6. Bonjour", "answer": "Hello / Good morning"},
                {"id": "p5_s3_7", "french": "7. décembre", "answer": "December"},
            ],
        },
        "sec4_spell": [
            {"id": "p5_s4_1", "clue": "1. 0", "options": ["zèro", "zero", "zéro"], "answer": "zéro"},
            {"id": "p5_s4_2", "clue": "2. February", "options": ["février", "fevrier", "febrier"], "answer": "février"},
            {"id": "p5_s4_3", "clue": "3. August", "options": ["aout", "août", "aôut"], "answer": "août"},
            {"id": "p5_s4_4", "clue": "4. December", "options": ["decembre", "décember", "décembre"], "answer": "décembre"},
            {"id": "p5_s4_5", "clue": "5. See you soon", "options": ["À bientot", "A bientôt", "À bientôt"], "answer": "À bientôt"},
            {"id": "p5_s4_6", "clue": "6. How old are you?", "options": ["Quel âge as-tu ?", "Quel age as-tu ?", "Quelle âge as-tu ?"], "answer": "Quel âge as-tu ?"},
        ],
        "sec5_order": [
            {"id": "p5_s5_1", "label": "1.", "shuffled": ["tu", "t'appelles", "?", "Comment"], "correct": ["Comment", "tu", "t'appelles", "?"]},
            {"id": "p5_s5_2", "label": "2.", "shuffled": ["âge", "Quel", "?", "as-tu"], "correct": ["Quel", "âge", "as-tu", "?"]},
            {"id": "p5_s5_3", "label": "3.", "shuffled": ["ton", "C'est", "?", "quand", "anniversaire"], "correct": ["C'est", "quand", "ton", "anniversaire", "?"]},
            {"id": "p5_s5_4", "label": "4.", "shuffled": ["neuf", "J'ai", "ans."], "correct": ["J'ai", "neuf", "ans."]},
            {"id": "p5_s5_5", "label": "5.", "shuffled": ["le 9 novembre.", "c'est", "Mon", "anniversaire,"], "correct": ["Mon", "anniversaire,", "c'est", "le 9 novembre."]},
        ],
        "sec6_blanks": {
            "word_bank": ["Au revoir", "jeudi", "août", "violet", "neuf", "t'appelles"],
            "items": [
                {"id": "p5_s6_1", "before": "1. Comment tu", "after": "? — Je m'appelle Sam.", "answer": "t'appelles"},
                {"id": "p5_s6_2", "before": "2. Sept, huit,", "after": ", dix.", "answer": "neuf"},
                {"id": "p5_s6_3", "before": "3. Mercredi,", "after": ", vendredi.", "answer": "jeudi"},
                {"id": "p5_s6_4", "before": "4. Juillet,", "after": ", septembre.", "answer": "août"},
                {"id": "p5_s6_5", "before": "5. Grapes can be purple. In French, purple is", "after": ".", "answer": "violet"},
                {"id": "p5_s6_6", "before": "6. School is over! You tell your teacher:", "after": "!", "answer": "Au revoir"},
            ],
        },
        "sec7_writing": [
            {"id": "p5_s7_1", "prompt": "1. Write ONE full French sentence introducing your name AND age.", "placeholder": "e.g. Bonjour ! Je m'appelle Adam et j'ai neuf ans.", "check_type": "name_and_age", "model": "Bonjour ! Je m'appelle [Name] et j'ai neuf ans."},
            {"id": "p5_s7_2", "prompt": "2. Write ONE full French sentence saying when your birthday is.", "placeholder": "e.g. Mon anniversaire, c'est le 5 mai.", "check_type": "birthday", "model": "Mon anniversaire, c'est le [day] [month]."},
        ],
    },
]
