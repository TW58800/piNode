#!/bin/bash
#exec rpicam-vid -t 0 -n --inline --width 2028 --height 1520 --framerate 10 --tuning-file /usr/share/libcamera/ipa/rpi/vc4/imx477_noir.json -o - | \
#exec rpicam-vid -t 0 -n --inline --width 1640 --height 1232 --framerate 10 --tuning-file /usr/share/libcamera/ipa/rpi/vc4/imx219_noir.json -o - | \
exec rpicam-vid -t 0 -n --inline --width 1296 --height 972 --framerate 10 --tuning-file /usr/share/libcamera/ipa/rpi/vc4/ov5647_noir.json -o - | \
cvlc stream:///dev/stdin --sout '#rtp{sdp=rtsp://:8554/stream}' :demux=h264
