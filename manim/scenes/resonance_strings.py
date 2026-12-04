"""All words in 'The Bridge That Fell In Step' (resonance), per language.
n* = narration: (spoken text, caption text)."""

STRINGS = {
    "en": dict(
        font="Inter", title_font="Inter", rtl=False,
        title="The Bridge That\nFell In Step", place="Broughton, England", year="1831",
        steps="left, right, left, right…",
        natural="natural frequency", random="random pushes", tiny="tiny swing",
        timed="pushes in rhythm", huge="huge swing",
        x_axis="push rhythm", y_axis="swing size", resonance="RESONANCE",
        snap="SNAP!", nobody="no one was killed", sign_place="Albert Bridge, London", sign_tr="",
        mill="Millennium Bridge, London", mill_year="2000", top_view="top view",
        sway="sideways sway", sync="walkers fall into step", dampers="+ dampers",
        tacoma="Tacoma Narrows", tacoma_year="1940", res_q="resonance?", flutter="wind-driven flutter",
        outro="maybe don't march.",
        n1=("In 1831, seventy-four soldiers marched across a bridge near Manchester, England. Then the bridge collapsed.",
            "In 1831, 74 soldiers marched across a bridge near Manchester. Then it collapsed."),
        n2=("The culprit? Their footsteps, all landing in perfect rhythm.",) * 2,
        n3=("Every structure has a natural frequency: a rhythm it likes to sway at. Just like a swing.",) * 2,
        n4=("Push a swing at random, and not much happens. But push it in time with its rhythm, "
            "and every push adds to the last.",) * 2,
        n5=("That's resonance. Small pushes, perfectly timed, can build into huge motion.",) * 2,
        n6=("The soldiers' steps matched the bridge's rhythm. It bounced harder and harder, until a weak bolt snapped.",) * 2,
        n7=("No one was killed. But the British Army changed its rules: troops must break step on bridges. "
            "Some bridges still carry the sign.",
            "No one was killed, but troops were ordered to break step on bridges."),
        n8=("And it still happens. In 2000, London's brand-new Millennium Bridge began swaying sideways on opening day.",
            "In 2000, London's new Millennium Bridge swayed sideways on opening day."),
        n9=("As it swayed, thousands of walkers unconsciously fell into step with it, which made it sway even more. "
            "It closed two days later, and was fixed with dampers.",
            "Walkers fell into step with the sway, making it worse. It closed after 2 days and got dampers."),
        n10=("By the way, the famous Tacoma Narrows collapse is often blamed on resonance. "
             "It was actually wind-driven flutter. A story for another day.",
             "Tacoma Narrows, 1940? Often blamed on resonance, but it was wind-driven flutter."),
        n11=("So next time you cross a bridge with friends, maybe don't march. This is The Science Lantern.",
             "So next time you cross a bridge with friends... maybe don't march."),
    ),
    "ar": dict(
        font="Tajawal", title_font="Tajawal", rtl=True,
        title="الجسر الذي\nأسقطته الخطوات", place="بروتون، إنجلترا", year="1831",
        steps="يسار، يمين، يسار، يمين…",
        natural="التردد الطبيعي", random="دفعات عشوائية", tiny="تأرجح صغير",
        timed="دفعات على الإيقاع", huge="تأرجح هائل",
        x_axis="إيقاع الدفع", y_axis="حجم التأرجح", resonance="الرنين",
        snap="طَق!", nobody="لم يُقتل أحد", sign_place="جسر ألبرت، لندن",
        sign_tr="«على الضباط قادة الجنود كسر الخطوة\nعند عبور هذا الجسر»",
        mill="جسر الألفية، لندن", mill_year="2000", top_view="منظر من الأعلى",
        sway="تمايل جانبي", sync="المشاة يتزامنون مع التمايل", dampers="+ مخمّدات",
        tacoma="جسر تاكوما", tacoma_year="1940", res_q="رنين؟", flutter="رفرفة بفعل الرياح",
        outro="ربما… لا تمشوا\nبخطوة عسكرية.",
        n1=("عام ألف وثمانمئة وواحد وثلاثين، عبر أربعة وسبعون جنديًا جسرًا في إنجلترا... ثم انهار الجسر.",
            "عام 1831، عبر 74 جنديًا جسرًا في إنجلترا... ثم انهار الجسر."),
        n2=("والسبب؟ خطواتهم... كلها تضرب الأرض على الإيقاع نفسه.",) * 2,
        n3=("لكل منشأة تردد طبيعي: إيقاع تحب أن تتأرجح به، مثل الأرجوحة.",) * 2,
        n4=("ادفع الأرجوحة عشوائيًا، ولن يحدث الكثير. لكن ادفعها على إيقاعها، وستكبر حركتها مع كل دفعة.",) * 2,
        n5=("هذا هو الرنين: دفعات صغيرة، في توقيت مثالي، تصنع حركة هائلة.",) * 2,
        n6=("وقع خطوات الجنود طابق إيقاع الجسر، فأخذ يهتز أكثر فأكثر، حتى انكسر برغي ضعيف.",) * 2,
        n7=("لم يُقتل أحد، لكن الجيش البريطاني أمر جنوده بكسر الخطوة عند عبور الجسور. "
            "وما زالت بعض الجسور تحمل هذه اللافتة.",
            "لم يُقتل أحد، لكن صدر أمر للجنود بكسر الخطوة على الجسور."),
        n8=("وما زال هذا يحدث: عام ألفين، تمايل جسر الألفية في لندن جانبيًا يوم افتتاحه.",
            "عام 2000، تمايل جسر الألفية في لندن يوم افتتاحه."),
        n9=("ومع تمايله، أخذ المشاة يمشون على إيقاعه دون أن يشعروا، فزاد التمايل. "
            "أُغلق بعد يومين، وأُصلح بمخمِّدات للاهتزاز.",
            "مشى الناس على إيقاع التمايل فزاد سوءًا. أُغلق بعد يومين وأُضيفت مخمّدات."),
        n10=("أما انهيار جسر تاكوما الشهير، فيُنسب غالبًا إلى الرنين، "
             "لكن سببه الحقيقي رفرفة تسببها الرياح. وتلك قصة أخرى.",
             "جسر تاكوما 1940؟ يُنسب للرنين، لكن سببه الرفرفة بفعل الرياح."),
        n11=("لذلك، إن عبرت جسرًا مع أصدقائك... فلا تمشوا بخطوة عسكرية!",) * 2,
    ),
}
