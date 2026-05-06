# Unpack RAW10 image data


# Setup

A Raspberry Pi Zero was used to record image data.

## OV9281

Drivers are already included in raspbian kernel. Activate device tree overlay so the camera can be detected:
```bash
sudo sh -c "echo 'dtoverlay=ov9281' >> /boot/firmware/config.txt"
sudo reboot
```

## VD56G3

Install ST camera driver per https://www.st.com/resource/en/product_presentation/linux-startguide-stbrightsense.pdf:

```bash
sudo apt install git
git clone https://github.com/STMicroelectronics/vd56g3-linux-driver.git
cd vd56g3-linux-driver/
make
sudo cp *.ko /lib/modules/$(uname -r)
sudo depmod -a
sudo reboot

sudo apt install device-tree-compiler
cd vd56g3-linux-driver/dts/rpi
sudo dtc pcb4188_vd56g3.dts -o /boot/firmware/overlays/pcb4188_vd56g3.dtbo
sudo sh -c "echo 'dtoverlay=pcb4188_vd56g3' >> /boot/firmware/config.txt"
sudo reboot
```

Check if camera was detected:
```bash
 $ dmesg | grep vd56g3
[36332.938618] vd56g3: loading out-of-tree module taints kernel.
[36333.017634] vd56g3 10-0010: Successfully probe vd56g3 sensor
```

Take series of RAW images at maximum sensor resolution:
```bash
rpicam-raw -t 2000 --segment 1 -o vd56g3%05d.raw --framerate 8 --width 1124 --height 1364
```
