"""All words in 'What if the Moon disappeared?', per language.
n_* = narrator, l_* = Lantern mascot: (spoken text, caption text)."""

STRINGS = {
    "en": dict(
        font="Inter", title_font="Inter",
        title="WHAT IF…?", subtitle="the Moon disappeared",
        wolves="WEREWOLVES", cancelled="CANCELLED",
        tides="tides", half="Tides: less than half", coral="the coral calendar",
        rtl=False, tilt="tilt:", steady="the Moon keeps it steady", chaos="seasons: chaos",
        brake="The Moon is slowly braking Earth's spin", gain="+0.002 s", per="per century, without the Moon",
        next="Next time:\nwhat if Earth\nstopped spinning?",
        l_hello=("Hey! Lantern here. Ready for a weird one?",) * 2,
        n_vanish=("What if, one night, the Moon just... disappeared?",) * 2,
        l_what=("Wait, what?!",) * 2,
        n_wolves=("First, the bad news. For werewolves.",) * 2,
        n_dark=("Every night would be as dark as a new moon. Only the stars would be left.",) * 2,
        l_lanterns=("Good news for lanterns, though!",) * 2,
        n_tides=("Then there's the ocean. The Moon's gravity pulls the seas into bulges, "
                 "and that's what makes most of our tides.",
                 "The Moon's gravity pulls the seas into bulges: that's most of our tides."),
        n_half=("Without it, only the Sun's pull would remain, and tides would shrink to less than half their size.",
                "Without it, only the Sun's pull remains: tides shrink to less than half."),
        n_coral=("And many corals, which time their spawning to the moonlight, would lose their calendar.",
                 "Corals that time their spawning to the moonlight would lose their calendar."),
        n_tilt=("But the biggest change is slow. The Moon keeps Earth's tilt steady. "
                "Without it, over millions of years, our planet could wobble far more, and the seasons could go wild.",
                "The Moon keeps Earth's tilt steady. Without it, over millions of years, Earth could wobble far more."),
        n_day=("On the bright side, the Moon has been slowly braking Earth's spin. "
               "Without it, days would stop getting longer, by about two milliseconds every century.",
               "Bright side: without the Moon's brake, days stop getting longer, by about 2 ms per century."),
        l_worth=("Wow. Worth it.",) * 2,
        n_outro=("So, let's keep the Moon. Next time: what if Earth stopped spinning? This is The Science Lantern.",
                 "So, let's keep the Moon. Next time: what if Earth stopped spinning?"),
    ),
    # rtl=True: label/number pairs are laid out right-to-left as separate Text objects,
    # which avoids bidi surprises such as "23°" rendering as "°23".
    "ar": dict(
        font="Noto Sans Arabic", title_font="Noto Kufi Arabic",
        title="ماذا لو…؟", subtitle="اختفى القمر",
        wolves="المستذئبون", cancelled="أُلغي!",
        tides="المدّ والجزر", half="المدّ: أقل من النصف", coral="تقويم المرجان",
        rtl=True, tilt="الميل:", steady="القمر يُبقيه ثابتًا", chaos="الفصول: فوضى!",
        brake="القمر يكبح دوران الأرض ببطء", gain="+0.002", per="ثانية كل قرن، بدون القمر",
        next="في الحلقة القادمة:\nماذا لو توقفت\nالأرض عن الدوران؟",
        l_hello=("مرحبًا! أنا الفانوس. مستعدون لسؤال غريب؟",) * 2,
        n_vanish=("ماذا لو اختفى القمر فجأة، في ليلة من الليالي؟",) * 2,
        l_what=("ماذا؟! لحظة!",) * 2,
        n_wolves=("أولًا، الخبر السيئ... للمستذئبين.",) * 2,
        n_dark=("ستصبح كل ليلة مظلمة كليلة المحاق، ولن يبقى إلا النجوم.",) * 2,
        l_lanterns=("لكنه خبر رائع للفوانيس!",) * 2,
        n_tides=("جاذبية القمر تشدّ مياه البحار فتنتفخ، وهذا سبب معظم المدّ والجزر.",) * 2,
        n_half=("وبدونه، يبقى جذب الشمس وحده، فيصغر المدّ إلى أقل من النصف.",) * 2,
        n_coral=("والمرجان الذي يتكاثر على إيقاع ضوء القمر سيفقد تقويمه.",) * 2,
        n_tilt=("والأهم: القمر يثبّت ميل الأرض. وبدونه، وعلى مدى ملايين السنين، "
                "قد تتمايل الأرض بشدة، وتصبح الفصول فوضى.",) * 2,
        n_day=("والجانب المشرق؟ القمر يكبح دوران الأرض. وبدونه، يتوقف اليوم عن الطول، "
               "بحوالي ميلي ثانيتين كل قرن.",
               "والجانب المشرق؟ بدون كبح القمر، يتوقف اليوم عن الطول بنحو ميلي ثانيتين كل قرن."),
        l_worth=("واو... صفقة رابحة فعلًا.",) * 2,
        n_outro=("إذن، لنحتفظ بالقمر. في الحلقة القادمة: ماذا لو توقفت الأرض عن الدوران؟",) * 2,
    ),
}
