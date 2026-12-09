#!/bin/bash
# usage: mixmux.sh name voice.mp3 dur out.mp4   (run in the folder holding bed_<name>.wav and v_<name>.mp4)
set -e; n=$1; v=$2; d=$3; o=$4
ffmpeg -v error -y -i bed_$n.wav -i "$v" -filter_complex "\
[1:a]aresample=44100,pan=stereo|c0=c0|c1=c0,apad=whole_dur=$d,volume=1.6,asplit=2[v][sc];\
[0:a]volume=0.27[bed];[bed][sc]sidechaincompress=threshold=0.02:ratio=4:attack=15:release=300[ducked];\
[v][ducked]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.93,loudnorm=I=-15:TP=-1.5:LRA=11[out]" \
-map "[out]" -ar 44100 mix_$n.wav
ffmpeg -v error -y -i v_$n.mp4 -i mix_$n.wav -map 0:v -map 1:a -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$o"
