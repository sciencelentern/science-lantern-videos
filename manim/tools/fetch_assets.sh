#!/usr/bin/env bash
# Downloads the third-party sound effects and music used by the fun Shorts.
# They are NOT committed: the Mixkit free licenses allow use in videos (commercial, no credit)
# but not redistribution of the raw files. Fluent 3D emoji (MIT, Microsoft) are committed in assets/emoji.
set -e
cd "$(dirname "$0")/../../assets"
mkdir -p sfx music
ua='Mozilla/5.0'
while read -r id name; do
  [ -f "sfx/$name.mp3" ] || curl -sf -A "$ua" -o "sfx/$name.mp3" "https://assets.mixkit.co/active_storage/sfx/$id/$id-preview.mp3"
done <<'LIST'
2358 pop_long
2364 pop_hard
2357 pop_bubble
2359 pop_silly_cluster
1489 whoosh_air
1490 whoosh_fast
3005 whoosh_light_pop
2894 boing
2889 splat
2813 squeaky_toy
744 trombone_fail
473 piano_fail
2882 laugh_cartoon
424 laugh_crowd
2870 ding_correct
600 bell_achievement
2059 level_complete
2069 coin
579 drum_joke_accent
566 drum_roll
2299 bass_hit
2909 impact_trailer
1345 fire_whoosh
1331 fire_burning
1704 explosion_hit
2833 soda_pour_fizz
3000 liquid_bubble
1311 water_splash
2884 splash_cartoon
2350 sparkle_magic
616 toy_whistle
395 falling_whistle
563 drum_deep_impact
LIST
for p in "5 feeling_happy" "9 kidding_around" "6 fun_and_games" "2 comical" "644 upbeat_jazz"; do
  set -- $p; [ -f "music/mixkit_$2.mp3" ] || curl -sf -A "$ua" -o "music/mixkit_$2.mp3" "https://assets.mixkit.co/music/$1/$1.mp3"
done
echo "assets ready"
