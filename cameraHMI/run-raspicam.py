import os

#cmd = "while :; do rpicam-vid -t 0 -n --codec MJPEG --width 2028 --height 1520 --framerate 10 --tuning-file /usr/share/libcamera/ipa/rpi/vc4/imx477_noir.json --listen -o tcp://0.0.0.0:1234 ; done"
#cmd = "while :; do rpicam-vid -t 0 -n --codec MJPEG --width 1640 --height 1232 --framerate 10 --tuning-file /usr/share/libcamera/ipa/rpi/vc4/imx219_noir.json --listen -o tcp://0.0.0.0:1234 ; done"
cmd = "while :; do rpicam-vid -t 0 -n --codec MJPEG --width 1296 --height 972 --framerate 10 --tuning-file /usr/share/libcamera/ipa/rpi/vc4/ov5647_noir.json --listen -o tcp://0.0.0.0:1234 ; done"

os.system(cmd)
