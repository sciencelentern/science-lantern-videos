"""How a mineral passport works, step by step: Arabic explainer, 16:9, for a project presentation.

    cd manim/longform
    manim -qh mineral_passport.py MineralPassportAR

Narration: Modern Standard Arabic, fully diacritized for pronunciation, read slowly (Edge ar-SA-HamedNeural).
On-screen Arabic is shown WITHOUT tashkeel (plain()). Branding: only a small logo + "O. Dabou, PhD",
added afterwards with ffmpeg (top-left), so keep the top-left corner free.
Content follows the brief "How a mineral passport works, step by step" (Dec 15, 2026) and its sources:
ITSCI brochure (Rwanda), Global Witness on ITSCI, LBMA / Metalor geoforensic passport, LBMA gold bar
security feature and Gold Bar Integrity database, BGR Analytical Fingerprint.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from manim import *
from manim_voiceover import VoiceoverScene
from edge_service import EdgeTTSService

EMOJI = Path(__file__).resolve().parents[2] / "assets" / "emoji"
TASHKEEL = re.compile("[ً-ْٰ]")
FONT = "Cairo"
BG = "#0E1726"
PANEL = "#16233A"
GOLD = "#E8B931"
TEAL = "#2EC4B6"
SKY = "#5DADE2"
CORAL = "#FF6B5B"
GREEN = "#58D68D"
CREAM = "#F5E6C8"
GREY = "#8A96A8"


def plain(s):
    return TASHKEEL.sub("", s)


# Narration (diacritized). On screen, everything goes through plain().
N = {
    "intro": "كَيْفَ نَعْرِفُ مِنْ أَيْنَ جَاءَ مَعْدِنٌ مَا؟ وَكَيْفَ نَتَأَكَّدُ أَنَّ كِيسًا مِنَ الخَامِ خَرَجَ فِعْلًا "
             "مِنَ المَنْجَمِ الَّذِي يُصَرَّحُ بِهِ؟ هَذَا هُوَ دَوْرُ جَوَازِ السَّفَرِ المَعْدِنِيِّ. لِنَرَ كَيْفَ يَعْمَلُ، خُطْوَةً بِخُطْوَةٍ.",
    "two": "أَوَّلُ فِكْرَةٍ مُهِمَّةٍ: البَصْمَةُ لَا تُطْبَعُ عَلَى المَعْدِنِ. النِّظَامُ النَّاجِحُ يَسْتَعْمِلُ هُوِيَّتَيْنِ مُخْتَلِفَتَيْنِ.",
    "tag": "الأُولَى هِيَ الوَسْمُ: خَتْمٌ مُرَقَّمٌ، أَوْ رَمْزٌ شَرِيطِيٌّ، أَوْ رَمْزُ اسْتِجَابَةٍ سَرِيعَةٍ، يُثَبَّتُ عَلَى الكِيسِ، "
           "أَوْ يُنْقَشُ عَلَى السَّبِيكَةِ. وَهُوَ يُجِيبُ عَنْ سُؤَالٍ وَاحِدٍ: أَيُّ دُفْعَةٍ هَذِهِ؟ وَأَيْنَ مَرَّتْ؟",
    "fp": "وَالثَّانِيَةُ هِيَ البَصْمَةُ الطَّبِيعِيَّةُ: كِيمْيَاءُ المَادَّةِ نَفْسِهَا، أَيِ العَنَاصِرُ النَّزْرَةُ، وَحُبَيْبَاتُ المَعَادِنِ، "
          "وَنَظَائِرُ الرَّصَاصِ. لَا تُطْبَعُ عَلَى شَيْءٍ، بَلْ تُقَاسُ فِي المُخْتَبَرِ مِنْ عَيِّنَةٍ صَغِيرَةٍ. "
          "وَهِيَ تُجِيبُ عَنْ سُؤَالٍ آخَرَ: هَلْ جَاءَتْ هَذِهِ المَادَّةُ حَقًّا مِنَ المَنْجَمِ المُصَرَّحِ بِهِ؟",
    "compare": "لِكُلٍّ مِنْهُمَا دَوْرٌ، وَالنِّظَامُ الجَيِّدُ يَحْتَاجُ إِلَيْهِمَا مَعًا. الوَسْمُ سَرِيعٌ وَرَخِيصٌ جِدًّا، يُقْرَأُ فِي ثَوَانٍ، "
               "لَكِنْ يُمْكِنُ نَسْخُهُ، أَوْ وَضْعُهُ عَلَى مَادَّةٍ مُهَرَّبَةٍ. أَمَّا البَصْمَةُ فَيَصْعُبُ تَزْوِيرُهَا، لَكِنَّهَا بَطِيئَةٌ وَمُكْلِفَةٌ، "
               "وَتَحْتَاجُ إِلَى قَاعِدَةِ بَيَانَاتٍ مَرْجِعِيَّةٍ لِكُلِّ مَنْجَمٍ. لِذَلِكَ تُسْتَعْمَلُ كَفَحْصٍ عَشْوَائِيٍّ.",
    "passport": "وَفِي التَّطْبِيقِ: الوَسْمُ يُرَافِقُ الدُّفْعَةَ عَبْرَ السِّلْسِلَةِ كُلِّهَا. وَالجَوَازُ سِجِلٌّ رَقْمِيٌّ يَحْفَظُ كُلَّ حَدَثٍ "
                "مُرْتَبِطٍ بِرَقْمِ الوَسْمِ. وَالبَصْمَةُ نَتِيجَةُ مُخْتَبَرٍ تُضَافُ إِلَى الجَوَازِ عِنْدَ أَخْذِ العَيِّنَةِ. "
                "الجَوَازُ هُوَ المَلَفُّ، وَالوَسْمُ هُوَ المِفْتَاحُ الَّذِي يَفْتَحُهُ.",
    "rw": "المِثَالُ الأَوَّلُ: القَصْدِيرُ وَالكُولْتَانُ فِي رُوَانْدَا. تَعْتَمِدُ رُوَانْدَا نِظَامَ إِتْسْكِي، وَهُوَ أَقْدَمُ نِظَامٍ يَعْمَلُ مِنْ هَذَا النَّوْعِ. "
          "فِي عَامِ أَلْفَيْنِ وَوَاحِدٍ وَعِشْرِينَ، غَطَّى أَلْفًا وَعَشَرَةَ مَوَاقِعِ تَعْدِينٍ، وَأَكْثَرَ مِنْ سِتَّةٍ وَعِشْرِينَ أَلْفَ عَامِلِ مَنَاجِمَ. "
          "وَوَسْمُهُ خَتْمٌ بْلَاسْتِيكِيٌّ مُرَقَّمٌ يُغْلَقُ عَلَى كُلِّ كِيسٍ، وَلَا يُطْبَعُ شَيْءٌ عَلَى المَعْدِنِ نَفْسِهِ.",
    "s1": "الخُطْوَةُ الأُولَى: اعْتِمَادُ المَنْجَمِ. يَتَحَقَّقُ مُفَتِّشُو وِزَارَةِ المَنَاجِمِ مِنَ التَّرْخِيصِ القَانُونِيِّ، "
          "وَمِنْ غِيَابِ الجَمَاعَاتِ المُسَلَّحَةِ، وَعَمَالَةِ الأَطْفَالِ.",
    "s2": "الثَّانِيَةُ: الوَسْمُ فِي المَنْجَمِ. يُسَجِّلُ عَوْنٌ حُكُومِيٌّ الوَزْنَ، وَنَوْعَ المَعْدِنِ، وَالتَّارِيخَ، وَاسْمَ المَنْجَمِ، "
          "ثُمَّ يُغْلِقُ الخَتْمَ المُرَقَّمَ عَلَى الكِيسِ.",
    "s3": "الثَّالِثَةُ: النَّقْلُ. يَسِيرُ الكِيسُ فِي طَرِيقٍ مَعْرُوفٍ، وَيَجِبُ أَنْ يَصِلَ الخَتْمُ سَلِيمًا. "
          "وَالخَتْمُ المَكْسُورُ أَوِ المَفْقُودُ يُسَجَّلُ حَادِثَةً.",
    "s4": "الرَّابِعَةُ: المُعَالِجُ وَالمُصَدِّرُ. تُقْرَأُ أَرْقَامُ الأَوْسَامِ، وَتُخْلَطُ الأَكْيَاسُ، وَتَأْخُذُ وَسْمَ تَصْدِيرٍ جَدِيدًا. "
          "وَيَرْبِطُ السِّجِلُّ الأَوْسَامَ القَدِيمَةَ بِالجَدِيدَةِ، وَيُقَارِنُ الوَزْنَ الدَّاخِلَ بِالوَزْنِ الخَارِجِ.",
    "s5": "الخَامِسَةُ: التَّصْدِيرُ. تُرَافِقُ الشُّحْنَةَ شَهَادَةُ تَصْدِيرٍ وَقَائِمَةُ الأَوْسَامِ. "
          "وَإِذَا كَانَ المَصْدَرُ المُصَرَّحُ بِهِ مَحَلَّ شَكٍّ، تُرْسَلُ عَيِّنَةٌ إِلَى المُخْتَبَرِ.",
    "s6": "السَّادِسَةُ: المَصْهَرُ أَوِ المِصْفَاةُ. تُوزَنُ الدُّفْعَةُ عِنْدَ وُصُولِهَا، وَتُرْسَلُ أَرْقَامُ الأَوْسَامِ إِلَى قَاعِدَةِ البَيَانَاتِ. "
          "وَأَيُّ اخْتِلَافٍ فِي الوَزْنِ أَوِ الأَوْسَامِ يَضَعُ الشُّحْنَةَ تَحْتَ التَّنْبِيهِ.",
    "db": "وَفِي المَرْكَزِ، قَاعِدَةُ بَيَانَاتٍ تَحْفَظُ كُلَّ حَدَثٍ تَحْتَ رَقْمِ وَسْمِهِ، وَتُجْرِي ثَلَاثَةَ فُحُوصٍ: "
          "الوَزْنُ الدَّاخِلُ يُسَاوِي الوَزْنَ الخَارِجَ، وَكُلُّ وَسْمٍ يُسْتَعْمَلُ مَرَّةً وَاحِدَةً فَقَطْ، وَالإِنْتَاجُ يُقَارَنُ بِطَاقَةِ المَنْجَمِ. "
          "وَإِذَا ظَهَرَ خَلَلٌ، تُسَجَّلُ حَادِثَةٌ، وَيَزُورُ فَرِيقٌ مَيْدَانِيٌّ المَوْقِعَ.",
    "key": "الفِكْرَةُ الأَسَاسِيَّةُ: كُلُّ خُطْوَةٍ تَتَحَقَّقُ فَقَطْ مِنَ الخُطْوَةِ الَّتِي قَبْلَهَا: الخَتْمُ سَلِيمٌ، وَالوَزْنُ مُتَوَازِنٌ. "
           "أَمَّا قَاعِدَةُ البَيَانَاتِ فَتَرَى السِّلْسِلَةَ كُلَّهَا، فَتَكْشِفُ مَا لَا يَرَاهُ أَيُّ شَخْصٍ وَحْدَهُ، "
           "مِثْلَ مَنْجَمٍ صَغِيرٍ يُصَدِّرُ فَجْأَةً عَشَرَةَ أَضْعَافِ إِنْتَاجِهِ المُعْتَادِ.",
    "gold": "المِثَالُ الثَّانِي: الذَّهَبُ، مِنَ المَنْجَمِ إِلَى سَبِيكَةِ المِصْفَاةِ. هُنَا تُسْتَعْمَلُ البَصْمَةُ الكِيمْيَائِيَّةُ فِي العَمَلِ اليَوْمِيِّ. "
            "فَقَدْ بَنَتْ مِصْفَاةُ مِيتَالُورْ السُّوَيْسْرِيَّةُ جَوَازًا جِيُولُوجِيًّا جِنَائِيًّا لِكُلِّ مُوَرِّدٍ، وَتُسَمِّيهِ: الحَمْضَ النَّوَوِيَّ لِلدُّورِيه. "
            "وَالدُّورِيه هُوَ سَبِيكَةُ الذَّهَبِ غَيْرِ النَّقِيِّ الَّتِي يَصُبُّهَا المَنْجَمُ فِي المَوْقِعِ.",
    "g1": "أَوَّلًا، فِي المَنْجَمِ: يَصُبُّ المَنْجَمُ سَبَائِكَ الدُّورِيه، وَتَأْخُذُ كُلُّ سَبِيكَةٍ رَقْمًا وَوَزْنًا وَتَحْلِيلًا عَلَى وَثِيقَةِ الشَّحْنِ. "
          "لَا يُضَافُ أَيُّ شَيْءٍ كِيمْيَائِيٍّ؛ فَشَوَائِبُ السَّبِيكَةِ نَفْسِهَا، مِنْ فِضَّةٍ وَنُحَاسٍ وَرَصَاصٍ وَسِيلِينْيُومٍ وَحَدِيدٍ، هِيَ بَصْمَتُهَا.",
    "g2": "ثَانِيًا، بِنَاءُ المَرْجِعِ: تَجْمَعُ المِصْفَاةُ عَيِّنَاتٍ مَعْرُوفَةَ المَصْدَرِ مِنْ كُلِّ مَنْجَمٍ، بَلْ مِنْ كُلِّ حُفْرَةٍ أَوْ مِنْطَقَةٍ فِيهِ، "
          "وَتَحْفَظُ تَرْكِيبَهَا الكِيمْيَائِيَّ. هَذَا هُوَ جَوَازُ المَنْجَمِ بِالمَعْنَى المُخْتَبَرِيِّ.",
    "g3": "ثَالِثًا، عِنْدَ الوُصُولِ، المُسْتَوَى الأَوَّلُ: تُحَلَّلُ كُلُّ سَبِيكَةٍ بِمِطْيَافِ الأَشِعَّةِ السِّينِيَّةِ الفَلُورِيَّةِ، نَحْوَ عِشْرِينَ عُنْصُرًا، "
          "فِي دَقَائِقَ، وَدُونَ تَحْضِيرٍ لِلْعَيِّنَةِ. ثُمَّ تُقَارِنُهَا طُرُقٌ إِحْصَائِيَّةٌ بِمَرْجِعِ ذَلِكَ المَنْجَمِ، "
          "وَنِسْبَةُ الإِصَابَةِ تَفُوقُ خَمْسَةً وَتِسْعِينَ فِي المِئَةِ.",
    "g4": "رَابِعًا، المُسْتَوَى الثَّانِي، وَلَا يُسْتَعْمَلُ إِلَّا إِذَا كَانَتْ نَتِيجَةُ الأَوَّلِ غَيْرَ وَاضِحَةٍ: "
          "تَحْلِيلُ نَظَائِرِ الرَّصَاصِ بِمِطْيَافِ الكُتْلَةِ. هُوَ أَبْطَأُ وَأَغْلَى، لَكِنْ يَصْعُبُ جِدًّا تَزْوِيرُهُ.",
    "g5": "خَامِسًا، النَّتِيجَةُ: فِي اخْتِبَارٍ عَلَى مِئَةِ سَبِيكَةٍ، تَأَكَّدَ مَصْدَرُ ثَمَانٍ وَتِسْعِينَ، وَوُضِعَتِ اثْنَتَانِ تَحْتَ التَّنْبِيهِ، "
          "وَكُشِفَتْ عَيِّنَةٌ مُتَلَاعَبٌ بِهَا. بَلْ أَمْكَنَ كَشْفُ خَلْطٍ لَا يَتَجَاوَزُ عَشَرَةً فِي المِئَةِ مِنْ ذَهَبٍ مَصْدَرُهُ مُخْتَلِفٌ.",
    "g6": "سَادِسًا، بَعْدَ التَّكْرِيرِ: تُخْتَمُ السَّبِيكَةُ النَّقِيَّةُ بِعَلَامَةِ المِصْفَاةِ وَرَقْمٍ تَسَلْسُلِيٍّ. "
          "وَتَطْلُبُ رَابِطَةُ سُوقِ لَنْدَنَ لِلسَّبَائِكِ الآنَ عَلَامَةً أَمْنِيَّةً، تُشْبِهُ جَوَازَ السَّبِيكَةِ، تُقْرَأُ بِقَارِئِ رُمُوزٍ "
          "أَوْ بِكَامِيرَا عَالِيَةِ الدِّقَّةِ، وَتَرْتَبِطُ بِقَاعِدَةِ بَيَانَاتِ سَلَامَةِ سَبَائِكِ الذَّهَبِ.",
    "gorder": "إِذَنْ، فِي الذَّهَبِ: الكِيمْيَاءُ تُثْبِتُ مَصْدَرَ الدُّورِيه، ثُمَّ يُعْطِي الرَّقْمُ المَخْتُومُ وَالعَلَامَةُ الأَمْنِيَّةُ هُوِيَّةَ السَّبِيكَةِ المُكَرَّرَةِ. "
              "وَهَذِهِ هِيَ النُّقْطَةُ الوَحِيدَةُ الَّتِي يُطْبَعُ فِيهَا شَيْءٌ عَلَى المَعْدِنِ حَقًّا. "
              "فَالتَّكْرِيرُ يُذِيبُ الذَّهَبَ وَيُنَقِّيهِ، فَيَمْحُو بَصْمَتَهُ الطَّبِيعِيَّةَ؛ لِذَلِكَ يَبْقَى الرَّابِطُ بَيْنَ المَنْجَمِ وَالسَّبِيكَةِ فِي السِّجِلَّاتِ فَقَطْ.",
    "bgr": "وَالطَّرِيقَةُ المُخْتَبَرِيَّةُ فِي مِثَالِ رُوَانْدَا مُشَابِهَةٌ: البَصْمَةُ التَّحْلِيلِيَّةُ لِلْمَعْهَدِ الفِيدِرَالِيِّ الأَلْمَانِيِّ لِعُلُومِ الأَرْضِ. "
           "تُؤْخَذُ عَيِّنَةٌ مِنْ خَمْسِينَ إِلَى مِئَتَيْ غْرَامٍ، وَتُدْرَسُ حُبَيْبَاتُهَا بِالمِجْهَرِ الإِلِكْتْرُونِيِّ، وَيُقَاسُ نَحْوُ خَمْسِينَ حُبَيْبَةً، "
           "ثُمَّ تُقَارَنُ بِقَاعِدَةِ بَيَانَاتٍ لِمَنَاجِمَ مَرْجِعِيَّةٍ. وَجَوَابُهَا: المَصْدَرُ المُصَرَّحُ بِهِ مَوْثُوقٌ، أَوْ غَيْرُ مَوْثُوقٍ. "
           "وَلَيْسَ إِثْبَاتًا كَامِلًا.",
    "fraud": "كَيْفَ يُكْشَفُ الغِشُّ؟ لِنَرَ خَمْسَ حِيَلٍ، وَكَيْفَ يَكْشِفُهَا النِّظَامُ.",
    "f1": "خَلْطُ خَامٍ مُهَرَّبٍ بِدُفْعَةٍ قَانُونِيَّةٍ: يَصِيرُ الوَزْنُ الخَارِجُ أَكْبَرَ مِنَ الدَّاخِلِ، أَوْ لَا تُطَابِقُ البَصْمَةُ المَنْجَمَ المُصَرَّحَ بِهِ.",
    "f2": "مَنْجَمٌ صَغِيرٌ يُبَيِّضُ خَامَ غَيْرِهِ: إِنْتَاجُهُ المُصَرَّحُ بِهِ يَفُوقُ بِكَثِيرٍ مَا يَسْمَحُ بِهِ حَجْمُهُ وَعُمَّالُهُ وَتَرْخِيصُهُ.",
    "f3": "وَسْمٌ مُعَادٌ أَوْ مَنْسُوخٌ: كُلُّ رَقْمٍ يُسْتَعْمَلُ مَرَّةً وَاحِدَةً، فَيَظْهَرُ الاِسْتِعْمَالُ الثَّانِي فِي قَاعِدَةِ البَيَانَاتِ.",
    "f4": "كِيسٌ فُتِحَ فِي الطَّرِيقِ: خَتْمٌ مَكْسُورٌ، أَوْ وَزْنٌ عِنْدَ الوُصُولِ يَخْتَلِفُ عَنْ وَزْنِهِ فِي المَنْجَمِ.",
    "f5": "وَثَائِقُ مُزَوَّرَةٌ عِنْدَ التَّصْدِيرِ: يَجِبُ أَنْ تُطَابِقَ قَائِمَةُ الأَوْسَامِ وَالأَوْزَانُ سِجِلَّاتٍ كَتَبَهَا أَشْخَاصٌ آخَرُونَ مِنْ قَبْلُ.",
    "weak": "لَكِنَّ نُقْطَةَ الضَّعْفِ هِيَ الخُطْوَةُ الأُولَى بِالذَّاتِ. فَالوَسْمُ يُثْبِتُ فَقَطْ أَنَّ الكِيسَ وُسِمَ، "
            "لَا أَنَّ الخَامَ الَّذِي فِيهِ جَاءَ مِنْ ذَلِكَ المَنْجَمِ. فَقَدْ ذَكَرَتْ مُنَظَّمَةُ غْلُوبَالْ وِيتْنِسْ أَنَّ نَحْوَ ثَمَانِينَ إِلَى تِسْعِينَ فِي المِئَةِ "
            "مِنَ المَعَادِنِ المَوْسُومَةِ، فِي مِنْطَقَتَيْنِ مِنْ شَرْقِ الكُونْغُو، فِي بِدَايَةِ عَامِ أَلْفَيْنِ وَوَاحِدٍ وَعِشْرِينَ، "
            "جَاءَتْ مِنْ مَصَادِرَ غَيْرِ مَشْرُوعَةٍ، وَأَنَّ مَعَادِنَ مُهَرَّبَةً وُسِمَتْ فِي مَنَاجِمَ قَانُونِيَّةٍ. "
            "وَرَبَطَتْ ذَلِكَ بِضَعْفِ الرَّقَابَةِ المُسْتَقِلَّةِ، وَبِتَضَارُبِ المَصَالِحِ فِيمَنْ يُدِيرُ النِّظَامَ.",
    "lessons": "وَمِنْ هُنَا ثَلَاثَةُ دُرُوسٍ: عَوْنُ الوَسْمِ يَجِبُ أَنْ يَكُونَ مُسْتَقِلًّا عَنِ البَائِعِ. وَالإِنْتَاجُ يَجِبُ أَنْ يُقَارَنَ بِالطَّاقَةِ الحَقِيقِيَّةِ لِكُلِّ مَنْجَمٍ. "
               "وَالفُحُوصُ المُخْتَبَرِيَّةُ العَشْوَائِيَّةُ ضَرُورِيَّةٌ، لِأَنَّ الأَوْسَامَ وَحْدَهَا يُمْكِنُ التَّحَايُلُ عَلَيْهَا.",
    "alg": "مَاذَا يَعْنِي هَذَا لِمَشْرُوعٍ تَجْرِيبِيٍّ فِي الجَزَائِرِ؟ يُمْكِنُ نَسْخُ سِلْسِلَةِ رُوَانْدَا تَقْرِيبًا خُطْوَةً بِخُطْوَةٍ، "
           "مَعَ تَحْسِينَاتٍ لَمْ تَكُنْ فِي الأَنْظِمَةِ السَّابِقَةِ.",
    "a1": "أَوَّلًا، الوَسْمُ: خَتْمٌ مُرَقَّمٌ يَكْشِفُ أَيَّ عَبَثٍ، عَلَيْهِ رَمْزُ اسْتِجَابَةٍ سَرِيعَةٍ، عَلَى كُلِّ كِيسٍ أَوْ كِيسٍ كَبِيرٍ، "
          "يُمْسَحُ بِتَطْبِيقٍ عَلَى الهَاتِفِ يُسَجِّلُ أَيْضًا المَوْقِعَ الجُغْرَافِيَّ، وَصُورَةً، وَالوَزْنَ. وَلِلذَّهَبِ: رَقْمٌ وَوَرَقَةُ تَحْلِيلٍ لِكُلِّ سَبِيكَةِ دُورِيه.",
    "a2": "ثَانِيًا، السِّجِلَّاتُ: كُلُّ مَسْحٍ يُكْتَبُ فِي قَاعِدَةِ بَيَانَاتٍ وَطَنِيَّةٍ وَاحِدَةٍ، مُوَقَّعًا مِنَ الشَّخْصِ الَّذِي قَامَ بِهِ، "
          "فَلَا يَسْتَطِيعُ أَحَدٌ تَعْدِيلَ قَيْدٍ قَدِيمٍ.",
    "a3": "ثَالِثًا، فُحُوصٌ آلِيَّةٌ: تَوَازُنُ الكُتْلَةِ فِي كُلِّ خُطْوَةٍ، وَاسْتِعْمَالٌ وَاحِدٌ لِكُلِّ وَسْمٍ، "
          "وَمُقَارَنَةُ الإِنْتَاجِ المُصَرَّحِ بِهِ بِالطَّاقَةِ المُعْتَمَدَةِ لِكُلِّ تَرْخِيصٍ. وَهِيَ فُحُوصٌ بَرْمَجِيَّةٌ رَخِيصَةٌ تَعْمَلُ عَلَى كُلِّ دُفْعَةٍ.",
    "a4": "رَابِعًا، البَصْمَةُ المُخْتَبَرِيَّةُ كَفَحْصٍ عَشْوَائِيٍّ: عَيِّنَةٌ مَرْجِعِيَّةٌ مِنْ كُلِّ مَنْجَمٍ أَوَّلًا، ثُمَّ عَيِّنَاتٌ عَشْوَائِيَّةٌ، "
          "مَثَلًا دُفْعَةٌ مِنْ كُلِّ عِشْرِينَ، مَعَ كُلِّ دُفْعَةٍ مَشْبُوهَةٍ، تُفْحَصُ بِالأَشِعَّةِ السِّينِيَّةِ الفَلُورِيَّةِ، وَبِالنَّظَائِرِ فَقَطْ عِنْدَمَا تَكُونُ النَّتِيجَةُ غَيْرَ وَاضِحَةٍ. "
          "وَيُمْكِنُ لِمُخْتَبَرَاتِ الجَامِعَاتِ الجَزَائِرِيَّةِ، أَوْ مُخْتَبَرَاتٍ مِنْ نَوْعِ مَرْكَزِ البَحْثِ فِي التَّحَالِيلِ الفِيزِيَائِيَّةِ وَالكِيمْيَائِيَّةِ، "
          "أَنْ تَقُومَ بِالمُسْتَوَى الأَوَّلِ.",
    "a5": "خَامِسًا، أَعْوَانٌ مُسْتَقِلُّونَ: الشَّخْصُ الَّذِي يَضَعُ الوَسْمَ فِي المَنْجَمِ يَعْمَلُ لِصَالِحِ الدَّوْلَةِ أَوْ طَرَفٍ ثَالِثٍ، لَا لِصَالِحِ البَائِعِ.",
    "mag": "وَأَيْنَ تَدْخُلُ الفِكْرَةُ المِغْنَاطِيسِيَّةُ؟ يُمْكِنُ أَنْ تَلْعَبَ دَوْرَ المُسْتَوَى الأَوَّلِ عِنْدَ مِيتَالُورْ: فَرْزٌ سَرِيعٌ وَرَخِيصٌ "
           "لِخَامَاتِ الحَدِيدِ وَالمَنْغَنِيزِ، وَغَيْرِهَا مِنَ الخَامَاتِ الَّتِي تَحْمِلُ مَعَادِنَ مِغْنَاطِيسِيَّةً. "
           "وَهِيَ أَيْضًا لَا تُطْبَعُ عَلَى شَيْءٍ، بَلْ تُقَاسُ مِنْ عَيِّنَةٍ صَغِيرَةٍ. لَكِنَّهَا لَمْ تُخْتَبَرْ بَعْدُ؛ "
           "لِذَلِكَ يَجِبُ أَنْ يَتَحَقَّقَ المَشْرُوعُ أَوَّلًا: هَلْ تُعْطِي عَيِّنَاتٌ مِنْ ثَلَاثَةٍ إِلَى خَمْسَةِ مَنَاجِمَ جَزَائِرِيَّةٍ "
           "مُنْحَنَيَاتٍ مِغْنَاطِيسِيَّةً مُخْتَلِفَةً بِوُضُوحٍ؟",
    "chains": "وَهُنَاكَ سِلْسِلَتَانِ مُنَاسِبَتَانِ لِلتَّجْرِبَةِ. الأُولَى: مُرَكَّزُ الزِّنْكِ وَالرَّصَاصِ، بِمَوَاقِعَ كَبِيرَةٍ قَلِيلَةٍ، وَشُحْنَاتٍ سَائِبَةٍ يَسْهُلُ وَزْنُهَا. "
              "وَالثَّانِيَةُ: الذَّهَبُ الحِرَفِيُّ، عَالِي القِيمَةِ، وَمُرْتَفِعُ خَطَرِ التَّهْرِيبِ، وَهُوَ مَا يَهْتَمُّ بِهِ المُشْتَرُونَ أَكْثَرَ. "
              "الأُولَى أَسْهَلُ فِي التَّشْغِيلِ، وَالثَّانِيَةُ أَقْوَى حُجَّةً عَلَى المُسْتَوَى السِّيَاسِيِّ.",
    "end": "الخُلَاصَةُ: الوَسْمُ يَقُولُ: مَنْ أَنْتَ؟ وَالبَصْمَةُ تَقُولُ: مِنْ أَيْنَ جِئْتَ؟ وَالجَوَازُ يَحْفَظُ القِصَّةَ كُلَّهَا.",
}

SOURCES = [
    "ITSCI, programme brochure, Rwanda (2021 figures: 1,010 mine sites, 26,645 miners)",
    "Global Witness, \"The ITSCI laundromat\" (2022): failures of the ITSCI scheme",
    "LBMA / Metalor, \"Geoforensic passport of mined gold\" (DNA of doré)",
    "LBMA, Gold bar security feature (\"akin to a bar passport\")",
    "LBMA, Gold Bar Integrity database",
    "BGR (Germany), Analytical Fingerprint (AFP) method",
]


class MineralPassportAR(VoiceoverScene):
    NARR = N
    def setup(self):
        super().setup()
        self.camera.background_color = BG
        self.set_speech_service(EdgeTTSService(voice="ar-SA-HamedNeural", rate="-12%"))
        self.chap = None

    # ---------- helpers ----------
    def A(self, s, size=30, color=WHITE, weight=BOLD):
        s = plain(s).replace("&", "&amp;")
        return MarkupText(s, font=FONT, font_size=size, color=color, weight=weight)

    def L(self, s, size=24, color=WHITE, weight=BOLD):
        return Text(s, font="Inter", font_size=size, color=color, weight=weight)

    def emo(self, name, h=1.2):
        return ImageMobject(str(EMOJI / f"{name}.png")).set_height(h)

    def say(self, key):
        self._t0 = self.renderer.time
        txt = self.NARR[key]
        return self.voiceover(text=txt, subcaption=plain(txt), max_subcaption_len=70)

    def until(self, tr, frac):
        target = self._t0 + frac * tr.duration
        dt = target - self.renderer.time
        if dt > 0.05:
            self.wait(dt)

    def card(self, w, h, color=TEAL, fill=PANEL):
        return RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_color=color, stroke_width=3,
                                fill_color=fill, fill_opacity=1)

    def chip(self, s, color=GOLD, size=28, txt=BLACK):
        t = self.A(s, size, txt)
        bg = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.3, corner_radius=0.15, stroke_width=0,
                              fill_color=color, fill_opacity=1)
        return VGroup(bg, t.move_to(bg))

    def chapter(self, num, name):
        t = self.A(name, 30, WHITE)
        n = self.L(str(num), 26, BLACK, HEAVY)
        c = Circle(radius=0.3, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        g = VGroup(t, VGroup(c, n.move_to(c))).arrange(RIGHT, buff=0.25).to_corner(UR, buff=0.35)
        if self.chap is None:
            self.play(FadeIn(g, shift=LEFT * 0.3), run_time=0.6)
        else:
            self.play(FadeOut(self.chap, shift=RIGHT * 0.3), FadeIn(g, shift=LEFT * 0.3), run_time=0.6)
        self.chap = g

    def clear(self, keep_chapter=True, run_time=0.6):
        keep = {self.chap} if keep_chapter and self.chap is not None else set()
        mobs = [m for m in self.mobjects if m not in keep]
        for m in mobs:
            m.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def fingerprint(self, r=1.0, color=GOLD):
        arcs = VGroup()
        for i in range(7):
            rr = 0.18 + i * (r - 0.18) / 6
            arcs.add(Arc(radius=rr, start_angle=(0.25 + 0.12 * (i % 3)) * PI, angle=(1.5 - 0.1 * (i % 2)) * PI,
                         stroke_color=color, stroke_width=5))
        arcs.add(Dot(radius=0.06, color=color))
        return arcs.stretch(1.25, 1)

    def qr(self, s=1.2, seed=7):
        rng = np.random.default_rng(seed)
        n = 11
        c = s / n
        g = VGroup(Square(s + 0.16, fill_color=WHITE, fill_opacity=1, stroke_width=0))
        for i in range(n):
            for j in range(n):
                corner = (i < 3 and j < 3) or (i < 3 and j > n - 4) or (i > n - 4 and j < 3)
                if corner or rng.random() < 0.45:
                    g.add(Square(c, fill_color=BLACK, fill_opacity=1, stroke_width=0)
                          .move_to([(-s / 2 + c / 2 + j * c), (s / 2 - c / 2 - i * c), 0]))
        return g

    def bag(self, label="#RW-1047", color="#8D6E4C"):
        body = RoundedRectangle(width=1.5, height=1.8, corner_radius=0.35, fill_color=color, fill_opacity=1,
                                stroke_color="#5D4630", stroke_width=3)
        neck = Polygon([-0.35, 0.9, 0], [0.35, 0.9, 0], [0.2, 1.25, 0], [-0.2, 1.25, 0], fill_color=color,
                       fill_opacity=1, stroke_color="#5D4630", stroke_width=3)
        tag = RoundedRectangle(width=1.3, height=0.42, corner_radius=0.08, fill_color=CREAM, fill_opacity=1,
                               stroke_color=GOLD, stroke_width=2).move_to(UP * 0.1)
        tt = self.L(label, 18, BLACK).move_to(tag)
        seal = Dot(radius=0.11, color=CORAL).move_to(UP * 0.95)
        return VGroup(body, neck, tag, tt, seal)

    def db(self, w=2.2, h=2.4, color=SKY):
        top = Ellipse(width=w, height=0.5, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
        body = Rectangle(width=w, height=h, fill_color=color, fill_opacity=0.75, stroke_width=0)
        bot = Ellipse(width=w, height=0.5, fill_color=color, fill_opacity=0.75, stroke_width=0)
        body.next_to(top, DOWN, buff=0).shift(UP * 0.25)
        bot.move_to(body.get_bottom())
        lines = VGroup(*[Arc(radius=w / 2, start_angle=PI, angle=PI, stroke_color=WHITE, stroke_width=2)
                         .stretch(0.25 / (w / 2), 1).move_to(body.get_top() + DOWN * (0.6 + k * 0.6) + DOWN * 0.06)
                         for k in range(3)])
        return VGroup(body, bot, lines, top)

    def gold_bar(self, w=2.2, h=0.8, color=GOLD, rough=False):
        p = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2 - 0.3, h / 2, 0], [-w / 2 + 0.3, h / 2, 0],
                    fill_color=color, fill_opacity=1, stroke_color="#9A7B12", stroke_width=3)
        if rough:
            p.set_fill("#C9A227")
            spots = VGroup(*[Dot(radius=0.05, color=c).move_to([x, y, 0]) for x, y, c in
                             [(-0.5, 0.05, GREY), (0.2, -0.15, "#B87333"), (0.6, 0.1, GREY), (-0.1, 0.2, "#7F8C8D")]])
            return VGroup(p, spots)
        return VGroup(p)

    def step_box(self, num, title, w=4.4, h=0.78, color=TEAL):
        b = self.card(w, h, GREY)
        t = self.A(title, 26, WHITE)
        c = Circle(radius=0.24, fill_color=color, fill_opacity=1, stroke_width=0)
        n = self.L(str(num), 22, BLACK, HEAVY).move_to(c)
        c.move_to(b.get_right() + LEFT * 0.42)
        n.move_to(c)
        t.next_to(c, LEFT, buff=0.25)
        return VGroup(b, c, n, t)

    def detail(self, lines, w=4.8, color=TEAL, size=26):
        txt = VGroup(*[self.A(s, size, WHITE, NORMAL) for s in lines]).arrange(DOWN, aligned_edge=RIGHT, buff=0.22)
        if txt.width > w - 0.5:
            txt.scale_to_fit_width(w - 0.5)
        b = self.card(w, txt.height + 0.6, color)
        return VGroup(b, txt.move_to(b))

    # ---------- scene ----------
    def construct(self):
        self.ch_intro()
        self.ch_ids()
        self.ch_rwanda()
        self.ch_gold()
        self.ch_fraud()
        self.ch_algeria()
        self.ch_end()

    def ch_intro(self):
        with self.say("intro") as tr:
            r = self.emo("rock", 1.6).move_to(LEFT * 2.6 + UP * 0.6)
            q = self.emo("red_question_mark", 1.2).move_to(LEFT * 1.2 + UP * 1.4)
            self.play(FadeIn(r, scale=0.7), FadeIn(q, shift=DOWN * 0.3), run_time=0.8)
            m = self.emo("pick", 1.3).move_to(RIGHT * 2.6 + UP * 0.6)
            arr = Arrow(RIGHT * 1.7 + UP * 0.6, LEFT * 1.5 + UP * 0.6, buff=0, stroke_width=6, color=GREY)
            self.play(FadeIn(m, scale=0.7), GrowArrow(arr), run_time=0.8)
            self.until(tr, 0.55)
            title = self.A("جواز السفر المعدني", 72, GOLD, HEAVY).move_to(DOWN * 1.6)
            sub = self.A("كيف يعمل، خطوة بخطوة", 36, WHITE, NORMAL).next_to(title, DOWN, buff=0.3)
            pc = self.emo("passport_control", 1.0).next_to(title, RIGHT, buff=0.35)
            self.play(Write(title), FadeIn(pc, scale=0.6), run_time=1.4)
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.6)
        self.wait(0.4)
        self.clear(keep_chapter=False)

    def ch_ids(self):
        self.chapter(1, "معرفان مختلفان")
        with self.say("two") as tr:
            t = self.A("البصمة لا تطبع على المعدن", 46, WHITE).move_to(UP * 1.6)
            self.play(FadeIn(t, shift=DOWN * 0.2), run_time=0.6)
            fp = self.fingerprint(0.9).move_to(DOWN * 0.8)
            self.play(Create(fp), run_time=1.0)
            x = Cross(fp, stroke_color=CORAL, stroke_width=8).scale(0.9)
            bar = self.gold_bar(2.6, 0.9).move_to(DOWN * 0.8)
            self.play(FadeIn(bar), fp.animate.scale(0.6).move_to(bar), run_time=0.6)
            self.play(Create(x.move_to(bar)), run_time=0.4)
            self.until(tr, 0.6)
            two = self.chip("هويتان مختلفتان", GOLD, 34).move_to(DOWN * 2.7)
            self.play(FadeIn(two, scale=1.2), run_time=0.5)
        self.clear()

        # two columns: right = tag, left = fingerprint
        right = VGroup()
        with self.say("tag") as tr:
            h = self.chip("1  الوسم (الهوية)", TEAL, 34).move_to(RIGHT * 3.6 + UP * 2.4)
            self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
            bag = self.bag().scale(0.85).move_to(RIGHT * 4.9 + UP * 0.4)
            qr = self.qr(1.1).move_to(RIGHT * 2.4 + UP * 0.4)
            self.play(FadeIn(bag, shift=UP * 0.3), run_time=0.6)
            self.play(FadeIn(qr, scale=0.6), run_time=0.5)
            ex = self.A("ختم مرقم، رمز شريطي، رمز QR", 26, CREAM, NORMAL).move_to(RIGHT * 3.6 + DOWN * 1.2)
            self.play(FadeIn(ex), run_time=0.4)
            self.until(tr, 0.62)
            qq = self.detail(["أي دفعة هذه؟", "وأين مرت؟"], 4.6, TEAL, 30).move_to(RIGHT * 3.6 + DOWN * 2.55)
            self.play(FadeIn(qq, shift=UP * 0.2), run_time=0.5)
            right = VGroup(h, bag, qr, ex, qq)
        sep = DashedLine(UP * 3.0, DOWN * 3.4, color=GREY, stroke_width=2)
        self.play(Create(sep), run_time=0.4)
        with self.say("fp") as tr:
            h = self.chip("2  البصمة الطبيعية (المصدر)", GOLD, 34).move_to(LEFT * 3.4 + UP * 2.4)
            self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
            fp = self.fingerprint(0.95).move_to(LEFT * 4.6 + UP * 0.4)
            self.play(Create(fp), run_time=1.2)
            el = VGroup(*[self.L(s, 26, c) for s, c in (("Ag", GREY), ("Cu", "#E59866"), ("Pb", SKY), ("Fe", CORAL), ("Se", GREEN))])
            el.arrange_in_grid(rows=2, buff=0.35).move_to(LEFT * 2.2 + UP * 0.4)
            self.play(LaggedStart(*[FadeIn(e, scale=0.5) for e in el], lag_ratio=0.15), run_time=1.0)
            ex = self.A("عناصر نزرة، حبيبات معدنية، نظائر الرصاص", 25, CREAM, NORMAL).move_to(LEFT * 3.4 + DOWN * 1.2)
            self.play(FadeIn(ex), run_time=0.4)
            self.until(tr, 0.45)
            lab = self.emo("test_tube", 0.8).next_to(ex, DOWN, buff=0.15).shift(LEFT * 2.2)
            self.play(FadeIn(lab, scale=0.6), run_time=0.4)
            self.until(tr, 0.7)
            qq = self.detail(["هل جاءت حقا من", "المنجم المصرح به؟"], 4.6, GOLD, 30).move_to(LEFT * 3.4 + DOWN * 2.55)
            self.play(FadeIn(qq, shift=UP * 0.2), FadeOut(lab), run_time=0.5)
        self.clear()

        with self.say("compare") as tr:
            rows = [("", "الوسم", "البصمة"),
                    ("السرعة والكلفة", "ثوان، رخيص جدا", "ساعات إلى أيام، مكلف"),
                    ("التزوير", "يمكن نسخه", "يصعب تزويرها"),
                    ("نقطة الضعف", "يوضع على مادة مهربة", "تحتاج قاعدة مرجعية لكل منجم"),
                    ("الاستعمال", "على كل كيس", "فحص عشوائي")]
            xs = [4.6, 1.0, -3.4]
            ws = [3.0, 4.0, 4.8]
            tbl = VGroup()
            for i, row in enumerate(rows):
                y = 2.3 - i * 1.05
                rg = VGroup()
                for j, cell in enumerate(row):
                    col = [GREY, TEAL, GOLD][j]
                    if i == 0:
                        if not cell:
                            continue
                        c = self.chip(cell, col, 32).move_to([xs[j], y, 0])
                    else:
                        bx = Rectangle(width=ws[j], height=0.9, fill_color=PANEL, fill_opacity=1,
                                       stroke_color=GREY, stroke_width=1).move_to([xs[j], y, 0])
                        tx = self.A(cell, 24, WHITE if j else CREAM, BOLD if j == 0 else NORMAL)
                        if tx.width > ws[j] - 0.3:
                            tx.scale_to_fit_width(ws[j] - 0.3)
                        c = VGroup(bx, tx.move_to(bx))
                    rg.add(c)
                tbl.add(rg)
            self.play(FadeIn(tbl[0], shift=DOWN * 0.2), run_time=0.5)
            marks = [0.12, 0.3, 0.55, 0.8]
            for k in range(1, 5):
                self.until(tr, marks[k - 1])
                self.play(FadeIn(tbl[k], shift=LEFT * 0.3), run_time=0.5)
        self.wait(0.6)
        self.clear()

        with self.say("passport") as tr:
            doc = self.card(3.6, 4.4, GOLD).move_to(ORIGIN + DOWN * 0.2)
            dh = self.A("الجواز (السجل الرقمي)", 28, GOLD).move_to(doc.get_top() + DOWN * 0.45)
            self.play(FadeIn(doc), FadeIn(dh), run_time=0.6)
            bag = self.bag().scale(0.75).move_to(RIGHT * 4.8 + DOWN * 0.2)
            self.play(FadeIn(bag, shift=LEFT * 0.3), run_time=0.5)
            events = VGroup(*[self.A(s, 22, WHITE, NORMAL) for s in
                              ("المنجم: 50 كغ", "النقل: الختم سليم", "المعالج: 50 كغ", "التصدير")]) \
                .arrange(DOWN, aligned_edge=RIGHT, buff=0.28).move_to(doc.get_center() + UP * 0.2)
            a1 = Arrow(bag.get_left(), doc.get_right(), buff=0.2, stroke_width=5, color=TEAL)
            self.play(GrowArrow(a1), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(e, shift=LEFT * 0.2) for e in events], lag_ratio=0.3), run_time=1.6)
            self.until(tr, 0.5)
            fp = self.fingerprint(0.6).move_to(LEFT * 4.8 + DOWN * 0.2)
            lab = self.A("نتيجة المختبر", 24, GOLD).next_to(fp, DOWN, buff=0.3)
            self.play(Create(fp), FadeIn(lab), run_time=0.8)
            a2 = Arrow(fp.get_right(), doc.get_left(), buff=0.3, stroke_width=5, color=GOLD)
            res = self.chip("البصمة: مطابقة", GREEN, 22).move_to(doc.get_bottom() + UP * 0.6)
            self.play(GrowArrow(a2), FadeIn(res, scale=0.6), run_time=0.6)
            self.until(tr, 0.78)
            key = self.emo("key", 0.9).next_to(bag, UP, buff=0.3)
            k1 = self.A("الوسم = المفتاح", 28, TEAL).next_to(key, UP, buff=0.15)
            k2 = self.A("الجواز = الملف", 28, GOLD).next_to(doc, UP, buff=0.25)
            self.play(FadeIn(key, scale=0.6), FadeIn(k1), FadeIn(k2), run_time=0.7)
        self.wait(0.6)
        self.clear(keep_chapter=False)

    def ch_rwanda(self):
        self.chapter(2, "المثال الأول: رواندا")
        with self.say("rw") as tr:
            t = self.A("القصدير والكولتان في رواندا", 50, WHITE).move_to(UP * 2.0)
            n = self.L("ITSCI", 44, TEAL, HEAVY).next_to(t, DOWN, buff=0.35)
            self.play(FadeIn(t), run_time=0.6)
            self.play(FadeIn(n, scale=1.3), run_time=0.5)
            self.until(tr, 0.38)
            c1 = self.chip("1010 موقع تعدين", GOLD, 32).move_to(RIGHT * 2.6 + DOWN * 0.4)
            c2 = self.chip("26645 عامل منجم", GOLD, 32).move_to(LEFT * 2.6 + DOWN * 0.4)
            y = self.A("(2021)", 26, GREY, NORMAL).move_to(DOWN * 1.2)
            self.play(FadeIn(c1, shift=UP * 0.2), run_time=0.4)
            self.play(FadeIn(c2, shift=UP * 0.2), FadeIn(y), run_time=0.4)
            self.until(tr, 0.72)
            bag = self.bag().scale(0.8).move_to(DOWN * 2.4 + RIGHT * 1.2)
            tx = self.A("ختم بلاستيكي مرقم على كل كيس", 28, CREAM, NORMAL).next_to(bag, LEFT, buff=0.4)
            self.play(FadeIn(bag, shift=UP * 0.3), FadeIn(tx), run_time=0.6)
        self.clear()

        titles = ["اعتماد المنجم", "الوسم في المنجم", "النقل", "المعالج والمصدر", "التصدير", "المصهر أو المصفاة"]
        details = [["المفتشون: الترخيص القانوني", "لا جماعات مسلحة", "لا عمالة أطفال"],
                   ["عون حكومي يسجل:", "الوزن، المعدن، التاريخ، المنجم", "ثم يغلق الختم المرقم"],
                   ["طريق معروف", "يجب أن يصل الختم سليما", "ختم مكسور أو مفقود = حادثة"],
                   ["قراءة الأوسام، خلط الأكياس", "وسم تصدير جديد", "الوزن الداخل مقابل الخارج"],
                   ["شهادة تصدير + قائمة الأوسام", "عينة إلى المختبر عند الشك"],
                   ["وزن الدفعة عند الوصول", "إرسال الأوسام إلى القاعدة", "اختلاف = تنبيه على الشحنة"]]
        icons = ["classical_building", "label", "delivery_truck", "factory", "ship", "fire"]
        boxes = VGroup(*[self.step_box(i + 1, t) for i, t in enumerate(titles)]).arrange(DOWN, buff=0.22)
        boxes.move_to(RIGHT * 4.3 + DOWN * 0.35)
        dbx = self.db(2.0, 2.2).move_to(LEFT * 5.0 + UP * 0.6)
        dbl = self.A("قاعدة البيانات المركزية", 26, SKY).next_to(dbx, DOWN, buff=0.3)
        title = self.A("كل كيس يوسم في المنجم، وكل تسليم يفحص", 26, CREAM).move_to(UP * 2.95 + LEFT * 1.7)
        self.play(FadeIn(title), FadeIn(dbx), FadeIn(dbl), run_time=0.7)
        cur_d = None
        cur_i = None
        for i in range(6):
            with self.say(f"s{i + 1}") as tr:
                b = boxes[i]
                self.play(FadeIn(b, shift=LEFT * 0.3), run_time=0.45)
                if i > 0:
                    boxes[i - 1][0].set_stroke(GREY)
                    a = Arrow(boxes[i - 1].get_bottom(), b.get_top(), buff=0.02, stroke_width=3, color=GREY,
                              max_tip_length_to_length_ratio=0.5)
                    self.add(a)
                self.play(b[0].animate.set_stroke(TEAL, 4), run_time=0.2)
                d = self.detail(details[i], 4.4, TEAL, 25).move_to(LEFT * 0.5 + DOWN * 0.5)
                ic = self.emo(icons[i], 1.0).next_to(d, UP, buff=0.3)
                anims = [FadeIn(d, shift=LEFT * 0.2), FadeIn(ic, scale=0.6)]
                if cur_d is not None:
                    anims += [FadeOut(cur_d), FadeOut(cur_i)]
                self.play(*anims, run_time=0.5)
                cur_d, cur_i = d, ic
                if i >= 1:
                    dl = DashedLine(b.get_left(), dbx.get_right() + DOWN * (0.3 + 0.15 * i), color=SKY,
                                    stroke_width=2, dash_length=0.12).set_z_index(-1)
                    self.play(Create(dl), run_time=0.4)
        self.play(FadeOut(cur_d), FadeOut(cur_i), run_time=0.4)
        with self.say("db") as tr:
            checks = ["الوزن الداخل = الوزن الخارج", "كل وسم يستعمل مرة واحدة", "الإنتاج مقابل طاقة المنجم"]
            cg = Group(*[Group(self.A(s, 23, WHITE, NORMAL), self.emo("check_mark_button", 0.4)).arrange(RIGHT, buff=0.2)
                          for s in checks]).arrange(DOWN, aligned_edge=RIGHT, buff=0.3).move_to(LEFT * 0.45 + DOWN * 0.2)
            cbox = self.card(cg.width + 0.6, cg.height + 0.6, SKY).move_to(cg)
            self.play(FadeIn(cbox), run_time=0.3)
            self.play(Indicate(dbx, color=WHITE, scale_factor=1.06), run_time=0.8)
            self.until(tr, 0.28)
            for k, g in enumerate(cg):
                self.until(tr, 0.3 + 0.13 * k)
                self.play(FadeIn(g, shift=LEFT * 0.2), run_time=0.4)
            self.until(tr, 0.78)
            alert = self.chip("خلل: حادثة + زيارة فريق ميداني", CORAL, 26, WHITE).next_to(cg, DOWN, buff=0.45)
            self.play(FadeIn(alert, scale=1.1), run_time=0.5)
        self.clear()

        with self.say("key") as tr:
            t = self.A("كل خطوة تتحقق من الخطوة التي قبلها فقط", 38, WHITE).move_to(UP * 2.3)
            self.play(FadeIn(t), run_time=0.6)
            c1 = self.chip("الختم سليم", TEAL, 30).move_to(RIGHT * 2.2 + UP * 1.0)
            c2 = self.chip("الوزن متوازن", TEAL, 30).move_to(LEFT * 2.2 + UP * 1.0)
            self.play(FadeIn(c1), FadeIn(c2), run_time=0.5)
            self.until(tr, 0.4)
            ax = Axes(x_range=[0, 8, 1], y_range=[0, 11, 2], x_length=6.5, y_length=3.0, tips=False,
                      axis_config={"color": GREY, "stroke_width": 2}).move_to(DOWN * 1.8)
            vals = [1, 1.1, 0.9, 1.0, 1.2, 1.0, 10]
            bars = VGroup(*[Rectangle(width=0.55, height=max(v, 0.05) * 3.0 / 11, stroke_width=0,
                                      fill_color=SKY if v < 5 else CORAL, fill_opacity=1)
                            .move_to(ax.c2p(i + 1, 0), aligned_edge=DOWN) for i, v in enumerate(vals)])
            self.play(Create(ax), run_time=0.5)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars[:-1]], lag_ratio=0.1), run_time=1.0)
            self.until(tr, 0.82)
            self.play(GrowFromEdge(bars[-1], DOWN), run_time=0.7)
            x10 = self.chip("10 أضعاف!", CORAL, 30, WHITE).next_to(bars[-1], LEFT, buff=0.3).shift(UP * 0.8)
            self.play(FadeIn(x10, scale=1.2), run_time=0.4)
        self.wait(0.5)
        self.clear(keep_chapter=False)

    def ch_gold(self):
        self.chapter(3, "المثال الثاني: الذهب")
        with self.say("gold") as tr:
            t = self.A("الذهب: من المنجم إلى سبيكة المصفاة", 46, GOLD).move_to(UP * 2.3)
            self.play(FadeIn(t), run_time=0.6)
            self.until(tr, 0.3)
            m = self.L("Metalor", 40, WHITE, HEAVY).move_to(UP * 1.0)
            q = self.A("«الحمض النووي للدوريه»", 36, CREAM).next_to(m, DOWN, buff=0.35)
            self.play(FadeIn(m), run_time=0.4)
            self.play(Write(q), run_time=1.0)
            self.until(tr, 0.75)
            dore = self.gold_bar(2.4, 0.9, rough=True).move_to(DOWN * 1.9 + RIGHT * 1.6)
            dl = self.A("دوريه (doré) = ذهب غير نقي يصب في المنجم", 26, WHITE, NORMAL).next_to(dore, LEFT, buff=0.4)
            self.play(FadeIn(dore, shift=UP * 0.3), FadeIn(dl), run_time=0.6)
        self.clear()

        # timeline of 6 icons, right to left
        names = ["في المنجم", "المرجع", "المستوى 1", "المستوى 2", "النتيجة", "بعد التكرير"]
        icons = ["pick", "card_file_box", "bar_chart", "test_tube", "check_mark_button", "coin"]
        xs = [5.6 - i * 2.2 for i in range(6)]
        line = Line([xs[0], 2.2, 0], [xs[-1], 2.2, 0], color=GREY, stroke_width=3)
        nodes = Group()
        for i in range(6):
            ic = self.emo(icons[i], 0.8).move_to([xs[i], 2.6, 0])
            nm = self.A(names[i], 22, GREY, BOLD).move_to([xs[i], 1.75, 0])
            nodes.add(Group(ic, nm))
        self.play(Create(line), run_time=0.6)
        panel = None
        for i in range(6):
            with self.say(f"g{i + 1}") as tr:
                nodes[i][1].set_color(GOLD)
                self.play(FadeIn(nodes[i], shift=DOWN * 0.2), run_time=0.45)
                if i > 0:
                    nodes[i - 1][1].set_color(WHITE)
                new = getattr(self, f"gold_panel{i + 1}")(tr)
                if panel is not None:
                    self.play(FadeOut(panel), run_time=0.3)
                panel = new
                self.play_panel(panel, tr)
        self.clear()

        with self.say("gorder") as tr:
            dore = self.gold_bar(2.2, 0.8, rough=True).move_to(RIGHT * 4.4 + UP * 0.6)
            fp = self.fingerprint(0.45).move_to(dore)
            o = self.chip("الكيمياء ← المصدر", GOLD, 28).next_to(dore, DOWN, buff=0.4)
            self.play(FadeIn(dore), Create(fp), FadeIn(o), run_time=0.8)
            self.until(tr, 0.2)
            bar = self.gold_bar(2.2, 0.8).move_to(LEFT * 4.4 + UP * 0.6)
            sn = self.L("SN 0047213", 20, BLACK).move_to(bar)
            i2 = self.chip("الرقم المختوم ← الهوية", TEAL, 28).next_to(bar, DOWN, buff=0.4)
            fire = self.emo("fire", 0.9).move_to(UP * 0.6)
            a1 = Arrow(dore.get_left(), fire.get_right(), buff=0.25, stroke_width=5, color=GREY)
            a2 = Arrow(fire.get_left(), bar.get_right(), buff=0.25, stroke_width=5, color=GREY)
            self.play(GrowArrow(a1), FadeIn(fire), run_time=0.5)
            self.play(GrowArrow(a2), FadeIn(bar), FadeIn(sn), FadeIn(i2), run_time=0.7)
            self.until(tr, 0.5)
            only = self.A("النقطة الوحيدة التي يطبع فيها شيء على المعدن", 28, CREAM, NORMAL).move_to(UP * 2.4 + LEFT * 2.6)
            self.play(FadeIn(only), Indicate(sn, color=CORAL), run_time=0.8)
            self.until(tr, 0.68)
            ghost = fp.copy()
            self.play(ghost.animate.move_to(fire).set_opacity(0), run_time=1.0)
            rec = self.chip("الرابط يبقى في السجلات فقط", SKY, 30).move_to(DOWN * 2.3)
            self.play(FadeIn(rec, shift=UP * 0.2), run_time=0.5)
        self.clear()

        with self.say("bgr") as tr:
            t = self.L("BGR · Analytical Fingerprint", 36, TEAL, HEAVY).move_to(UP * 2.5)
            st = self.A("الطريقة المخبرية في مثال رواندا", 28, GREY, NORMAL).next_to(t, DOWN, buff=0.2)
            self.play(FadeIn(t), FadeIn(st), run_time=0.6)
            self.until(tr, 0.3)
            steps = [("rock", "عينة 50 إلى 200 غ"), ("microscope", "مجهر إلكتروني"), ("bar_chart", "نحو 50 حبيبة (LA-ICP-MS)"),
                     ("card_file_box", "مقارنة بمناجم مرجعية")]
            g = Group()
            for k, (ic, s) in enumerate(steps):
                e = self.emo(ic, 0.9)
                tx = self.A(s, 22, WHITE, NORMAL)
                g.add(Group(e, tx).arrange(DOWN, buff=0.2))
            g.arrange(LEFT, buff=0.7).move_to(DOWN * 0.2)
            for k, it in enumerate(g):
                self.until(tr, 0.32 + 0.1 * k)
                self.play(FadeIn(it, shift=LEFT * 0.2), run_time=0.4)
            self.until(tr, 0.78)
            ok = self.chip("موثوق", GREEN, 30).move_to(RIGHT * 1.6 + DOWN * 2.3)
            no = self.chip("غير موثوق", CORAL, 30, WHITE).move_to(LEFT * 1.6 + DOWN * 2.3)
            nb = self.A("ليس إثباتا كاملا", 24, GREY, NORMAL).move_to(DOWN * 3.2)
            self.play(FadeIn(ok), FadeIn(no), run_time=0.5)
            self.play(FadeIn(nb), run_time=0.4)
        self.wait(0.5)
        self.clear(keep_chapter=False)

    def play_panel(self, panel, tr):
        anim = getattr(panel, "anim", None)
        self.play(FadeIn(panel[0]), run_time=0.4)
        for frac, mob in getattr(panel, "steps", []):
            self.until(tr, frac)
            self.play(FadeIn(mob, shift=UP * 0.15), run_time=0.45)

    def _panel(self, base, steps):
        p = Group(base, *[m for _, m in steps])
        p.steps = steps
        return p

    def gold_panel1(self, tr):
        dore = self.gold_bar(2.6, 1.0, rough=True).move_to(RIGHT * 3.2 + DOWN * 0.6)
        doc = self.detail(["رقم · وزن · تحليل", "على وثيقة الشحن"], 4.2, GOLD, 26).move_to(LEFT * 2.8 + DOWN * 0.6)
        el = VGroup(*[self.L(s, 26, c) for s, c in (("Ag", GREY), ("Cu", "#E59866"), ("Pb", SKY), ("Se", GREEN), ("Fe", CORAL))])
        el.arrange(RIGHT, buff=0.35).move_to(DOWN * 2.3)
        cap = self.A("الشوائب نفسها هي البصمة، لا يضاف شيء", 26, CREAM, NORMAL).next_to(el, DOWN, buff=0.25)
        return self._panel(dore, [(0.25, doc), (0.6, el), (0.75, cap)])

    def gold_panel2(self, tr):
        mine = self.emo("pick", 1.0).move_to(RIGHT * 4.0 + DOWN * 0.5)
        pits = VGroup(*[self.chip(s, PANEL, 22, WHITE) for s in ("حفرة A", "حفرة B", "منطقة C")]).arrange(DOWN, buff=0.2).move_to(RIGHT * 1.4 + DOWN * 0.5)
        dbx = self.db(1.6, 1.6).move_to(LEFT * 2.0 + DOWN * 0.5)
        lab = self.A("جواز المنجم (بالمعنى المخبري)", 26, GOLD).move_to(DOWN * 2.6)
        return self._panel(Group(mine), [(0.25, pits), (0.5, dbx), (0.72, lab)])

    def gold_panel3(self, tr):
        h = self.L("ED-XRF", 40, TEAL, HEAVY).move_to(RIGHT * 3.4 + UP * 0.4)
        chips = VGroup(*[self.chip(s, PANEL, 24, WHITE) for s in ("نحو 20 عنصرا", "دقائق", "دون تحضير للعينة")]) \
            .arrange(DOWN, buff=0.2).move_to(RIGHT * 3.4 + DOWN * 1.3)
        rng = np.random.default_rng(2)
        ax = Axes(x_range=[0, 6], y_range=[0, 6], x_length=4.0, y_length=3.0, tips=False,
                  axis_config={"color": GREY, "stroke_width": 2}).move_to(LEFT * 2.6 + DOWN * 0.6)
        cl = VGroup()
        for cx, cy, col in ((1.6, 4.2, TEAL), (4.2, 1.8, SKY), (4.4, 4.5, GREY)):
            for _ in range(10):
                cl.add(Dot(ax.c2p(cx + rng.normal(0, 0.35), cy + rng.normal(0, 0.35)), radius=0.06, color=col))
        star = Star(5, outer_radius=0.16, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(ax.c2p(1.7, 4.0))
        st = self.A("PCA / LDA: مقارنة بمرجع المنجم", 22, CREAM, NORMAL).next_to(ax, DOWN, buff=0.2)
        hit = self.chip("نسبة الإصابة > 95%", GREEN, 28).move_to(LEFT * 2.6 + UP * 1.4)
        return self._panel(h, [(0.15, chips), (0.5, VGroup(ax, cl)), (0.6, VGroup(star, st)), (0.85, hit)])

    def gold_panel4(self, tr):
        h = self.L("MC-ICP-MS", 40, GOLD, HEAVY).move_to(UP * 0.6)
        s = self.A("نظائر الرصاص: فقط عندما يكون المستوى 1 غير واضح", 28, WHITE, NORMAL).next_to(h, DOWN, buff=0.4)
        c1 = self.chip("أبطأ وأغلى", CORAL, 28, WHITE).move_to(RIGHT * 2.2 + DOWN * 1.9)
        c2 = self.chip("يصعب جدا تزويره", GREEN, 28).move_to(LEFT * 2.2 + DOWN * 1.9)
        return self._panel(h, [(0.2, s), (0.65, c1), (0.8, c2)])

    def gold_panel5(self, tr):
        sq = VGroup()
        for k in range(100):
            col = GREEN if k < 98 else "#F39C12"
            sq.add(Square(0.24, fill_color=col, fill_opacity=1, stroke_width=0))
        sq.arrange_in_grid(rows=10, cols=10, buff=0.06).move_to(RIGHT * 3.0 + DOWN * 0.7)
        c1 = self.chip("98 مصدرا مؤكدا", GREEN, 28).move_to(LEFT * 2.6 + UP * 0.4)
        c2 = self.chip("2 تحت التنبيه", "#F39C12", 28).move_to(LEFT * 2.6 + DOWN * 0.5)
        c3 = self.chip("1 عينة متلاعب بها كشفت", CORAL, 28, WHITE).move_to(LEFT * 2.6 + DOWN * 1.4)
        c4 = self.chip("خلط 10% فقط يكشف", SKY, 28).move_to(LEFT * 2.6 + DOWN * 2.5)
        return self._panel(sq, [(0.25, c1), (0.4, c2), (0.55, c3), (0.8, c4)])

    def gold_panel6(self, tr):
        bar = self.gold_bar(2.8, 1.0).move_to(RIGHT * 3.2 + DOWN * 0.4)
        sn = self.L("SN 0047213", 20, BLACK).move_to(bar)
        q = self.qr(0.9, 3).move_to(RIGHT * 3.2 + DOWN * 2.1)
        f = self.A("علامة أمنية «تشبه جواز السبيكة»", 28, WHITE, NORMAL).move_to(LEFT * 2.6 + UP * 0.2)
        cam = Group(self.emo("camera", 0.8), self.A("قارئ رموز أو كاميرا عالية الدقة", 24, CREAM, NORMAL)).arrange(LEFT, buff=0.25).move_to(LEFT * 2.6 + DOWN * 0.9)
        dbx = Group(self.db(1.0, 0.9), self.L("LBMA Gold Bar Integrity", 22, SKY)).arrange(LEFT, buff=0.3).move_to(LEFT * 2.6 + DOWN * 2.2)
        return self._panel(Group(bar, sn), [(0.3, f), (0.4, q), (0.62, cam), (0.82, dbx)])

    def ch_fraud(self):
        self.chapter(4, "كيف يكشف الغش؟")
        with self.say("fraud") as tr:
            t = self.A("خمس حيل، وكيف يكشفها النظام", 46, WHITE).move_to(UP * 2.6)
            self.play(FadeIn(t), run_time=0.6)
        tricks = [("خلط خام مهرب بدفعة قانونية", "الوزن الخارج > الداخل، أو البصمة لا تطابق"),
                  ("منجم صغير يبيض خام غيره", "الإنتاج > الحجم والعمال والترخيص"),
                  ("وسم معاد أو منسوخ", "كل رقم يستعمل مرة واحدة"),
                  ("كيس فتح في الطريق", "ختم مكسور أو وزن مختلف"),
                  ("وثائق مزورة عند التصدير", "مطابقة سجلات كتبها آخرون")]
        rows = VGroup()
        for k, (a, b) in enumerate(tricks):
            y = 1.5 - k * 1.05
            l = self.card(5.4, 0.85, CORAL).move_to([3.6, y, 0])
            lt = self.A(a, 24, WHITE)
            if lt.width > 5.0:
                lt.scale_to_fit_width(5.0)
            r = self.card(6.6, 0.85, GREEN).move_to([-3.1, y, 0])
            rt_ = self.A(b, 23, WHITE, NORMAL)
            if rt_.width > 6.2:
                rt_.scale_to_fit_width(6.2)
            ar = Arrow([0.85, y, 0], [0.25, y, 0], buff=0, stroke_width=5, color=GREY, max_tip_length_to_length_ratio=0.5)
            rows.add(VGroup(VGroup(l, lt.move_to(l)), ar, VGroup(r, rt_.move_to(r))))
        for k in range(5):
            with self.say(f"f{k + 1}") as tr:
                self.play(FadeIn(rows[k][0], shift=LEFT * 0.3), run_time=0.45)
                self.until(tr, 0.42)
                self.play(GrowArrow(rows[k][1]), FadeIn(rows[k][2], shift=LEFT * 0.3), run_time=0.5)
        self.wait(0.4)
        self.clear()

        with self.say("weak") as tr:
            t = self.A("نقطة الضعف: الخطوة الأولى", 46, CORAL).move_to(UP * 2.4)
            self.play(FadeIn(t), run_time=0.5)
            bag = self.bag().scale(0.9).move_to(RIGHT * 3.4 + DOWN * 0.5)
            ck = self.emo("check_mark_button", 0.6).next_to(bag, RIGHT, buff=0.2)
            q = self.emo("red_question_mark", 0.8).next_to(bag, LEFT, buff=0.3)
            self.play(FadeIn(bag), FadeIn(ck), run_time=0.5)
            s1 = self.A("الوسم يثبت أن الكيس وسم، لا أن الخام جاء من ذلك المنجم", 26, WHITE, NORMAL).move_to(UP * 1.35)
            self.play(FadeIn(s1), FadeIn(q, scale=0.6), run_time=0.6)
            self.until(tr, 0.35)
            big = self.L("80–90%", 84, CORAL, HEAVY).move_to(LEFT * 2.8 + DOWN * 0.1)
            gw = VGroup(self.A("من المعادن الموسومة في منطقتين من شرق الكونغو", 26, CREAM, NORMAL),
                        self.A("جاءت من مصادر غير مشروعة، بداية عام 2021", 26, CREAM, NORMAL)).arrange(DOWN, buff=0.15)
            gw.scale_to_fit_width(min(gw.width, 6.6)).next_to(big, DOWN, buff=0.25)
            src = self.L("Global Witness", 24, GREY).next_to(gw, DOWN, buff=0.15)
            self.play(FadeIn(big, scale=1.2), run_time=0.6)
            self.play(FadeIn(gw), FadeIn(src), run_time=0.6)
            self.until(tr, 0.78)
            c1 = self.chip("رقابة مستقلة ضعيفة", PANEL, 26, WHITE).move_to(RIGHT * 2.2 + DOWN * 2.9)
            c2 = self.chip("تضارب المصالح", PANEL, 26, WHITE).move_to(LEFT * 2.2 + DOWN * 2.9)
            self.play(FadeIn(c1), FadeIn(c2), run_time=0.5)
        self.clear()

        with self.say("lessons") as tr:
            t = self.A("ثلاثة دروس", 48, GOLD).move_to(UP * 2.6)
            self.play(FadeIn(t), run_time=0.5)
            ls = [("balance_scale", "عون الوسم مستقل عن البائع"), ("bar_chart", "الإنتاج مقابل الطاقة الحقيقية للمنجم"),
                  ("test_tube", "فحوص مخبرية عشوائية")]
            g = Group()
            for ic, s in ls:
                c = self.card(4.2, 2.6, GOLD)
                e = self.emo(ic, 0.9).move_to(c.get_center() + UP * 0.5)
                tx = self.A(s, 24, WHITE, NORMAL)
                if tx.width > 3.8:
                    tx.scale_to_fit_width(3.8)
                tx.move_to(c.get_center() + DOWN * 0.6)
                g.add(Group(c, e, tx))
            g.arrange(LEFT, buff=0.35).move_to(DOWN * 0.3)
            for k, it in enumerate(g):
                self.until(tr, 0.12 + 0.27 * k)
                self.play(FadeIn(it, shift=UP * 0.2), run_time=0.5)
        self.wait(0.5)
        self.clear(keep_chapter=False)

    def ch_algeria(self):
        self.chapter(5, "مشروع تجريبي في الجزائر")
        with self.say("alg") as tr:
            t = self.A("مشروع تجريبي في الجزائر", 54, GREEN).move_to(UP * 1.4)
            s = self.A("نسخ سلسلة رواندا تقريبا خطوة بخطوة، مع تحسينات", 32, WHITE, NORMAL).next_to(t, DOWN, buff=0.4)
            self.play(Write(t), run_time=1.0)
            self.until(tr, 0.4)
            self.play(FadeIn(s, shift=UP * 0.2), run_time=0.6)
        self.clear()

        items = [("mobile_phone", "الوسم", ["ختم مرقم يكشف العبث + رمز QR", "مسح بالهاتف: الموقع، صورة، الوزن", "للذهب: رقم وورقة تحليل لكل سبيكة"]),
                 ("card_file_box", "السجلات", ["قاعدة بيانات وطنية واحدة", "كل مسح موقع من صاحبه", "لا يمكن تعديل قيد قديم"]),
                 ("high_voltage", "فحوص آلية", ["توازن الكتلة في كل خطوة", "استعمال واحد لكل وسم", "الإنتاج مقابل طاقة الترخيص"]),
                 ("test_tube", "بصمة مخبرية عشوائية", ["عينة مرجعية من كل منجم", "مثلا دفعة من كل 20 + كل دفعة مشبوهة", "XRF أولا، ثم النظائر عند الشك"]),
                 ("balance_scale", "أعوان مستقلون", ["عون الوسم يعمل للدولة", "أو لطرف ثالث", "لا للبائع"])]
        mini = Group()
        for k, (ic, name, _) in enumerate(items):
            c = self.card(2.5, 1.2, GREY)
            e = self.emo(ic, 0.5).move_to(c.get_right() + LEFT * 0.4)
            tx = self.A(name, 21, WHITE)
            if tx.width > 1.7:
                tx.scale_to_fit_width(1.7)
            tx.next_to(e, LEFT, buff=0.15)
            mini.add(Group(c, e, tx))
        mini.arrange(LEFT, buff=0.2).move_to(UP * 2.3)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in mini], lag_ratio=0.1), run_time=1.0)
        cur = None
        for k, (ic, name, lines) in enumerate(items):
            with self.say(f"a{k + 1}") as tr:
                self.play(mini[k][0].animate.set_stroke(GREEN, 4), run_time=0.3)
                if k > 0:
                    mini[k - 1][0].set_stroke(GREY, 3)
                e = self.emo(ic, 1.4).move_to(RIGHT * 4.3 + DOWN * 0.9)
                h = self.A(name, 40, GREEN).move_to(LEFT * 0.4 + UP * 0.6)
                ls = VGroup(*[self.A(s, 27, WHITE, NORMAL) for s in lines]).arrange(DOWN, aligned_edge=RIGHT, buff=0.3)
                if ls.width > 8.0:
                    ls.scale_to_fit_width(8.0)
                ls.next_to(h, DOWN, buff=0.4).align_to(h, RIGHT)
                grp = Group(e, h, ls)
                if cur is not None:
                    self.play(FadeOut(cur), run_time=0.3)
                self.play(FadeIn(e, scale=0.6), FadeIn(h), run_time=0.5)
                cur = grp
                for j, l in enumerate(ls):
                    self.until(tr, 0.12 + 0.28 * j)
                    self.play(FadeIn(l, shift=LEFT * 0.2), run_time=0.4)
                if k == 0:
                    q = self.qr(0.9).next_to(e, DOWN, buff=0.3)
                    self.play(FadeIn(q), run_time=0.3)
                    cur = Group(grp, q)
                if k == 3:
                    lab = self.A("مختبرات الجامعات / مراكز من نوع CRAPC", 24, CREAM, NORMAL).next_to(ls, DOWN, buff=0.35).align_to(ls, RIGHT)
                    self.until(tr, 0.82)
                    self.play(FadeIn(lab), run_time=0.4)
                    cur = Group(grp, lab)
        self.clear()

        with self.say("mag") as tr:
            mg = self.emo("magnet", 1.1).move_to(RIGHT * 5.9 + UP * 2.0)
            t = self.A("الفكرة المغناطيسية = المستوى 1", 38, SKY).move_to(RIGHT * 0.6 + UP * 2.1)
            self.play(FadeIn(mg, scale=0.6), FadeIn(t), run_time=0.6)
            ch = VGroup(*[self.chip(s, PANEL, 24, WHITE) for s in ("فرز سريع ورخيص", "خامات الحديد والمنغنيز", "يقاس من عينة صغيرة")]) \
                .arrange(DOWN, aligned_edge=RIGHT, buff=0.25).move_to(RIGHT * 4.0 + DOWN * 0.6)
            for k, c in enumerate(ch):
                self.until(tr, 0.15 + 0.15 * k)
                self.play(FadeIn(c, shift=LEFT * 0.2), run_time=0.4)
            self.until(tr, 0.6)
            ax = Axes(x_range=[-3, 3], y_range=[-1.2, 1.2], x_length=5.6, y_length=3.4, tips=False,
                      axis_config={"color": GREY, "stroke_width": 2}).move_to(LEFT * 2.8 + DOWN * 0.6)
            xl = self.L("H", 24, GREY).next_to(ax.x_axis, RIGHT, buff=0.1)
            yl = self.L("M", 24, GREY).next_to(ax.y_axis, UP, buff=0.1)
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.6)
            curves = VGroup()
            for a, b, col in ((1.0, 1.0, TEAL), (0.6, 0.75, GOLD), (1.6, 0.55, CORAL)):
                curves.add(ax.plot(lambda x, a=a, b=b: b * np.tanh(x / a), x_range=[-3, 3], color=col, stroke_width=5))
            self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.3), run_time=1.6)
            tag = self.chip("لم تختبر بعد: 3 إلى 5 مناجم؟", CORAL, 26, WHITE).next_to(ax, DOWN, buff=0.25)
            self.play(FadeIn(tag), run_time=0.4)
        self.clear()

        with self.say("chains") as tr:
            t = self.A("سلسلتان مناسبتان للتجربة", 42, WHITE).move_to(UP * 2.7)
            self.play(FadeIn(t), run_time=0.5)
            c1 = self.card(5.8, 4.2, TEAL).move_to(RIGHT * 3.3 + DOWN * 0.5)
            h1 = self.A("مركز الزنك والرصاص", 32, TEAL).move_to(c1.get_top() + DOWN * 0.55)
            l1 = VGroup(*[self.A(s, 24, WHITE, NORMAL) for s in ("مواقع كبيرة قليلة", "شحنات سائبة يسهل وزنها")]).arrange(DOWN, buff=0.25).next_to(h1, DOWN, buff=0.45)
            b1 = self.chip("أسهل في التشغيل", TEAL, 26).move_to(c1.get_bottom() + UP * 0.6)
            self.play(FadeIn(c1), FadeIn(h1), run_time=0.5)
            self.play(FadeIn(l1), run_time=0.5)
            self.until(tr, 0.38)
            c2 = self.card(5.8, 4.2, GOLD).move_to(LEFT * 3.3 + DOWN * 0.5)
            h2 = self.A("الذهب الحرفي", 32, GOLD).move_to(c2.get_top() + DOWN * 0.55)
            l2 = VGroup(*[self.A(s, 24, WHITE, NORMAL) for s in ("قيمة عالية", "خطر تهريب مرتفع", "اهتمام كبير من المشترين")]).arrange(DOWN, buff=0.25).next_to(h2, DOWN, buff=0.35)
            b2 = self.chip("أقوى حجة سياسيا", GOLD, 26).move_to(c2.get_bottom() + UP * 0.6)
            self.play(FadeIn(c2), FadeIn(h2), run_time=0.5)
            self.play(FadeIn(l2), run_time=0.5)
            self.until(tr, 0.8)
            self.play(FadeIn(b1, scale=1.1), run_time=0.4)
            self.play(FadeIn(b2, scale=1.1), run_time=0.4)
        self.wait(0.5)
        self.clear(keep_chapter=False)

    def ch_end(self):
        self.chapter(6, "الخلاصة")
        with self.say("end") as tr:
            items = [(self.qr(1.2), "الوسم", "من أنت؟", TEAL), (self.fingerprint(0.7), "البصمة", "من أين جئت؟", GOLD),
                     (None, "الجواز", "يحفظ القصة كلها", SKY)]
            g = Group()
            for icon, name, q, col in items:
                c = self.card(4.0, 3.8, col)
                if icon is None:
                    icon = self.emo("passport_control", 1.3)
                icon.move_to(c.get_center() + UP * 0.7)
                n = self.A(name, 34, col).move_to(c.get_center() + DOWN * 0.55)
                qq = self.A(q, 28, WHITE, NORMAL).move_to(c.get_center() + DOWN * 1.25)
                g.add(Group(c, icon, n, qq))
            g.arrange(LEFT, buff=0.4).move_to(DOWN * 0.3)
            for k, it in enumerate(g):
                self.until(tr, 0.08 + 0.3 * k)
                self.play(FadeIn(it, shift=UP * 0.2), run_time=0.6)
        self.wait(1.5)
        self.clear(keep_chapter=False)
        # sources slide (no branded outro: only the small corner logo)
        h = self.A("المصادر", 44, GOLD).move_to(UP * 2.8)
        ls = VGroup(*[self.L("•  " + s, 22, WHITE, NORMAL) for s in SOURCES]).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        ls.next_to(h, DOWN, buff=0.5)
        b = self.A("المحتوى مبني على ملخص «How a mineral passport works, step by step» (ديسمبر 2026). الصوت والرسوم منجزة بأدوات الذكاء الاصطناعي.", 20, GREY, NORMAL)
        b.scale_to_fit_width(min(b.width, 12.5)).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(h), LaggedStart(*[FadeIn(x) for x in ls], lag_ratio=0.1), FadeIn(b), run_time=1.2)
        self.wait(7)


# ---------------------------------------------------------------------------------------------
# SHORT VERSION (~5 min): one worked example, then fraud attempts and real-world evidence.
#     manim -qh mineral_passport.py MineralPassportShortAR
# The example (mine "A", tag DZ-0473, 20 big bags of zinc-lead concentrate) is ILLUSTRATIVE,
# built on the Rwanda tag-and-logbook chain and the pilot design in the brief.
# ---------------------------------------------------------------------------------------------
N2 = {
    "hook": "كَيْفَ يَعْرِفُ المُشْتَرِي أَنَّ شُحْنَةً مِنَ المَعْدِنِ جَاءَتْ فِعْلًا مِنَ المَنْجَمِ المُصَرَّحِ بِهِ، وَلَيْسَتْ خَامًا مُهَرَّبًا؟ "
            "الجَوَابُ: جَوَازُ السَّفَرِ المَعْدِنِيُّ. وَأَفْضَلُ طَرِيقَةٍ لِفَهْمِهِ أَنْ نَتْبَعَ كِيسًا وَاحِدًا، مِنَ المَنْجَمِ إِلَى المَصْهَرِ.",
    "idea": "لَكِنْ قَبْلَ ذَلِكَ، ثَلَاثُ كَلِمَاتٍ. الوَسْمُ: خَتْمٌ مُرَقَّمٌ عَلَيْهِ رَمْزُ اسْتِجَابَةٍ سَرِيعَةٍ، يُغْلَقُ عَلَى الكِيسِ، وَيَقُولُ: أَيُّ دُفْعَةٍ هَذِهِ. "
            "وَالجَوَازُ: مَلَفٌّ رَقْمِيٌّ يُسَجِّلُ كُلَّ مَا حَدَثَ لِهَذَا الرَّقْمِ. "
            "وَالبَصْمَةُ: كِيمْيَاءُ المَعْدِنِ نَفْسِهِ، تُقَاسُ فِي المُخْتَبَرِ، وَتَقُولُ: مِنْ أَيِّ مَنْجَمٍ جَاءَ.",
    "ex": "مِثَالُنَا فَرْضِيٌّ، لَكِنَّهُ مَبْنِيٌّ عَلَى أَنْظِمَةٍ تَعْمَلُ فِعْلًا: كِيسٌ كَبِيرٌ مِنْ مُرَكَّزِ الزِّنْكِ وَالرَّصَاصِ، "
          "يَخْرُجُ مِنْ مَنْجَمٍ جَزَائِرِيٍّ، نُسَمِّيهِ: المَنْجَمَ أَلِف.",
    "e1": "المَحَطَّةُ الأُولَى: المَنْجَمُ. عَوْنٌ مُسْتَقِلٌّ، يَعْمَلُ لِلدَّوْلَةِ لَا لِلْبَائِعِ، يَزِنُ الكِيسَ: أَلْفُ كِيلُوغْرَامٍ. "
          "ثُمَّ يُغْلِقُ عَلَيْهِ الخَتْمَ رَقْمَ: دِي زَد، صِفْر، أَرْبَعَة، سَبْعَة، ثَلَاثَة، وَيَمْسَحُهُ بِهَاتِفِهِ. "
          "فَيُسَجِّلُ التَّطْبِيقُ الوَزْنَ، وَالمَوْقِعَ، وَالتَّارِيخَ، وَصُورَةً. هَذَا هُوَ السَّطْرُ الأَوَّلُ فِي الجَوَازِ.",
    "e2": "المَحَطَّةُ الثَّانِيَةُ: النَّقْلُ. تَحْمِلُ الشَّاحِنَةُ الكِيسَ فِي طَرِيقٍ مَعْرُوفٍ. عِنْدَ الوُصُولِ، يُمْسَحُ الخَتْمُ مِنْ جَدِيدٍ: "
          "الخَتْمُ سَلِيمٌ، وَالوَزْنُ أَلْفُ كِيلُوغْرَامٍ. لَا شَيْءَ تَغَيَّرَ. سَطْرٌ ثَانٍ فِي الجَوَازِ.",
    "e3": "المَحَطَّةُ الثَّالِثَةُ: المُصَدِّرُ. يَجْمَعُ عِشْرِينَ كِيسًا مِثْلَهُ فِي دُفْعَةِ تَصْدِيرٍ وَاحِدَةٍ، وَيَضَعُ عَلَيْهَا وَسْمًا جَدِيدًا. "
          "وَالسِّجِلُّ يَرْبِطُ الأَوْسَامَ العِشْرِينَ القَدِيمَةَ بِالوَسْمِ الجَدِيدِ، وَيُقَارِنُ: عِشْرُونَ طُنًّا دَخَلَتْ، وَعِشْرُونَ طُنًّا خَرَجَتْ. الحِسَابُ صَحِيحٌ.",
    "e4": "المَحَطَّةُ الرَّابِعَةُ: الفَحْصُ المُخْتَبَرِيُّ. النِّظَامُ يَخْتَارُ عَشْوَائِيًّا دُفْعَةً مِنْ كُلِّ عِشْرِينَ، وَهَذِهِ المَرَّةَ وَقَعَ الاخْتِيَارُ عَلَى دُفْعَتِنَا. "
          "تُؤْخَذُ عَيِّنَةٌ صَغِيرَةٌ، وَتُحَلَّلُ بِالأَشِعَّةِ السِّينِيَّةِ الفَلُورِيَّةِ فِي دَقَائِقَ، ثُمَّ تُقَارَنُ بِبَصْمَةِ المَنْجَمِ أَلِف، المَحْفُوظَةِ مُسْبَقًا. "
          "النَّتِيجَةُ: مُطَابِقَةٌ. وَلَوْ كَانَتْ غَيْرَ وَاضِحَةٍ، لَانْتَقَلْنَا إِلَى تَحْلِيلِ النَّظَائِرِ، وَهُوَ أَدَقُّ وَأَغْلَى.",
    "e5": "المَحَطَّةُ الأَخِيرَةُ: المَصْهَرُ. يَزِنُ الشُّحْنَةَ عِنْدَ وُصُولِهَا، وَيَمْسَحُ الوَسْمَ، فَيَرَى القِصَّةَ كُلَّهَا: مِنْ أَيِّ مَنْجَمٍ، وَمَنْ وَزَنَهَا، "
          "وَأَيْنَ مَرَّتْ، وَنَتِيجَةَ المُخْتَبَرِ. هَذِهِ الشُّحْنَةُ لَهَا جَوَازُ سَفَرٍ كَامِلٌ.",
    "f0": "وَالآنَ، مَاذَا لَوْ حَاوَلَ أَحَدٌ الغِشَّ؟",
    "f1": "الحِيلَةُ الأُولَى: عِنْدَ المُصَدِّرِ، تُخْلَطُ ثَلَاثَةُ أَطْنَانٍ مِنْ خَامٍ مُهَرَّبٍ بِالدُّفْعَةِ. لَكِنَّ الحِسَابَ لَا يَكْذِبُ: "
          "عِشْرُونَ طُنًّا دَخَلَتْ، وَثَلَاثَةٌ وَعِشْرُونَ طُنًّا خَرَجَتْ. يَظْهَرُ التَّنْبِيهُ فَوْرًا، وَيَزُورُ فَرِيقٌ مَيْدَانِيٌّ المَوْقِعَ.",
    "f2": "الحِيلَةُ الثَّانِيَةُ: يُنْسَخُ الخَتْمُ، وَيُوضَعُ عَلَى كِيسٍ آخَرَ. لَكِنَّ كُلَّ رَقْمٍ يُسْتَعْمَلُ مَرَّةً وَاحِدَةً فَقَطْ؛ "
          "فَحِينَ يُمْسَحُ لِلْمَرَّةِ الثَّانِيَةِ، تَرْفُضُهُ قَاعِدَةُ البَيَانَاتِ.",
    "f3": "وَالحِيلَةُ الأَخْطَرُ: أَنْ يُوسَمَ خَامٌ مُهَرَّبٌ فِي مَنْجَمٍ قَانُونِيٍّ مِنَ البِدَايَةِ. هُنَا لَا يَكْفِي الوَسْمُ، وَنَحْتَاجُ إِلَى أَمْرَيْنِ: "
          "مُقَارَنَةِ إِنْتَاجِ كُلِّ مَنْجَمٍ بِطَاقَتِهِ الحَقِيقِيَّةِ، وَالبَصْمَةِ المُخْتَبَرِيَّةِ، لِأَنَّ كِيمْيَاءَ الخَامِ تَكْشِفُ مَصْدَرَهُ.",
    "real": "وَهَلْ هَذَا يَعْمَلُ فِي الوَاقِعِ؟ فِي رُوَانْدَا، غَطَّى نِظَامُ الأَوْسَامِ أَكْثَرَ مِنْ أَلْفِ مَوْقِعِ تَعْدِينٍ سَنَةَ أَلْفَيْنِ وَوَاحِدٍ وَعِشْرِينَ. "
            "وَفِي سُوِيسْرَا، اخْتَبَرَتْ مِصْفَاةُ مِيتَالُورْ البَصْمَةَ الكِيمْيَائِيَّةَ عَلَى مِئَةِ سَبِيكَةِ ذَهَبٍ: تَأَكَّدَ مَصْدَرُ ثَمَانٍ وَتِسْعِينَ، "
            "وَأَمْكَنَ كَشْفُ خَلْطٍ لَا يَتَجَاوَزُ عَشَرَةً فِي المِئَةِ. لَكِنْ فِي شَرْقِ الكُونْغُو، حِينَ كَانَتِ الرَّقَابَةُ ضَعِيفَةً، "
            "وُسِمَتْ مَعَادِنُ مُهَرَّبَةٌ فِي مَنَاجِمَ قَانُونِيَّةٍ. وَالدَّرْسُ: الأَوْسَامُ وَحْدَهَا لَا تَكْفِي.",
    "end": "الخُلَاصَةُ: الوَسْمُ يَقُولُ: مَنْ أَنْتَ؟ وَالبَصْمَةُ تَقُولُ: مِنْ أَيْنَ جِئْتَ؟ وَالجَوَازُ يَحْفَظُ القِصَّةَ كُلَّهَا.",
}


class MineralPassportShortAR(MineralPassportAR):
    NARR = N2
    ST_X = [5.4, 2.7, 0.0, -2.7, -5.4]
    ST_Y = 1.95

    def construct(self):
        self.s_hook()
        self.s_idea()
        self.s_example()
        self.s_fraud()
        self.s_real()
        self.s_end()

    # ---- pieces ----
    def badge(self, name):
        t = self.A(name, 28, WHITE)
        bar = Rectangle(width=0.12, height=0.55, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        g = VGroup(t, bar).arrange(RIGHT, buff=0.2).to_corner(UR, buff=0.35)
        if self.chap is None:
            self.play(FadeIn(g, shift=LEFT * 0.3), run_time=0.5)
        else:
            self.play(FadeOut(self.chap), FadeIn(g, shift=LEFT * 0.3), run_time=0.5)
        self.chap = g

    def scale_display(self, txt, color=GREEN):
        box = RoundedRectangle(width=2.6, height=1.0, corner_radius=0.12, fill_color="#0B1220", fill_opacity=1,
                               stroke_color=GREY, stroke_width=3)
        t = self.L(txt, 36, color, HEAVY).move_to(box)
        base = Rectangle(width=3.0, height=0.25, fill_color=GREY, fill_opacity=1, stroke_width=0).next_to(box, DOWN, buff=0.08)
        return VGroup(box, t, base)

    def mini_bars(self, vals, color, w=2.4):
        bars = VGroup(*[Rectangle(width=0.28, height=v, fill_color=color, fill_opacity=1, stroke_width=0) for v in vals])
        bars.arrange(RIGHT, buff=0.1, aligned_edge=DOWN)
        base = Line(bars.get_corner(DL) + LEFT * 0.1, bars.get_corner(DR) + RIGHT * 0.1, color=GREY, stroke_width=2)
        return VGroup(bars, base)

    # ---- scenes ----
    def s_hook(self):
        with self.say("hook") as tr:
            ship = self.emo("ship", 1.4).move_to(RIGHT * 3.2 + UP * 1.2)
            q = self.emo("red_question_mark", 1.1).move_to(RIGHT * 1.6 + UP * 1.9)
            self.play(FadeIn(ship, shift=LEFT * 0.4), FadeIn(q, scale=0.6), run_time=0.8)
            m = self.emo("pick", 1.2).move_to(LEFT * 3.2 + UP * 1.2)
            x = self.emo("prohibited", 1.0).move_to(LEFT * 1.4 + UP * 1.2)
            self.play(FadeIn(m), FadeIn(x), run_time=0.6)
            self.until(tr, 0.42)
            title = self.A("جواز السفر المعدني", 70, GOLD, HEAVY).move_to(DOWN * 1.0)
            self.play(Write(title), run_time=1.2)
            self.until(tr, 0.7)
            sub = self.A("مثال: نتبع كيسا واحدا من المنجم إلى المصهر", 34, WHITE, NORMAL).next_to(title, DOWN, buff=0.4)
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.6)
        self.clear(keep_chapter=False)

    def s_idea(self):
        with self.say("idea") as tr:
            cards = []
            data = [(self.qr(1.1), "الوسم", "أي دفعة هذه؟", TEAL), (None, "الجواز", "ملف رقمي لكل الأحداث", SKY),
                    (self.fingerprint(0.65), "البصمة", "من أي منجم جاء؟", GOLD)]
            g = Group()
            for icon, name, q, col in data:
                c = self.card(4.0, 3.9, col)
                if icon is None:
                    icon = self.emo("passport_control", 1.2)
                icon.move_to(c.get_center() + UP * 0.75)
                n = self.A(name, 36, col).move_to(c.get_center() + DOWN * 0.55)
                qq = self.A(q, 26, WHITE, NORMAL).move_to(c.get_center() + DOWN * 1.25)
                g.add(Group(c, icon, n, qq))
            g.arrange(LEFT, buff=0.4).move_to(DOWN * 0.1)
            for k, frac in enumerate((0.1, 0.42, 0.62)):
                self.until(tr, frac)
                self.play(FadeIn(g[k], shift=UP * 0.2), run_time=0.6)
        self.wait(0.3)
        self.clear(keep_chapter=False)

    def s_example(self):
        self.badge("مثال: كيس واحد من المنجم إلى المصهر")
        with self.say("ex") as tr:
            t = self.chip("مثال توضيحي، مبني على أنظمة تعمل فعلا", PANEL, 28, CREAM).move_to(UP * 1.6)
            self.play(FadeIn(t), run_time=0.5)
            bag = self.bag("DZ-0473").scale(1.2).move_to(DOWN * 0.6)
            self.play(FadeIn(bag, shift=UP * 0.3), run_time=0.6)
            self.until(tr, 0.45)
            c1 = self.chip("مركز الزنك والرصاص · 1 طن", GOLD, 28).move_to(DOWN * 2.6 + RIGHT * 2.8)
            c2 = self.chip("المنجم أ (الجزائر)", TEAL, 28).move_to(DOWN * 2.6 + LEFT * 2.8)
            self.play(FadeIn(c1), run_time=0.4)
            self.until(tr, 0.75)
            self.play(FadeIn(c2), run_time=0.4)
        self.clear()

        # journey row + passport + action area
        icons = ["pick", "delivery_truck", "factory", "test_tube", "fire"]
        names = ["المنجم", "النقل", "المصدر", "المختبر", "المصهر"]
        road = Line([self.ST_X[0], self.ST_Y - 0.05, 0], [self.ST_X[-1], self.ST_Y - 0.05, 0], color=GREY, stroke_width=3)
        sts = Group()
        for x, ic, nm in zip(self.ST_X, icons, names):
            e = self.emo(ic, 0.75).move_to([x, self.ST_Y + 0.15, 0])
            d = Dot([x, self.ST_Y - 0.05, 0], radius=0.09, color=GREY)
            l = self.A(nm, 22, GREY).move_to([x, self.ST_Y - 0.45, 0])
            sts.add(Group(e, d, l))
        pc = self.card(6.4, 4.3, SKY).move_to(LEFT * 3.45 + DOWN * 1.5)
        ph = Group(self.emo("passport_control", 0.55), self.A("جواز الدفعة", 28, SKY)).arrange(LEFT, buff=0.2)
        ph.move_to(pc.get_top() + DOWN * 0.45).align_to(pc, RIGHT).shift(LEFT * 0.3)
        pid = self.L("DZ-0473", 24, WHITE, HEAVY).move_to(pc.get_top() + DOWN * 0.45).align_to(pc, LEFT).shift(RIGHT * 0.3)
        self.play(Create(road), LaggedStart(*[FadeIn(s) for s in sts], lag_ratio=0.1), run_time=1.0)
        self.play(FadeIn(pc), FadeIn(ph), FadeIn(pid), run_time=0.5)
        token = self.bag("").scale(0.32).move_to([self.ST_X[0], self.ST_Y + 0.85, 0])
        self.play(FadeIn(token), run_time=0.3)
        self.entries = VGroup()
        self.pc = pc

        def entry(txt, color=GREEN):
            d = Dot(radius=0.08, color=color)
            t = self.A(txt, 22, WHITE, NORMAL)
            if t.width > 5.4:
                t.scale_to_fit_width(5.4)
            row = VGroup(t, d).arrange(RIGHT, buff=0.2)
            y = pc.get_top()[1] - 1.05 - 0.6 * len(self.entries)
            row.move_to([0, y, 0]).align_to(pc, RIGHT).shift(LEFT * 0.35)
            self.entries.add(row)
            self.play(FadeIn(row, shift=LEFT * 0.2), Indicate(pc, color=SKY, scale_factor=1.02), run_time=0.6)

        def go(i):
            anims = [token.animate.move_to([self.ST_X[i], self.ST_Y + 0.85, 0])]
            anims.append(sts[i][2].animate.set_color(GOLD))
            if i > 0:
                anims.append(sts[i - 1][2].animate.set_color(WHITE))
            self.play(*anims, run_time=0.8)

        AX = RIGHT * 3.6 + DOWN * 1.5   # action area centre
        act = None

        def swap(new):
            nonlocal act
            if act is not None:
                self.play(FadeOut(act), run_time=0.3)
            act = new

        # 1. mine
        with self.say("e1") as tr:
            go(0)
            b = self.bag("").scale(0.9).move_to(AX + RIGHT * 1.6 + UP * 0.3)
            sc = self.scale_display("1000 kg").scale(0.8).move_to(AX + LEFT * 1.2 + UP * 0.6)
            ag = self.chip("عون مستقل (الدولة)", TEAL, 22).move_to(AX + DOWN * 1.6)
            self.play(FadeIn(b), FadeIn(ag), run_time=0.5)
            self.until(tr, 0.2)
            self.play(FadeIn(sc, shift=DOWN * 0.2), run_time=0.5)
            self.until(tr, 0.38)
            tag = self.L("DZ-0473", 22, BLACK, HEAVY)
            tg = VGroup(RoundedRectangle(width=1.6, height=0.45, corner_radius=0.08, fill_color=CREAM, fill_opacity=1,
                                         stroke_color=GOLD, stroke_width=2), tag)
            tag.move_to(tg[0])
            tg.move_to(b.get_center() + UP * 0.1)
            self.play(FadeIn(tg, scale=1.4), run_time=0.5)
            self.until(tr, 0.6)
            phone = self.emo("mobile_phone", 1.0).move_to(AX + LEFT * 1.2 + DOWN * 0.6)
            beam = DashedLine(phone.get_right(), tg.get_left(), color=TEAL, stroke_width=3)
            info = self.A("الوزن · الموقع GPS · التاريخ · صورة", 20, CREAM, NORMAL).next_to(ag, UP, buff=0.15)
            self.play(FadeIn(phone), Create(beam), run_time=0.5)
            self.play(FadeIn(info), run_time=0.4)
            self.until(tr, 0.85)
            entry("المنجم أ · 1000 كغ · GPS · صورة · عون مستقل")
            swap(Group(b, sc, ag, tg, phone, beam, info))
        # 2. transport
        with self.say("e2") as tr:
            self.play(FadeOut(act), run_time=0.3)
            act = None
            go(1)
            tk = self.emo("delivery_truck", 1.4).move_to(AX + RIGHT * 2.0 + UP * 0.4)
            self.play(FadeIn(tk), tk.animate.shift(LEFT * 1.4), run_time=1.0)
            self.until(tr, 0.45)
            c1 = self.chip("الختم سليم", GREEN, 26).move_to(AX + RIGHT * 1.3 + DOWN * 1.2)
            c2 = self.chip("1000 كغ = 1000 كغ", GREEN, 26).move_to(AX + LEFT * 1.4 + DOWN * 1.2)
            self.play(FadeIn(c1, scale=1.2), run_time=0.4)
            self.play(FadeIn(c2, scale=1.2), run_time=0.4)
            self.until(tr, 0.82)
            entry("النقل: الختم سليم · 1000 كغ عند الوصول")
            act = Group(tk, c1, c2)
        # 3. exporter
        with self.say("e3") as tr:
            self.play(FadeOut(act), run_time=0.3)
            act = None
            go(2)
            small = VGroup(*[self.bag("").scale(0.2) for _ in range(20)]).arrange_in_grid(rows=4, cols=5, buff=0.12)
            small.move_to(AX + RIGHT * 1.4 + UP * 0.3)
            self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in small], lag_ratio=0.04), run_time=1.0)
            self.until(tr, 0.3)
            box = RoundedRectangle(width=2.2, height=1.4, corner_radius=0.12, fill_color="#5D6D7E", fill_opacity=1,
                                   stroke_color=WHITE, stroke_width=2).move_to(AX + LEFT * 1.4 + UP * 0.3)
            bl = self.L("EXP-12", 26, WHITE, HEAVY).move_to(box)
            arr = Arrow(small.get_left(), box.get_right(), buff=0.15, stroke_width=5, color=GREY)
            self.play(GrowArrow(arr), FadeIn(box), FadeIn(bl), run_time=0.6)
            lk = self.A("20 وسما قديما ← وسم جديد", 22, CREAM, NORMAL).move_to(AX + DOWN * 0.85)
            self.play(FadeIn(lk), run_time=0.4)
            self.until(tr, 0.62)
            bal = self.chip("دخل 20 طنا = خرج 20 طنا", GREEN, 28).move_to(AX + DOWN * 1.75)
            self.play(FadeIn(bal, scale=1.2), run_time=0.5)
            self.until(tr, 0.86)
            entry("المصدر: دمج 20 كيسا · الوزن متوازن (20 طنا)")
            act = Group(small, box, bl, arr, lk, bal)
        # 4. lab
        with self.say("e4") as tr:
            self.play(FadeOut(act), run_time=0.3)
            act = None
            go(3)
            dice = self.chip("اختيار عشوائي: 1 من 20", SKY, 26).move_to(AX + UP * 0.7)
            self.play(FadeIn(dice, scale=1.2), run_time=0.5)
            self.until(tr, 0.3)
            vals = [0.9, 0.4, 1.3, 0.6, 0.25, 0.8]
            s1 = self.mini_bars(vals, TEAL).move_to(AX + RIGHT * 1.4 + DOWN * 0.7)
            s2 = self.mini_bars(vals, GOLD).move_to(AX + LEFT * 1.4 + DOWN * 0.7)
            l1 = self.A("العينة (XRF)", 22, TEAL).next_to(s1, DOWN, buff=0.15)
            l2 = self.A("بصمة المنجم أ", 22, GOLD).next_to(s2, DOWN, buff=0.15)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in s1[0]], lag_ratio=0.1), FadeIn(s1[1]), FadeIn(l1), run_time=1.0)
            self.until(tr, 0.55)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in s2[0]], lag_ratio=0.1), FadeIn(s2[1]), FadeIn(l2), run_time=1.0)
            eq = self.L("=", 48, WHITE, HEAVY).move_to(AX + DOWN * 0.7)
            self.play(FadeIn(eq), run_time=0.3)
            self.until(tr, 0.7)
            ok = self.chip("مطابقة", GREEN, 30).move_to(AX + UP * 0.7)
            self.play(FadeOut(dice), FadeIn(ok, scale=1.3), run_time=0.5)
            entry("فحص مخبري (XRF): البصمة مطابقة للمنجم أ")
            self.until(tr, 0.82)
            nb = self.A("غير واضحة؟ ← تحليل النظائر", 22, CREAM, NORMAL).move_to(AX + DOWN * 2.05)
            self.play(FadeIn(nb), run_time=0.4)
            act = Group(ok, s1, s2, l1, l2, eq, nb)
        # 5. smelter
        with self.say("e5") as tr:
            self.play(FadeOut(act), run_time=0.3)
            act = None
            go(4)
            sc = self.scale_display("20 t").scale(0.8).move_to(AX + RIGHT * 1.3 + UP * 0.4)
            ph = self.emo("mobile_phone", 1.0).move_to(AX + LEFT * 1.4 + UP * 0.4)
            self.play(FadeIn(sc), FadeIn(ph), run_time=0.5)
            self.until(tr, 0.28)
            beam = Arrow(ph.get_left(), self.pc.get_right() + UP * 0.6, buff=0.15, stroke_width=4, color=SKY)
            self.play(GrowArrow(beam), run_time=0.5)
            for k, r in enumerate(self.entries):
                self.play(Indicate(r, color=GOLD, scale_factor=1.05), run_time=0.45)
            entry("المصهر: 20 طنا عند الوصول · القصة كاملة")
            self.until(tr, 0.8)
            done = self.chip("جواز سفر كامل", GOLD, 32).move_to(AX + DOWN * 1.5)
            self.play(FadeIn(done, scale=1.3), run_time=0.5)
        self.wait(0.6)
        self.clear()

    def s_fraud(self):
        self.badge("ماذا لو حاول أحد الغش؟")
        with self.say("f0") as tr:
            t = self.A("ماذا لو حاول أحد الغش؟", 60, CORAL).move_to(ORIGIN)
            self.play(Write(t), run_time=1.0)
        self.clear()
        col = [RIGHT * 4.6, ORIGIN, LEFT * 4.6]
        heads = ["خلط خام مهرب", "وسم منسوخ", "وسم في منجم قانوني"]
        hs = VGroup()
        for k in range(3):
            c = self.card(4.2, 5.4, CORAL).move_to(col[k] + DOWN * 0.45)
            h = self.A(heads[k], 27, CORAL).move_to(c.get_top() + DOWN * 0.45)
            hs.add(VGroup(c, h))
        with self.say("f1") as tr:
            self.play(FadeIn(hs[0]), run_time=0.5)
            c = col[0]
            smug = self.chip("+ 3 طن مهربة", CORAL, 26, WHITE).move_to(c + UP * 1.0)
            self.play(FadeIn(smug, shift=DOWN * 0.2), run_time=0.5)
            self.until(tr, 0.4)
            i1 = self.chip("دخل: 20 طنا", GREEN, 26).move_to(c + UP * 0.0)
            i2 = self.chip("خرج: 23 طنا", CORAL, 26, WHITE).move_to(c + DOWN * 0.8)
            self.play(FadeIn(i1), run_time=0.4)
            self.play(FadeIn(i2, scale=1.2), run_time=0.4)
            self.until(tr, 0.72)
            al = Group(self.emo("warning", 0.6), self.A("تنبيه + زيارة ميدانية", 22, WHITE)).arrange(DOWN, buff=0.1).move_to(c + DOWN * 2.1)
            self.play(FadeIn(al, scale=1.2), run_time=0.5)
        with self.say("f2") as tr:
            self.play(FadeIn(hs[1]), run_time=0.5)
            c = col[1]
            b1 = self.bag("DZ-0473").scale(0.55).move_to(c + UP * 0.6 + RIGHT * 0.95)
            b2 = self.bag("DZ-0473").scale(0.55).move_to(c + UP * 0.6 + LEFT * 0.95)
            self.play(FadeIn(b1), run_time=0.4)
            self.until(tr, 0.25)
            self.play(FadeIn(b2, shift=LEFT * 0.3), run_time=0.4)
            self.until(tr, 0.55)
            u1 = self.chip("مسح 1: مقبول", GREEN, 24).move_to(c + DOWN * 0.9)
            u2 = self.chip("مسح 2: مرفوض", CORAL, 24, WHITE).move_to(c + DOWN * 1.75)
            self.play(FadeIn(u1), run_time=0.4)
            self.play(FadeIn(u2, scale=1.2), Create(Cross(b2, stroke_color=CORAL, stroke_width=6)), run_time=0.5)
        with self.say("f3") as tr:
            self.play(FadeIn(hs[2]), run_time=0.5)
            c = col[2]
            self.until(tr, 0.4)
            ax = Axes(x_range=[0, 4], y_range=[0, 4], x_length=3.2, y_length=1.8, tips=False,
                      axis_config={"color": GREY, "stroke_width": 2}).move_to(c + UP * 0.6)
            cap = DashedLine(ax.c2p(0, 1.2), ax.c2p(4, 1.2), color=GOLD, stroke_width=3)
            bars = VGroup(*[Rectangle(width=0.4, height=v * 1.8 / 4, fill_color=SKY if v < 1.5 else CORAL, fill_opacity=1, stroke_width=0)
                            .move_to(ax.c2p(k + 0.8, 0), aligned_edge=DOWN) for k, v in enumerate((1.0, 1.1, 3.6))])
            cl = self.A("طاقة المنجم", 20, GOLD, NORMAL).next_to(cap, UP, buff=0.05).align_to(cap, LEFT)
            self.play(Create(ax), Create(cap), FadeIn(cl), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2), run_time=1.2)
            self.until(tr, 0.75)
            fp = self.fingerprint(0.45, CORAL).move_to(c + DOWN * 1.2 + RIGHT * 0.9)
            ft = self.A("البصمة لا تطابق", 22, WHITE).next_to(fp, LEFT, buff=0.25)
            self.play(Create(fp), FadeIn(ft), run_time=0.7)
        self.wait(0.4)
        self.clear(keep_chapter=False)
        self.chap = None

    def s_real(self):
        with self.say("real") as tr:
            t = self.A("هل يعمل هذا في الواقع؟", 46, WHITE).move_to(UP * 2.7)
            self.play(FadeIn(t), run_time=0.5)
            specs = [("رواندا (ITSCI)", TEAL, ["أكثر من 1000 موقع تعدين", "سنة 2021", "ختم مرقم على كل كيس"]),
                     ("سويسرا (Metalor)", GOLD, ["98 من 100 سبيكة: مصدر مؤكد", "خلط 10% فقط يكشف", "بصمة كيميائية"]),
                     ("شرق الكونغو", CORAL, ["رقابة ضعيفة", "خام مهرب وسم في مناجم قانونية", "الأوسام وحدها لا تكفي"])]
            g = VGroup()
            for name, colr, lines in specs:
                c = self.card(4.1, 3.9, colr)
                h = self.A(name, 30, colr).move_to(c.get_top() + DOWN * 0.5)
                ls = VGroup(*[self.A(s, 22, WHITE, NORMAL) for s in lines]).arrange(DOWN, buff=0.3)
                if ls.width > 3.7:
                    ls.scale_to_fit_width(3.7)
                ls.next_to(h, DOWN, buff=0.45)
                g.add(VGroup(c, h, ls))
            g.arrange(LEFT, buff=0.35).move_to(DOWN * 0.5)
            for k, frac in enumerate((0.08, 0.36, 0.72)):
                self.until(tr, frac)
                self.play(FadeIn(g[k], shift=UP * 0.2), run_time=0.6)
        self.wait(0.4)
        self.clear(keep_chapter=False)

    def s_end(self):
        with self.say("end") as tr:
            items = [(self.qr(1.2), "الوسم", "من أنت؟", TEAL), (self.fingerprint(0.7), "البصمة", "من أين جئت؟", GOLD),
                     (None, "الجواز", "يحفظ القصة كلها", SKY)]
            g = Group()
            for icon, name, q, col in items:
                c = self.card(4.0, 3.8, col)
                if icon is None:
                    icon = self.emo("passport_control", 1.3)
                icon.move_to(c.get_center() + UP * 0.7)
                n = self.A(name, 34, col).move_to(c.get_center() + DOWN * 0.55)
                qq = self.A(q, 28, WHITE, NORMAL).move_to(c.get_center() + DOWN * 1.25)
                g.add(Group(c, icon, n, qq))
            g.arrange(LEFT, buff=0.4).move_to(DOWN * 0.3)
            for k, it in enumerate(g):
                self.until(tr, 0.08 + 0.3 * k)
                self.play(FadeIn(it, shift=UP * 0.2), run_time=0.6)
        self.wait(1.5)
        self.clear(keep_chapter=False)
        h = self.A("المصادر", 44, GOLD).move_to(UP * 2.8)
        ls = VGroup(*[self.L("•  " + s, 22, WHITE, NORMAL) for s in SOURCES]).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        ls.next_to(h, DOWN, buff=0.5)
        b = self.A("المثال (المنجم أ، الوسم DZ-0473) توضيحي، مبني على سلسلة رواندا وتصميم المشروع التجريبي. الصوت والرسوم منجزة بأدوات الذكاء الاصطناعي.", 20, GREY, NORMAL)
        b.scale_to_fit_width(min(b.width, 12.5)).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(h), LaggedStart(*[FadeIn(x) for x in ls], lag_ratio=0.1), FadeIn(b), run_time=1.2)
        self.wait(6)
