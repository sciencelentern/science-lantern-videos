"""Words for 'Al-Andalus: 800 Years in 8 Minutes', English and Arabic.
Each beat: (spoken text, caption). Dates and claims follow the sources in the outro;
where medieval chroniclers may exaggerate, the script says "said to" / "according to".
"""

STRINGS = {
    "en": dict(
        font="Inter", title_font="Inter", rtl=False,
        title="AL-ANDALUS", subtitle="800 years in 8 minutes",
        ch=["711: Across the strait", "756: The prince who escaped", "929: A caliphate in the West",
            "The age of knowledge", "1031: Cracks appear", "Granada and the Alhambra", "1492: The last sigh", "The legacy"],
        gib="Jabal Tariq", gib2="Gibraltar", tariq="Tariq ibn Ziyad", guadalete="Battle of Guadalete, 711",
        damascus="Damascus", cordoba="Córdoba", toledo="Toledo", seville="Seville", granada="Granada", zaragoza="Zaragoza",
        escape="750: the Umayyads are overthrown", years="5 years on the run",
        emirate="756: Emirate of Córdoba", mosque="Great Mosque begun, 785",
        palm="“A palm tree in the middle of Rusafa…\nlike me, far from home.”", palm_src="(after Abd al-Rahman I's poem)",
        caliph="929: Abd al-Rahman III declares a caliphate", zahra="Madinat al-Zahra, from 936",
        library="Library of al-Hakam II", books="said to hold ~400,000 books",
        firnas="Abbas ibn Firnas, c. 875", tail="forgot the tail!",
        zahrawi="al-Zahrawi: 200+ surgical tools", rushd="Ibn Rushd (Averroes)", maimo="Maimonides",
        toledo_tr="Toledo: Arabic → Latin", almagest="Ptolemy's Almagest, translated 1175",
        crops="rice · citrus · sugarcane", noria="waterwheels (norias)",
        words_t="Spanish words from Arabic",
        taifas="taifas: rival kingdoms", toledo_fall="1085: Toledo falls", navas="1212: Las Navas de Tolosa",
        cities_fall="1236 Córdoba · 1248 Seville", nasrid="1238–1492: Nasrid Granada", motto_tr="“There is no victor but God”",
        siege="1491: the siege", surrender="2 January 1492", keys="Muhammad XII hands over the keys", sigh="“The Moor's Last Sigh” (legend)",
        legacy=["books & science", "architecture", "words", "food & farming"],
        approx="borders approximate",
        n0=("Imagine a city in Europe, a thousand years ago, where libraries held hundreds of thousands of books, where "
            "scholars studied the stars and the human body, and where three faiths lived side by side. This is the story of "
            "al-Andalus: eight hundred years, in eight minutes.",
            "A city in Europe, 1,000 years ago: huge libraries, scholars, three faiths side by side. This is al-Andalus."),
        n1=("It begins in the year seven hundred and eleven. A commander named Tariq ibn Ziyad crosses the narrow strait "
            "from Africa into Spain. He lands at a great rock that still carries his name: Jabal Tariq, the mountain of "
            "Tariq. Today we call it Gibraltar.",
            "711: Tariq ibn Ziyad crosses from Africa into Spain. The rock he lands at: Jabal Tariq, today's Gibraltar."),
        n2=("At the Battle of Guadalete, the Visigothic king is defeated, and within a few years, most of the peninsula is "
            "under Muslim rule. The Arabs call this land al-Andalus.",
            "At the Battle of Guadalete, the Visigothic king falls. Within years, most of Iberia becomes al-Andalus."),
        n3=("Now, the most dramatic chapter. In seven hundred and fifty, far away in Damascus, the ruling Umayyad family is "
            "overthrown and hunted down. One young prince, Abd al-Rahman, escapes. According to the chronicles, he swims "
            "across the Euphrates river, while his younger brother is caught.",
            "750: the Umayyads are overthrown in Damascus. Prince Abd al-Rahman escapes, swimming across the Euphrates."),
        n4=("For five years he is on the run, across the deserts of North Africa. Then he crosses to Spain, and in seven "
            "hundred and fifty-six, he becomes emir of Córdoba. A refugee has become a ruler.",
            "After 5 years on the run across North Africa, he crosses to Spain and becomes emir of Córdoba in 756."),
        n5=("Homesick, he planted a palm tree, and wrote a poem to it: a palm far from the land of palms, just like him, far "
            "from home. And in seven hundred and eighty-five, he began the Great Mosque of Córdoba, with its forest of "
            "red and white arches.",
            "Homesick, he wrote a poem to a palm tree far from home. In 785 he began the Great Mosque of Córdoba."),
        n6=("In nine hundred and twenty-nine, his descendant Abd al-Rahman the Third declares himself caliph. Córdoba becomes "
            "one of the largest and richest cities in Europe. Near it rises a whole palace city: Madinat al-Zahra.",
            "929: Abd al-Rahman III declares a caliphate. Córdoba becomes one of Europe's largest cities."),
        n7=("His son, al-Hakam the Second, loves books. His library is said to have held around four hundred thousand "
            "volumes, at a time when most libraries in Europe held a few hundred.",
            "al-Hakam II's library is said to have held ~400,000 books, when most European libraries had a few hundred."),
        n8=("This is the age of knowledge. Around eight seventy-five, according to later chroniclers, the inventor Abbas ibn "
            "Firnas built wings, leapt from a height, and glided through the air. The landing went badly. He admitted he had "
            "forgotten one thing: a tail, like birds use to land.",
            "c. 875: Abbas ibn Firnas built wings and glided. The landing went badly: he'd forgotten a tail."),
        n9=("The surgeon al-Zahrawi wrote an encyclopedia of medicine, describing more than two hundred surgical instruments. "
            "The philosopher Ibn Rushd wrote famous commentaries on Aristotle. And the Jewish scholar Maimonides was born in "
            "Córdoba.",
            "al-Zahrawi described 200+ surgical tools. Ibn Rushd explained Aristotle. Maimonides was born in Córdoba."),
        n10=("Muslims, Christians, and Jews lived side by side. Not always in peace, but often learning from each other. "
             "In Toledo, translators turned Arabic books into Latin, like Ptolemy's great book on astronomy in eleven "
             "seventy-five. Through them, ancient and Arabic science flowed into the rest of Europe.",
             "Three faiths, often learning from each other. In Toledo, Arabic books were translated into Latin for Europe."),
        n11=("Life changed in the fields too. Farmers spread crops like rice, citrus, and sugarcane, watered by great "
             "waterwheels. And the language changed: Spanish still has thousands of words from Arabic. Aceite, from az-zayt, "
             "oil. Azúcar, from as-sukkar, sugar. And ojalá, from law sha' Allah: if God wills.",
             "Rice, citrus and sugarcane spread. Spanish kept thousands of Arabic words: aceite, azúcar, ojalá."),
        n12=("But golden ages don't last forever. In ten thirty-one, the caliphate collapses into rival little kingdoms, the "
             "taifas, often fighting each other. In the north, the Christian kingdoms grow stronger. In ten eighty-five, "
             "Toledo falls.",
             "1031: the caliphate breaks into rival taifa kingdoms. The Christian north grows stronger. 1085: Toledo falls."),
        n13=("Armies from North Africa, the Almoravids and then the Almohads, come to help, and take over. But in twelve "
             "twelve, at Las Navas de Tolosa, the Almohads suffer a crushing defeat. Córdoba falls in twelve thirty-six, "
             "Seville in twelve forty-eight.",
             "Almoravids, then Almohads, take over. 1212: defeat at Las Navas de Tolosa. Córdoba falls 1236, Seville 1248."),
        n14=("Only one kingdom remains: Granada, ruled by the Nasrid dynasty for two and a half centuries. Here they build "
             "the Alhambra, a palace of gardens, water, and endless geometric patterns. On its walls, again and again, their "
             "motto: there is no victor but God.",
             "Only Nasrid Granada remains. They build the Alhambra. Its walls repeat their motto: no victor but God."),
        n15=("In fourteen ninety-one, the armies of Ferdinand and Isabella besiege Granada. On the second of January, fourteen "
             "ninety-two, the last sultan, Muhammad the Twelfth, hands over the keys of the city. Al-Andalus is over.",
             "1491: Ferdinand and Isabella besiege Granada. On 2 January 1492, Muhammad XII hands over the keys."),
        n16=("Legend says that as he rode away, he turned for one last look at Granada, and sighed. The mountain pass is still "
             "called the Moor's Last Sigh.",
             "Legend says he turned for one last look, and sighed. The pass is still called the Moor's Last Sigh."),
        n17=("But al-Andalus never really disappeared. It lives on in translated books that helped wake up European science, "
             "in arches and gardens, in the food on our tables, and in the words we speak. Eight hundred years, still glowing. "
             "This is The Science Lantern.",
             "Al-Andalus lives on: in books, arches and gardens, food, and words. 800 years, still glowing."),
    ),
    "ar": dict(
        font="Tajawal", title_font="Tajawal", rtl=True,
        title="الأندلس", subtitle="ثمانمئة عام في ثماني دقائق",
        ch=["711: عبور المضيق", "756: الأمير الهارب", "929: خلافة في الغرب", "عصر المعرفة",
            "1031: بداية التصدّع", "غرناطة والحمراء", "1492: الزفرة الأخيرة", "الإرث"],
        gib="جبل طارق", gib2="Gibraltar", tariq="طارق بن زياد", guadalete="معركة وادي لكة، 711",
        damascus="دمشق", cordoba="قرطبة", toledo="طليطلة", seville="إشبيلية", granada="غرناطة", zaragoza="سرقسطة",
        escape="750: سقوط الدولة الأموية", years="خمس سنوات من الهروب",
        emirate="756: إمارة قرطبة", mosque="بدء بناء المسجد الجامع، 785",
        palm="«تبدّت لنا وسط الرصافة نخلةٌ\nتناءت بأرض الغرب عن بلد النخلِ»", palm_src="(عبد الرحمن الداخل)",
        caliph="929: عبد الرحمن الناصر يعلن الخلافة", zahra="مدينة الزهراء، منذ 936",
        library="مكتبة الحكم الثاني", books="يُقال إنها ضمّت نحو 400 ألف كتاب",
        firnas="عباس بن فرناس، نحو 875", tail="نسي الذيل!",
        zahrawi="الزهراوي: أكثر من 200 أداة جراحية", rushd="ابن رشد", maimo="موسى بن ميمون",
        toledo_tr="طليطلة: من العربية إلى اللاتينية", almagest="المجسطي لبطليموس، تُرجم 1175",
        crops="الأرز · الحمضيات · قصب السكر", noria="النواعير",
        words_t="كلمات إسبانية من أصل عربي",
        taifas="ملوك الطوائف", toledo_fall="1085: سقوط طليطلة", navas="1212: معركة العقاب",
        cities_fall="1236 قرطبة · 1248 إشبيلية", nasrid="1238–1492: غرناطة بني نصر", motto_tr="«ولا غالب إلا الله»",
        siege="1491: الحصار", surrender="2 يناير 1492", keys="أبو عبد الله محمد الثاني عشر يسلّم المفاتيح", sigh="«زفرة العربي الأخيرة» (أسطورة)",
        legacy=["الكتب والعلوم", "العمارة", "الكلمات", "الطعام والزراعة"],
        approx="الحدود تقريبية",
        n0=("تخيّل مدينة في أوروبا قبل ألف عام، مكتباتها تضمّ مئات الآلاف من الكتب، وعلماؤها يدرسون النجوم وجسم الإنسان، "
            "وتعيش فيها ثلاثة أديان جنبًا إلى جنب. هذه قصة الأندلس: ثمانمئة عام، في ثماني دقائق.",
            "مدينة في أوروبا قبل ألف عام: مكتبات ضخمة، علماء، وثلاثة أديان جنبًا إلى جنب. هذه قصة الأندلس."),
        n1=("تبدأ القصة عام سبعمئة وأحد عشر. يعبر القائد طارق بن زياد المضيق الضيّق من إفريقيا إلى إسبانيا، وينزل عند صخرة "
            "عظيمة ما زالت تحمل اسمه: جبل طارق.",
            "عام 711 يعبر طارق بن زياد المضيق إلى إسبانيا، وينزل عند الصخرة التي تحمل اسمه: جبل طارق."),
        n2=("في معركة وادي لكة يُهزم ملك القوط الغربيين، وخلال سنوات قليلة تصبح معظم شبه الجزيرة تحت الحكم الإسلامي. "
            "ويسمّي العرب هذه الأرض: الأندلس.",
            "في معركة وادي لكة يُهزم ملك القوط، وخلال سنوات تصبح معظم شبه الجزيرة: الأندلس."),
        n3=("والآن، أكثر فصول القصة إثارة. عام سبعمئة وخمسين، بعيدًا في دمشق، تسقط الدولة الأموية ويُطارَد أبناؤها. "
            "لكن أميرًا شابًا اسمه عبد الرحمن ينجو. وتروي الأخبار أنه عبر نهر الفرات سباحةً، بينما أُمسك بأخيه الأصغر.",
            "عام 750 تسقط الدولة الأموية في دمشق. وينجو الأمير عبد الرحمن عابرًا نهر الفرات سباحةً."),
        n4=("خمس سنوات قضاها هاربًا عبر صحارى شمال إفريقيا. ثم عبر إلى الأندلس، وفي عام سبعمئة وستة وخمسين أصبح أمير قرطبة. "
            "لاجئ أصبح حاكمًا، ولُقّب بعبد الرحمن الداخل.",
            "بعد خمس سنوات من الهروب عبر شمال إفريقيا، يصبح أمير قرطبة عام 756: عبد الرحمن الداخل."),
        n5=("وحين اشتاق إلى وطنه، زرع نخلة وكتب لها شعرًا: نخلة بعيدة عن أرض النخيل، مثله تمامًا. وفي عام سبعمئة وخمسة "
            "وثمانين بدأ بناء المسجد الجامع في قرطبة، بغابة أقواسه الحمراء والبيضاء.",
            "كتب شعرًا لنخلة غريبة مثله. وعام 785 بدأ بناء مسجد قرطبة الجامع بأقواسه الحمراء والبيضاء."),
        n6=("وفي عام تسعمئة وتسعة وعشرين، يعلن أحد أحفاده، عبد الرحمن الناصر، نفسه خليفة. وتصبح قرطبة من أكبر مدن أوروبا "
            "وأغناها، وتنشأ قربها مدينة قصور كاملة: مدينة الزهراء.",
            "عام 929 يعلن عبد الرحمن الناصر الخلافة، وتصبح قرطبة من أكبر مدن أوروبا."),
        n7=("أما ابنه الحكم الثاني فكان عاشقًا للكتب، ويُقال إن مكتبته ضمّت نحو أربعمئة ألف مجلد، في زمن كانت فيه معظم "
            "مكتبات أوروبا لا تتجاوز بضع مئات.",
            "يُقال إن مكتبة الحكم الثاني ضمّت نحو 400 ألف مجلد، حين كانت مكتبات أوروبا بضع مئات."),
        n8=("إنه عصر المعرفة. ونحو عام ثمانمئة وخمسة وسبعين، كما يروي المؤرخون لاحقًا، صنع المخترع عباس بن فرناس جناحين، "
            "وقفز من مكان مرتفع، وطار مسافة في الهواء. لكن الهبوط كان سيئًا، فقد نسي شيئًا واحدًا: ذيلًا، كالذي تهبط به الطيور.",
            "نحو 875 صنع عباس بن فرناس جناحين وطار. لكن الهبوط كان سيئًا: لقد نسي الذيل!"),
        n9=("ووصف الجرّاح الزهراوي في موسوعته الطبية أكثر من مئتي أداة جراحية. وكتب الفيلسوف ابن رشد شروحه الشهيرة لأرسطو. "
            "ووُلد في قرطبة العالم اليهودي موسى بن ميمون.",
            "وصف الزهراوي أكثر من 200 أداة جراحية، وشرح ابن رشد أرسطو، ووُلد موسى بن ميمون في قرطبة."),
        n10=("عاش المسلمون والمسيحيون واليهود جنبًا إلى جنب، ليس دائمًا في سلام، لكنهم تعلّموا كثيرًا من بعضهم. وفي طليطلة "
             "تُرجمت الكتب العربية إلى اللاتينية، ومنها كتاب بطليموس العظيم في الفلك عام ألف ومئة وخمسة وسبعين. وعبرهم انتقل "
             "العلم القديم والعربي إلى بقية أوروبا.",
             "في طليطلة تُرجمت الكتب العربية إلى اللاتينية، وانتقل العلم العربي إلى أوروبا."),
        n11=("وتغيّرت الحقول أيضًا: انتشر الأرز والحمضيات وقصب السكر، تسقيها النواعير الكبيرة. وتغيّرت اللغة: ففي الإسبانية "
             "آلاف الكلمات من أصل عربي. آثيتي من الزيت، وأثوكار من السكّر، وأوخالا من: لو شاء الله.",
             "انتشر الأرز والحمضيات وقصب السكر. وفي الإسبانية آلاف الكلمات العربية: الزيت، السكّر، لو شاء الله."),
        n12=("لكن العصور الذهبية لا تدوم. ففي عام ألف وواحد وثلاثين انهارت الخلافة إلى دويلات متنافسة: ملوك الطوائف، "
             "يتقاتلون فيما بينهم. وفي الشمال قويت الممالك المسيحية، وفي عام ألف وخمسة وثمانين سقطت طليطلة.",
             "عام 1031 انهارت الخلافة إلى ملوك الطوائف، وقويت الممالك المسيحية، وسقطت طليطلة عام 1085."),
        n13=("جاءت جيوش من شمال إفريقيا، المرابطون ثم الموحّدون، للنجدة، فحكموا البلاد. لكن في عام ألف ومئتين واثني عشر، "
             "في معركة العقاب، هُزم الموحّدون هزيمة ساحقة. وسقطت قرطبة عام ألف ومئتين وستة وثلاثين، وإشبيلية عام ألف "
             "ومئتين وثمانية وأربعين.",
             "جاء المرابطون ثم الموحّدون. وعام 1212 كانت هزيمة العقاب، ثم سقطت قرطبة 1236 وإشبيلية 1248."),
        n14=("لم تبقَ إلا مملكة واحدة: غرناطة، حكمها بنو نصر قرنين ونصف قرن. وهناك بنوا قصر الحمراء، بحدائقه ومياهه "
             "وزخارفه الهندسية التي لا تنتهي. وعلى جدرانه يتكرّر شعارهم: ولا غالب إلا الله.",
             "لم تبقَ إلا غرناطة بني نصر، وفيها قصر الحمراء، وعلى جدرانه: ولا غالب إلا الله."),
        n15=("وفي عام ألف وأربعمئة وواحد وتسعين حاصرت جيوش فرديناند وإيزابيلا غرناطة. وفي الثاني من يناير عام ألف وأربعمئة "
             "واثنين وتسعين، سلّم آخر سلاطينها، أبو عبد الله محمد الثاني عشر، مفاتيح المدينة. وانتهت الأندلس.",
             "حوصرت غرناطة عام 1491، وفي 2 يناير 1492 سلّم أبو عبد الله مفاتيح المدينة."),
        n16=("وتقول الأسطورة إنه حين رحل التفت ليلقي نظرة أخيرة على غرناطة، وتنهّد. وما زال ذلك الممر الجبلي يُسمّى: "
             "زفرة العربي الأخيرة.",
             "تقول الأسطورة إنه التفت نظرة أخيرة وتنهّد، وما زال الممر يُسمّى: زفرة العربي الأخيرة."),
        n17=("لكن الأندلس لم تختفِ حقًا. فهي حيّة في الكتب المترجمة التي أيقظت العلم الأوروبي، وفي الأقواس والحدائق، وفي "
             "الطعام على موائدنا، وفي الكلمات التي ننطقها. ثمانمئة عام، وما زال نورها يتوهّج.",
             "الأندلس حيّة في الكتب والأقواس والحدائق والطعام والكلمات. ثمانمئة عام، وما زال نورها يتوهّج."),
    ),
}

WORDS = [("aceite", "الزيت", "oil"), ("azúcar", "السكّر", "sugar"), ("ojalá", "لو شاء الله", "if God wills"), ("alcalde", "القاضي", "mayor")]

SOURCES = [
    "H. Kennedy, Muslim Spain and Portugal: A Political History of al-Andalus (Longman, 1996)",
    "M. R. Menocal, The Ornament of the World (Little, Brown, 2002)",
    "R. Fletcher, Moorish Spain (Univ. of California Press, 1992)",
    "J. Al-Khalili, Pathfinders: The Golden Age of Arabic Science (Allen Lane, 2010)",
    "al-Maqqari, Nafh al-Tib (17th c.): on Abbas ibn Firnas and the Córdoba library",
    "Encyclopaedia Britannica: 'al-Andalus', 'Alhambra', 'Battle of Las Navas de Tolosa'",
]
