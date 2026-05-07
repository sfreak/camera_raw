# on raspbian:
#  sudo apt install python3-picamera2 python3-picamera2-doc

from pprint import pprint
from picamera2 import Picamera2

picam2 = Picamera2()
config = picam2.create_still_configuration(raw={"size": picam2.sensor_resolution})
picam2.configure(config)

picam2.set_controls({
  "AeEnable": False,
  "ExposureTime": 10000,
  "AnalogueGain": 1.0
})

print(picam2.camera_configuration()['raw'])

picam2.start()

raw_np_array = picam2.capture_array("raw")
print(raw_np_array.shape, raw_np_array.dtype)
raw_np_array.tofile('test.raw')
