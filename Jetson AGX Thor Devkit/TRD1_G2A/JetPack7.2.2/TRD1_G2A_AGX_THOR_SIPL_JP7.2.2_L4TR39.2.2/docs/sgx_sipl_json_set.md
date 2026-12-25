## How to Generate a SIPL Camera Configuration

1. Generate the JSON file

    Run the following command from the driver directory.

    ```bash
    python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o out.json
    ```

    * Use `--trigger I` for internal sync or `--trigger E` for external sync.
    * Use `--embstatus en` or `dis` to enable or disable optional embedded data. Required EMB stays enabled.
    * Omit either option to choose interactively.

2. Select cameras and ports

    * **1 – Single model**. Select a model and enter the ports, e.g. `0,1` for two SHF3L cameras.
    * **2 – Mixed models**. Select a model for each port. Press Enter to skip unused ports.

    Connect stereo cameras to CAM0, CAM2, CAM4 or CAM6. Leave the next odd port empty.

3. Start capture

    Check the bandwidth estimate and run the command printed by the script, including any FSYNC settings.

    For example, select mode 2 with S56C on CAM0 and M3A on CAM2 and CAM3. Leave the other ports empty.

    ```bash
    sudo nvsipl_camera -t out.json -c SGMIXED -m "0x0000 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
    ```

    Omit `--egl-display` to print the frame rate without preview.
