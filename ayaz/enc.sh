#!/bin/bash
# frames + voice + captions -> Ayaz_ata.mp4     usage: bash enc.sh VOICE.mp4
V=$(realpath "$1") && cd "$(dirname "$0")" && ffmpeg -v error -y -framerate 24 -i fr/%04d.png -i "$V" -map 0:v -map 1:a -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.35,ass=cap.ass,format=yuv420p" -c:v libx264 -crf 16 -preset slow -c:a copy -movflags +faststart Ayaz_ata.mp4
