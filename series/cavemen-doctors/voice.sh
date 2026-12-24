# local voice wavs -> level-matched mp3s in assets/vo (light EQ + compression, -22 dB mean)
cd "$(dirname "$0")"; mkdir -p assets/vo
conv() { i=$(basename $1 .wav); F="highpass=f=70,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=0.18:ratio=2.5:attack=8:release=120"; m=$(ffmpeg -hide_banner -i $1 -af "$F,volumedetect" -f null - 2>&1 | grep -oP 'mean_volume: \K[-0-9.]+'); g=$(python3 -c "print(-22-($m))"); ffmpeg -y -v error -i $1 -af "$F,volume=${g}dB,alimiter=limit=0.85,aresample=44100" -b:a 160k assets/vo/$i.mp3; }
export -f conv; ls ../../work/tts/doc/${1:-*}.wav | xargs -P 4 -I{} bash -c 'conv {}'
