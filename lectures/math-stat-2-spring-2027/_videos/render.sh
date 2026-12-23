#!/bin/bash
# render.sh <film> l|h [clips]   l: 480p10 draft + contact sheet; h: 1080p30 final. At most two renders run at once.
F=/home/claude/films/$1; Q=$2; export CLIPS=$3 PYTHONPATH=/home/claude/films; cd $F || exit 1; O=$(mktemp -d)
s=0; while :; do s=$(( (s+1)%2 )); exec 9>/tmp/render.$s; flock -w 5 9 && break; done
[ $Q = h ] && A="-r 1920,1080 --frame_rate 30" || A="-r 854,480 --frame_rate 10"
manim $A --disable_caching --media_dir $O -o film scene.py Film > log_$Q.txt 2>&1; grep -E 'LATE|Error|error|^[0-9.]+s$' log_$Q.txt | tail -12
V=$(find $O -name film.mp4 | head -1); [ -z "$V" ] && { tail -25 log_$Q.txt; exit 1; }
if [ $Q = h ]; then ffmpeg -v error -y -i $V -c:v libx264 -b:v 230k -maxrate 900k -bufsize 3M -pix_fmt yuv420p -c:a aac -ac 1 -b:a 72k -movflags +faststart final.mp4 2>&1 | grep -v sandbox; V=final.mp4; python3 /home/claude/films/vtt.py $F; ls -la final.mp4; else cp $V draft.mp4; V=draft.mp4; fi
D=$(ffprobe -v 0 -show_entries format=duration -of csv=p=0 $V); echo "length $D"
rm -f sheet_*.jpg; ffmpeg -v error -y -i $V -vf "fps=1/2.5,scale=480:-1,tile=4x5:padding=4" -q:v 4 sheet_%d.jpg 2>&1 | grep -v sandbox; ls sheet_*.jpg; rm -rf $O
