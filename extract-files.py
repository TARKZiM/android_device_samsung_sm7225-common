#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2026 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    "device/samsung/sm7225-common",
    "hardware/qcom-caf/sm8250",
    "hardware/qcom-caf/wlan",
    "hardware/samsung",
    "vendor/qcom/opensource/dataservices",
    "vendor/qcom/opensource/display",
]

def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None

def lib_fixup_vendor_only(lib: str, partition: str, *args, **kwargs):
    if partition == 'vendor':
        return lib_fixup_vendor_suffix(lib, partition, *args, **kwargs)
    return None

blob_fixups: blob_fixups_user_type = {
    'vendor/lib/hw/audio.primary.lito.so': blob_fixup()
        .add_needed('libshim_samsungaudioparams.so')
        .binary_regex_replace(b'str_parms_get_int', b'str_parms_get_mod'),
    (
        'vendor/lib64/hw/gatekeeper.mdfpp.so',
        'vendor/lib64/libskeymaster4device.so',
        'vendor/lib64/libkeymaster_helper.so',
        'vendor/lib/libwvhidl.so',
        'vendor/lib/mediadrm/libwvdrmengine.so',
    ): blob_fixup()
        .replace_needed('libcrypto.so', 'libcrypto-v33.so'),
    (
        'vendor/lib64/unihal_main@2.1.so',
        'vendor/lib64/libscaler_hw.unifunc.so',
        'vendor/lib/libscaler_hw.unifunc.so',
    ): blob_fixup()
        .add_needed('libui_shim.so'),
    (
        'vendor/lib64/vendor.samsung.hardware.light-V1-ndk_platform.so',
        'vendor/bin/hw/vendor.samsung.hardware.light-service',
    ): blob_fixup()
        .replace_needed('android.hardware.light-V1-ndk_platform.so', 'android.hardware.light-V1-ndk.so'),
    'vendor/bin/hw/macloader': blob_fixup()
        .binary_regex_replace(b'vendor\\.wifi\\.dualconcurrent\\.interface', b'vnedor.wiff.dualconcurreut.iuterface')
        .binary_regex_replace(b'ro\\.vendor\\.wifi\\.sap\\.interface', b'ru.vnedor.wiff.sep.iuterface'),
    'vendor/lib64/libdpps.so': blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    'vendor/lib64/libsec-ril-impl.so': blob_fixup()
        .binary_regex_replace(b'ril.dds.call.ongoing', b'vendor.calls.ongoing'),
}

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'vendor.qti.hardware.fm@1.0',
        'libsndmonitor',
        'libexthwplugin',
        'libbatterylistener',
        'liba2dpoffload',
        'libcomprcapture',
        'libhdmiedid',
        'libhdmipassthru',
        'libhfp',
        'libcirrusspkrprot',
        'libspkrprot',
        'libsecril-client',
    ): lib_fixup_vendor_only,
}

module = ExtractUtilsModule(
    'sm7225-common',
    'samsung',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
    lib_fixups=lib_fixups,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_common(module)
    utils.run()
