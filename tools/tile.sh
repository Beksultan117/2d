# contact sheet of a folder of JPGs: bash tile.sh FOLDER 6x4 [cell width]
Q=$(mktemp -d); i=0; for x in $1/*.jpg; do cp $x $Q/$(printf %03d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i $Q/%03d.jpg -vf "scale=${3:-300}:-1,tile=$2" $1_%d.jpg; ls $1_*
