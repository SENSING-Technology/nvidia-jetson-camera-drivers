## SENSING Camera Drivers for Jetson AGX Orin Developer Kit adapt with SG8A-AGON-G2Y-A1

#### Supported Jetpack

* Jetpack 5.1.2
* Jetpack 6.2
* Jetpack 6.2.1
* Jetpack 7.2
* Jetpack 7.2.1
* Jetpack 7.2.2

#### Hardware Connect

* Using adapt board connect up to 8 cameras
  ![atl text](../../Picture/SENSING%20Deserializer%20Adapt%20Board/SG8A-AGON-G2Y-A1.png)

#### Power Supply

* SG8A-AGON-G2Y-A1 adapt board need to be powered by 12V.

#### Camera Support List

| Type | Camera                      | Jetpack 5.1.2 | Jetpack 6.2   | Jetpack 6.2.1 |  Jetpack 7.2 Argus |  Jetpack 7.2 SIPL  | Jetpack 7.2.2 Argus | Jetpack 7.2.2 SIPL |
| ---- | --------------------------- | ------------- | ------------- | ------------- | ------------------ | ------------------ | -------------------| --------------------|
| YUV  | SG2-AR0233C-5200-G2A-Hxxx   | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG2-IMX390C-5200-G2A-Hxxx   | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG2-OX03CC-5200-GMSL2F-Hxxx | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG3S-ISX031C-GMSL2-Hxxx     | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG3S-ISX031C-GMSL2F-Hxxx    | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG3S-OX03JC-G2F-Hxxx        | \             | \             | YES           | \                  | YES                | \                  | YES                 |
| YUV  | SG5-IMX490C-5300-GMSL2-Hxxx | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | OMSBDAAN                    | \             | YES           | YES           | YES                | \                  | YES                | \                   |
| YUV  | DMSBBFAN                    | \             | YES           | YES           | YES                | \                  | YES                | \                   |
| YUV  | SG8S-AR0820C-5300-G2A-Hxxx  | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG8-OX08BC-5300-GMSL2-Hxxx  | YES           | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG8-ISX028C-G2G-Hxxx        | \             | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | RedFox-D3GN                 | \             | YES           | \             | YES                | \                  | YES                | \                   |
| YUV  | SH3-S11A60-G2A-Hxxx         | \             | YES           | \             | YES                | \                  | YES                | \                   |
| YUV  | SN2M4EFGD                   | \             | YES           | \             | YES                | \                  | YES                | \                   |
| YUV  | SG1Z2AESH                   | \             | YES           | \             | YES                | \                  | YES                | \                   |
| YUV  | SG8-OX08DC-5300-GMSL2-Hxxx  | \             | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SG3S11AFxK                  | \             | YES           | YES           | YES                | YES                | YES                | YES                 |
| YUV  | SHF2GY                      | \             | \             | \             | \                  | YES                | \                  | YES                 |
| YUV  | SHF3L                       | \             | \             | \             | \                  | YES                | \                  | YES                 |
| YUV  | SHF3H                       | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | SG8-IMX728C-G2G-Hxxx        | \             | \             | YES           | \                  | \                  | \                  | \                   |
| RAW  | SDV11NM1                    | \             | YES           | \             | YES                | \                  | YES                | \                   |
| RAW  | SHW3G                       | \             | YES           | \             | YES                | YES                | YES                | YES                 |
| RAW  | SHF2G/SHW2G                 | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | SDT2BC01                    | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | Astra S36                   | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | SG8-OX08DC-G2G              | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | SG3-OX03H10C-G2F            | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | SHW5G                       | \             | \             | \             | \                  | YES                | \                  | YES                 |
| RAW  | Astra S56/S56C              | \             | \             | \             | \                  | YES                | \                  | YES                 |


#### Camera Mapping

|    PORT    |   DEV NODE  |
| ---------- | ----------- |
| CN2(CAM0)  | /dev/video0 |
| CN2(CAM1)  | /dev/video1 |
| CN2(CAM2)  | /dev/video2 |
| CN2(CAM3)  | /dev/video3 |
| CN1(CAM4)  | /dev/video4 |
| CN1(CAM5)  | /dev/video5 |
| CN1(CAM6)  | /dev/video6 |
| CN1(CAM7)  | /dev/video7 |
