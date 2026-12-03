"""Channel rule: no musical instruments in any video (halal audio).

No music beds or scores. Sound effects are limited to natural / foley sounds (pops, whooshes,
splashes, water, wind, crowd, pages, ticks, impacts). Anything played on or imitating an
instrument (drums, piano, trombone, bells, gongs, chimes, jingles, whistles) is either mapped to
a neutral sound or dropped.

    from halal_audio import halal_sfx
    name = halal_sfx(name)      # None means: play nothing
"""

# instrument-like sound -> neutral replacement (None = silent)
REPLACE = {
    # Mixkit set (fun / youth Shorts)
    "bass_hit": "whoosh_fast",
    "drum_deep_impact": "explosion_hit",
    "drum_joke_accent": "boing",
    "drum_roll": None,
    "impact_trailer": "explosion_hit",
    "piano_fail": "splat",
    "trombone_fail": "splat",
    "level_complete": "pop_silly_cluster",
    "ding_correct": "pop_bubble",
    "bell_achievement": "pop_bubble",
    "sparkle_magic": "whoosh_light_pop",
    "coin": "pop_bubble",
    "falling_whistle": "whoosh_air",
    "toy_whistle": "squeaky_toy",
    # synthesized set (audio_fx.py)
    "gong": "boom",
    "ding": "page",
    "sparkle": "whoosh",
}


def halal_sfx(name):
    return REPLACE.get(name, name)
