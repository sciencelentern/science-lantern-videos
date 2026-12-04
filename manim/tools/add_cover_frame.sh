#!/usr/bin/env bash
# Prepend a short cover frame (the thumbnail) to a vertical Short, so it can be picked
# as the thumbnail in the YouTube app. Matches the video's size, fps and audio format.
#   add_cover_frame.sh VIDEO.mp4 COVER.png [SECONDS=0.5]
set -e
v=$1; img=$2; dur=${3:-0.5}
IFS=, read W H FPS < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$v")
IFS=, read SR CH < <(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate,channels -of csv=p=0 "$v")
LAYOUT=$([ "$CH" = "1" ] && echo mono || echo stereo)
tmp="${v%.mp4}.cover_tmp.mp4"
ffmpeg -v error -y -loop 1 -t "$dur" -i "$img" -f lavfi -t "$dur" -i "anullsrc=r=$SR:cl=$LAYOUT" -i "$v" -filter_complex \
  "[0:v]scale=$W:$H,setsar=1,fps=$FPS,format=yuv420p[c];[2:v]setsar=1,format=yuv420p[m];[c][1:a][m][2:a]concat=n=2:v=1:a=1[vo][ao]" \
  -map "[vo]" -map "[ao]" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -ar "$SR" -ac "$CH" -movflags +faststart "$tmp"
mv "$tmp" "$v"
