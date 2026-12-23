# SPDX-License-Identifier: GPL-2.0-only
# SPDX-FileCopyrightText: Copyright (c) 2023, NVIDIA CORPORATION & AFFILIATES.  All rights reserved.

DTC_FLAGS += -@

old-dtb := $(dtb-y)
old-dtbo := $(dtbo-y)
dtb-y :=
dtbo-y :=
makefile-path := t264/nv-public/overlay/SG8A_AGTH_G2Y_A1

ifdef SG8A_AGTH_G2Y_A1
ifdef SGCAM_GMSL2
dtbo-y += sgcam/tegra264-camera-sgcam-imx728x8-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-s36x4-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-s56x4-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-s56cx4-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-sdv11nm1x4-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-shw3gx8-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-shw5gx8-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-yuv-gmsl2x8-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-sdt2bco1x4-overlay.dtbo
dtbo-y += sgcam/tegra264-camera-sgcam-s56yx4-overlay.dtbo
else ifdef SGX_YUV_GMSL2
	dtbo-y += tegra264-camera-sgcam-yuv-gmslx8-overlay.dtbo
endif
endif

ifneq ($(dtb-y),)
dtb-y := $(addprefix $(makefile-path)/,$(dtb-y))
endif
ifneq ($(dtbo-y),)
dtbo-y := $(addprefix $(makefile-path)/,$(dtbo-y))
endif

dtb-y += $(old-dtb)
dtbo-y += $(old-dtbo)



