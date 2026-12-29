from JciHitachi.api import AWSThing
from JciHitachi.model import (
    STATUS_DICT,
    JciHitachiAWSStatus,
    JciHitachiAWSStatusSupport,
)


class TestStatusDict:
    device_types = AWSThing.supported_device_type.values()

    def test_sanity(self):
        attribute_keys = {"controllable", "is_numeric", "legacy_name"}

        for device_type in self.device_types:
            for status_name, status_attributes in STATUS_DICT[device_type].items():
                # Test if attribute keys are in status attributes.
                assert len(attribute_keys - set(status_attributes)) == 0, (
                    f"Lack of attribute keys: {status_name} {set(status_attributes)}"
                )
                # Test is_numeric and id2str mutual exclusiveness
                assert status_attributes["is_numeric"] ^ (
                    "id2str" in status_attributes
                ), f"is_numeric and id2str are mutually exclusive: {status_name}"


class TestModel:
    def test_ac_correctness(self):
        raw_ac_status = {
            "DeviceType": 1,
            "Switch": 0,
            "Mode": 0,
            "FanSpeed": 3,
            "TemperatureSetting": 26,
            "IndoorTemperature": 23,
            "SleepModeRemainingTime": 0,
            "MildewProof": 0,
            "QuickMode": 0,
            "PowerSaving": 0,
            "ControlTone": 0,
            "PowerConsumption": 5,
            "TaiseiaError": 0,
            "FilterElapsedHour": 800,
            "CleanSwitch": 0,
            "CleanNotification": 0,
            "CleanStatus": 0,
            "Error": 0,
            "RequestTimestamp": 1648618952,
            "Timestamp": 1648618953,
        }
        processed_ac_status = {
            "CleanNotification": 0,
            "CleanStatus": 0,
            "CleanSwitch": "off",
            "ControlTone": "enabled",
            "DeviceType": "AC",
            "Error": 0,
            "FanSpeed": "moderate",
            "FilterElapsedHour": 800,
            "IndoorTemperature": 23,
            "MildewProof": "disabled",
            "Mode": "cool",
            "PowerConsumption": 0.5,
            "PowerSaving": "disabled",
            "QuickMode": "disabled",
            "SleepModeRemainingTime": 0,
            "Switch": "off",
            "TaiseiaError": 0,
            "TemperatureSetting": 26,
        }

        status = JciHitachiAWSStatus(raw_ac_status)
        assert status.status == processed_ac_status
        assert (
            len(processed_ac_status) == len(raw_ac_status) - 2
        )  # no `RequestTimestamp` and `Timestamp`

        raw_ac_support = {
            "FirmwareId": 3,
            "DeviceType": 1,
            "Model": "RAD-90NF",
            "FindMe": 10,
            "Switch": 3,
            "Mode": 31,
            "FanSpeed": 31,
            "TemperatureSetting": 4128,
            "IndoorTemperature": 40,
            "SleepModeRemainingTime": 1440,
            "MildewProof": 3,
            "QuickMode": 3,
            "PowerSaving": 3,
            "ControlTone": 3,
            "PowerConsumption": 65535,
            "TaiseiaError": 85,
            "FilterElapsedHour": 800,
            "CleanSwitch": 3,
            "CleanNotification": 3,
            "CleanStatus": 7,
            "Error": 0,
            "FirmwareVersion": "6.0.035",
            "FirmwareCode": 35,
            "SystemTimestamp": 35000,
            "RequestTimestamp": 1648618952,
            "Timestamp": 1648618952,
        }
        processed_ac_support = {
            "FirmwareId": 3,
            "DeviceType": "AC",
            "Model": "RAD-90NF",
            "FindMe": 10,
            "Switch": 3,
            "Mode": 31,
            "FanSpeed": 31,
            "TemperatureSetting": 4128,
            "IndoorTemperature": 40,
            "SleepModeRemainingTime": 1440,
            "MildewProof": 3,
            "QuickMode": 3,
            "PowerSaving": 3,
            "ControlTone": 3,
            "PowerConsumption": 65535,
            "TaiseiaError": 85,
            "FilterElapsedHour": 800,
            "CleanSwitch": 3,
            "CleanNotification": 3,
            "CleanStatus": 7,
            "Error": 0,
            "FirmwareVersion": "6.0.035",
            "FirmwareCode": 35,
            "SystemTimestamp": 35000,
            "RequestTimestamp": 1648618952,
            "Timestamp": 1648618952,
            "Brand": "HITACHI",
            "max_temp": 32,
            "min_temp": 16,
        }

        support = JciHitachiAWSStatusSupport(raw_ac_support)
        assert support.status == processed_ac_support
        assert (
            len(processed_ac_support) == len(raw_ac_support) + 3
        )  # `Brand` `max_temp` `min_temp`

    def test_he_correctness(self):
        raw_he_status = {
            "DeviceType": 3,
            "Switch": 0,
            "FanSpeed": 4,
            "IndoorTemperature": 31,
            "TaiseiaError": 0,
            "CleanFilterNotification": 0,
            "BreathMode": 0,
            "FrontFilterNotification": 0,
            "Pm25FilterNotification": 0,
            "Error": 0,
            "RequestTimestamp": 1661593958,
            "ReceiveTimestamp": 1661593958,
            "Timestamp": 1661593958,
        }
        processed_he_status = {
            "DeviceType": "HE",
            "Switch": "off",
            "FanSpeed": "high",
            "IndoorTemperature": 31,
            "TaiseiaError": 0,
            "CleanFilterNotification": "disabled",
            "BreathMode": "auto",
            "FrontFilterNotification": "disabled",
            "Pm25FilterNotification": "disabled",
            "Error": 0,
        }

        status = JciHitachiAWSStatus(raw_he_status)
        assert status.status == processed_he_status
        assert (
            len(processed_he_status) == len(raw_he_status) - 3
        )  # no `RequestTimestamp`, `ReceiveTimestamp``, and `Timestamp`

        raw_he_support = {
            "FirmwareId": 1,
            "DeviceType": 3,
            "Model": "KPI-H",
            "FindMe": 10,
            "Switch": 3,
            "FanSpeed": 20,
            "IndoorTemperature": 33151,
            "TaiseiaError": 244,
            "CleanFilterNotification": 1,
            "BreathMode": 7,
            "FrontFilterNotification": 1,
            "Pm25FilterNotification": 1,
            "Error": 0,
            "FirmwareVersion": "6.0.036",
            "FirmwareCode": 52,
            "SystemTimestamp": 81274,
            "RequestTimestamp": 1661596297,
            "Timestamp": 1661596297,
        }
        processed_he_support = {
            "FirmwareId": 1,
            "DeviceType": "HE",
            "Model": "KPI-H",
            "FindMe": 10,
            "Switch": 3,
            "FanSpeed": 20,
            "IndoorTemperature": 33151,
            "TaiseiaError": 244,
            "CleanFilterNotification": 1,
            "BreathMode": 7,
            "FrontFilterNotification": 1,
            "Pm25FilterNotification": 1,
            "Error": 0,
            "FirmwareVersion": "6.0.036",
            "FirmwareCode": 52,
            "SystemTimestamp": 81274,
            "RequestTimestamp": 1661596297,
            "Timestamp": 1661596297,
            "Brand": "HITACHI",
        }

        support = JciHitachiAWSStatusSupport(raw_he_support)
        assert support.status == processed_he_support
        assert len(processed_he_support) == len(raw_he_support) + 1  # `Brand`

    def test_str2id(self):
        raw_ac_support = {
            "FirmwareId": 3,
            "DeviceType": 1,
            "Model": "RAD-90NF",
            "FindMe": 10,
            "Switch": 3,
            "Mode": 31,
            "FanSpeed": 31,
            "TemperatureSetting": 4128,
            "IndoorTemperature": 40,
            "SleepModeRemainingTime": 1440,
            "MildewProof": 3,
            "QuickMode": 3,
            "PowerSaving": 3,
            "ControlTone": 3,
            "PowerConsumption": 65535,
            "TaiseiaError": 85,
            "FilterElapsedHour": 800,
            "CleanSwitch": 3,
            "CleanNotification": 3,
            "CleanStatus": 7,
            "Error": 0,
            "FirmwareVersion": "6.0.035",
            "FirmwareCode": 35,
            "SystemTimestamp": 35000,
            "RequestTimestamp": 1648618952,
            "Timestamp": 1648618952,
        }
        support = JciHitachiAWSStatusSupport(raw_ac_support)

        # test legacy name and string status
        is_valid, status_name, status_value = JciHitachiAWSStatus.str2id(
            "AC", "air_speed", status_str_value="high", support_code=support
        )
        assert is_valid == True
        assert status_name == "FanSpeed"
        assert status_value == 4

        # test regular name and integer status
        is_valid, status_name, status_value = JciHitachiAWSStatus.str2id(
            "AC", "FanSpeed", 4, support_code=support
        )
        assert is_valid == True
        assert status_name == "FanSpeed"
        assert status_value == 4

        # test incorrect status name
        is_valid, status_name, status_value = JciHitachiAWSStatus.str2id(
            "AC", "FanpSpeed", 4, support_code=support
        )
        assert is_valid == False

        # test incorrect status value
        is_valid, status_name, status_value = JciHitachiAWSStatus.str2id(
            "AC", "FanSpeed", 6, support_code=support
        )
        assert is_valid == False

    def test_ac_precise_temp_and_humidity_status(self):
        assert STATUS_DICT["AC"]["TemperatureSettingPrecise"] == {
            "controllable": True,
            "is_numeric": True,
            "legacy_name": None,
        }
        assert STATUS_DICT["AC"]["IndoorTemperaturePrecise"] == {
            "controllable": False,
            "is_numeric": True,
            "legacy_name": None,
        }
        assert STATUS_DICT["AC"]["IndoorHumidity"] == {
            "controllable": False,
            "is_numeric": True,
            "legacy_name": None,
        }
        assert STATUS_DICT["AC"]["max_temp_precise"] == {
            "controllable": False,
            "is_numeric": True,
            "legacy_name": None,
        }
        assert STATUS_DICT["AC"]["min_temp_precise"] == {
            "controllable": False,
            "is_numeric": True,
            "legacy_name": None,
        }

        raw_ac_status = {
            "DeviceType": 1,
            "Switch": 1,
            "Mode": 0,
            "FanSpeed": 0,
            "TemperatureSetting": 25,
            "TemperatureSettingPrecise": 51,
            "IndoorTemperature": 24,
            "IndoorTemperaturePrecise": 48,
            "IndoorHumidity": 47,
            "Error": 0,
            "RequestTimestamp": 1700000000,
            "Timestamp": 1700000001,
        }
        status = JciHitachiAWSStatus(raw_ac_status)
        assert status.TemperatureSettingPrecise == 51
        assert status.IndoorTemperaturePrecise == 48
        assert status.IndoorHumidity == 47
        assert status.status["TemperatureSettingPrecise"] == 51
        assert status.status["IndoorTemperaturePrecise"] == 48
        assert status.status["IndoorHumidity"] == 47
        assert status.legacy_status.TemperatureSettingPrecise == 51
        assert status.legacy_status.IndoorTemperaturePrecise == 48
        assert status.legacy_status.IndoorHumidity == 47

    def test_ac_precise_temp_support_parsing(self):
        raw_ac_support = {
            "DeviceType": 1,
            "Model": "RAS-28HQP1",
            "TemperatureSetting": 4128,
            "TemperatureSettingPrecise": 8256,
            "IndoorTemperaturePrecise": 100,
            "IndoorHumidity": 100,
            "Error": 0,
        }
        support = JciHitachiAWSStatusSupport(raw_ac_support)
        assert support.min_temp_precise == 32
        assert support.max_temp_precise == 64
        assert support.status["min_temp_precise"] == 32
        assert support.status["max_temp_precise"] == 64

    def test_ac_support_without_precise_temp_has_no_fake_defaults(self):
        raw_ac_support = {
            "DeviceType": 1,
            "Model": "RAD-90NF",
            "TemperatureSetting": 4128,
            "Error": 0,
        }
        support = JciHitachiAWSStatusSupport(raw_ac_support)
        assert "min_temp_precise" not in support.status
        assert "max_temp_precise" not in support.status
        assert support.min_temp_precise == "unsupported"
        assert support.max_temp_precise == "unsupported"

    def test_ac_support_invalid_precise_temp_values_and_error(self):
        invalid_payloads = [
            {"DeviceType": 1, "TemperatureSettingPrecise": 0, "Error": 0},
            {"DeviceType": 1, "TemperatureSettingPrecise": None, "Error": 0},
            {"DeviceType": 1, "TemperatureSettingPrecise": True, "Error": 0},
            {"DeviceType": 1, "TemperatureSettingPrecise": False, "Error": 0},
            {"DeviceType": 1, "TemperatureSettingPrecise": "8256", "Error": 0},
            {"DeviceType": 1, "TemperatureSettingPrecise": 8256.0, "Error": 0},
            {
                "DeviceType": 1,
                "TemperatureSettingPrecise": (65 << 8) | 32,
                "Error": 0,
            },
            {"DeviceType": 1, "TemperatureSettingPrecise": 8256, "Error": 1},
        ]
        for raw_ac_support in invalid_payloads:
            support = JciHitachiAWSStatusSupport(raw_ac_support)
            assert "min_temp_precise" not in support.status
            assert "max_temp_precise" not in support.status
            assert support.min_temp_precise == "unsupported"
            assert support.max_temp_precise == "unsupported"

    def test_str2id_temperature_setting_precise(self):
        JciHitachiAWSStatus.str2id.cache_clear()
        precise_support = JciHitachiAWSStatusSupport(
            {
                "DeviceType": 1,
                "Model": "RAS-50HQP1",
                "TemperatureSetting": 4128,
                "TemperatureSettingPrecise": 8256,
                "Error": 0,
            }
        )
        legacy_support = JciHitachiAWSStatusSupport(
            {
                "DeviceType": 1,
                "Model": "RAD-90NF",
                "TemperatureSetting": 4128,
                "Error": 0,
            }
        )

        # Valid values including boundaries (16.0C=32 .. 32.0C=64, 25.0C=50, 25.5C=51)
        for valid_val in (32, 50, 51, 64):
            is_valid, status_name, status_value = JciHitachiAWSStatus.str2id(
                "AC",
                "TemperatureSettingPrecise",
                valid_val,
                support_code=precise_support,
            )
            assert is_valid is True
            assert status_name == "TemperatureSettingPrecise"
            assert status_value == valid_val

        # Out-of-range values
        for invalid_val in (31, 65):
            is_valid, _, _ = JciHitachiAWSStatus.str2id(
                "AC",
                "TemperatureSettingPrecise",
                invalid_val,
                support_code=precise_support,
            )
            assert is_valid is False

        # Non-int and bool values must be rejected (including 50.0 after 50 is cached)
        for bad_type_val in (25.5, 50.0, True, False, "51"):
            is_valid, _, _ = JciHitachiAWSStatus.str2id(
                "AC",
                "TemperatureSettingPrecise",
                bad_type_val,
                support_code=precise_support,
            )
            assert is_valid is False

            is_valid_no_support, _, _ = JciHitachiAWSStatus.str2id(
                "AC", "TemperatureSettingPrecise", bad_type_val
            )
            assert is_valid_no_support is False

        # String value via status_str_value must be rejected
        is_valid, _, _ = JciHitachiAWSStatus.str2id(
            "AC",
            "TemperatureSettingPrecise",
            status_str_value="51",
            support_code=precise_support,
        )
        assert is_valid is False

        # Valid int without support_code
        is_valid, status_name, status_value = JciHitachiAWSStatus.str2id(
            "AC", "TemperatureSettingPrecise", 51
        )
        assert is_valid is True
        assert status_name == "TemperatureSettingPrecise"
        assert status_value == 51

        # Device without precise temperature support must reject cleanly
        is_valid, _, _ = JciHitachiAWSStatus.str2id(
            "AC",
            "TemperatureSettingPrecise",
            51,
            support_code=legacy_support,
        )
        assert is_valid is False
