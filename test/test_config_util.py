import unittest
from unittest.mock import patch, mock_open
import yaml
from config.default_cam_enum import DefaultCam
from config.yaml_read_error import YamlReadError
from config.config_util import Configuration
import base64


class TestConfiguration(unittest.TestCase):

    @patch('config.config_util.Configuration._Configuration__get_bundle_base_path')
    @patch('config.config_util.Configuration._Configuration__get_base_path')
    @patch('config.config_util.Configuration._Configuration__read_config')
    @patch('config.config_util.Configuration._Configuration__define_config_file')
    @patch('telebot.TeleBot', autospec=True)
    def setUp(self, mock_telebot, mock_define_config_file, mock_read_config, mock_get_base_path,
              mock_get_bundle_base_path):
        self.mock_config = {
            'general': {
                'admin_users': ['admin_user']
            },
            'telegram': {
                'token': 'dummy_token',
                'chat_number': 12345,
                'allowed_user_ids': {'user1': 67890},
                'take_photo_on_door_open_request': True
            },
            'otp': {
                'password': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ',
                'length': 6,
                'interval': 30,
                'hash_type': 'SHA1'
            },
            'GPIO': {
                'run_on_raspberry': True,
                'enable_door_bell_port': True,
                'enable_door_opener_port': True,
                'door_bell_port': 1,
                'door_bell_bounce_time': 5,
                'door_opener_port': 2,
                'testing_msg': True
            },
            'photo_general': {
                'image_path': '/path/to/image',
                'default_camera_type': 'blink',
                'enable_detect_daylight': True,
                'timezone': 'Europe/Berlin',
                'country': 'Germany',
                'city': 'Berlin',
                'lat': 1.1111111,
                'lon': 2.2222222,
                'brightness_enhancer': 3,
                'contrast_enhancer': 2
            },
            'blink': {
                'enabled': True,
                'username': 'dummy_user',
                'password': 'dummy_pass',
                'name': 'dummy_blink',
                'config_file': 'blink_config.yaml',
                'night_vision': True,
                'image_brightening': True
            },
            'picam': {
                'enabled': True,
                'url': 'http://picam.url',
                'image_width': 640,
                'image_hight': 480,
                'image_filename': 'picam_image.jpg',
                'exposure': 'auto',
                'rotation': 90,
                'iso': 100,
                'night_vision': True,
                'image_brightening': True
            },
            'web': {
                'enabled': True,
                'flask_web_host': '0.0.0.0',
                'flask_web_port': 5000,
                'flask_secret_key': 'dummy_secret',
                'browser_session_cookie_lifetime': 3600,
                'session_cookie_secure': False,
                'flask_users': [{'user1': 'id1'}, {'user2': 'id2'}],
                'take_photo_on_door_open_request': True
            }
        }
        mock_get_base_path.return_value = '/dummy/base/path/'
        mock_get_bundle_base_path.return_value = '/dummy/bundle/path/'
        mock_define_config_file.return_value = '/dummy/base/path/config.yaml'
        mock_read_config.return_value = self.mock_config

        self.config = Configuration()

    def test_initialization(self):
        self.assertEqual(self.config.telegram_token, 'dummy_token')
        self.assertEqual(self.config.telegram_chat_nr, 12345)
        self.assertEqual(self.config.telegram_take_photo_on_door_open_request, True)
        self.assertEqual(self.config.admin_users, ['admin_user'])
        self.assertEqual(self.config.allowed_user_ids, {'user1': '67890'})
        self.assertEqual(self.config.user_state_file, '/dummy/base/path/user_state.json')
        self.assertEqual(self.config.otp_password, 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ')
        self.assertEqual(self.config.otp_length, 6)
        self.assertEqual(self.config.otp_interval, 30)
        self.assertEqual(self.config.hash_type, 'SHA1')
        self.assertEqual(self.config.run_on_raspberry, True)
        self.assertEqual(self.config.door_bell, 1)
        self.assertEqual(self.config.door_summer, 2)
        self.assertEqual(self.config.door_bell_enabled, True)
        self.assertEqual(self.config.door_bell_bounce_time, 5)
        self.assertEqual(self.config.door_summer_enabled, True)
        self.assertEqual(self.config.photo_image_path, '/path/to/image')
        self.assertEqual(DefaultCam.BLINK, self.config.default_camera_type)
        self.assertEqual(self.config.enable_detect_daylight, True)
        self.assertEqual(self.config.blink_enabled, True)
        self.assertEqual(self.config.blink_username, 'dummy_user')
        self.assertEqual(self.config.blink_password, 'dummy_pass')
        self.assertEqual(self.config.blink_name, 'dummy_blink')
        self.assertEqual(self.config.blink_config_file, '/dummy/base/path/blink_config.yaml')
        self.assertEqual(self.config.blink_night_vision, True)
        self.assertFalse(self.config.blink_refresh_after_snapshot)
        self.assertEqual(self.config.picam_enabled, True)
        self.assertEqual(self.config.picam_url, 'http://picam.url')
        self.assertEqual(self.config.picam_image_width, 640)
        self.assertEqual(self.config.picam_image_hight, 480)
        self.assertEqual(self.config.picam_image_filename, 'picam_image.jpg')
        self.assertEqual(self.config.picam_exposure, 'auto')
        self.assertEqual(self.config.picam_rotation, 90)
        self.assertEqual(self.config.picam_iso, 100)
        self.assertEqual(self.config.picam_night_vision, True)
        self.assertEqual(self.config.picam_image_brightening, True)
        self.assertEqual(self.config.flask_enabled, True)
        self.assertEqual(self.config.flask_web_host, '0.0.0.0')
        self.assertEqual(self.config.flask_web_port, 5000)
        self.assertEqual(self.config.flask_secret_key, 'dummy_secret')
        self.assertEqual(self.config.flask_browser_session_cookie_lifetime, 3600)
        self.assertFalse(self.config.flask_session_cookie_secure)
        self.assertEqual(self.config.web_user_dict, {'user1': 'id1', 'user2': 'id2'})
        self.assertEqual(self.config.flask_take_photo_on_door_open_request, True)

    @patch('config.config_util.Configuration._Configuration__get_bundle_base_path', return_value='/dummy/bundle/path/')
    @patch('config.config_util.Configuration._Configuration__get_base_path', return_value='/dummy/base/path/')
    @patch('config.config_util.Configuration._Configuration__define_config_file', return_value='/dummy/base/path/config.yaml')
    @patch(
        'config.config_util.Configuration._Configuration__read_config',
        return_value={
            'general': {},
            'telegram': {
                'token': 'dummy_token',
                'chat_number': 12345,
                'allowed_user_ids': {},
                'take_photo_on_door_open_request': False,
            },
            'otp': {'password': 'not-valid-base32'},
        },
    )
    def test_initialization_rejects_invalid_totp_secret(self, mock_read_config, mock_define_config_file,
                                                        mock_get_base_path, mock_get_bundle_base_path):
        with self.assertRaisesRegex(YamlReadError, 'otp.password must be a valid Base32 TOTP secret of at least 112 bits'):
            Configuration()

        mock_read_config.return_value['otp']['password'] = 'JBSWY3DPEHPK3PXP'
        with self.assertRaisesRegex(YamlReadError, 'otp.password must be a valid Base32 TOTP secret of at least 112 bits'):
            Configuration()

    @patch('os.getcwd', return_value='/launch/path')
    @patch('os.path.isfile', side_effect=lambda path: path == '/launch/path/config.yaml')
    def test_define_config_file_prefers_launch_dir(self, mock_isfile, mock_getcwd):
        config_file = self.config._Configuration__define_config_file()
        self.assertEqual(config_file, '/launch/path/config.yaml')

    @patch('os.getcwd', return_value='/launch/path')
    @patch('os.path.isfile', side_effect=lambda path: path == '/dummy/base/path/config.yaml')
    def test_define_config_file_uses_base_path_when_launch_config_missing(self, mock_isfile, mock_getcwd):
        config_file = self.config._Configuration__define_config_file()
        self.assertEqual(config_file, '/dummy/base/path/config.yaml')

    @patch('os.getcwd', return_value='/launch/path')
    @patch('os.path.isfile', return_value=False)
    @patch('os.path.exists', side_effect=lambda path: path == '/launch/path/config_template.yaml')
    def test_define_config_file_template_exists(self, mock_exists, mock_isfile, mock_getcwd):
        config_file = self.config._Configuration__define_config_file()
        self.assertEqual(config_file, '/launch/path/config_template.yaml')

    @patch('os.getcwd', return_value='/launch/path')
    @patch('os.path.isfile', return_value=False)
    @patch('os.path.exists', return_value=False)
    def test_define_config_file_not_exists(self, mock_exists, mock_isfile, mock_getcwd):
        with self.assertRaises(NameError):
            self.config._Configuration__define_config_file()

    def test_base32_encode_totp_password(self):
        encoded_password = self.config._Configuration__base32_encode_totp_password('new_password')
        self.assertEqual(encoded_password, base64.b32encode('NEW_PASSWORD'.encode('UTF-8')).decode('UTF-8'))

    @patch('builtins.open', new_callable=mock_open)
    def test_write_yaml_config(self, mock_file):
        self.config._Configuration__write_yaml_config('new_password')
        mock_file.assert_called_with('/dummy/base/path/config.yaml', 'w')
        self.assertEqual(self.config.config['otp']['password'], base64.b32encode('NEW_PASSWORD'.encode('UTF-8')).decode('UTF-8'))

    @patch('builtins.open', new_callable=mock_open)
    def test_write_yaml_config_uses_loaded_config_file(self, mock_file):
        self.config.config_file = '/dummy/base/path/custom.yaml'

        self.config._Configuration__write_yaml_config('new_password')

        mock_file.assert_called_with('/dummy/base/path/custom.yaml', 'w')

    def test_resolve_runtime_path_uses_config_dir_for_relative_files(self):
        self.config.config_dir = '/dummy/runtime'

        result = self.config._Configuration__resolve_runtime_path('blink_config.yaml')

        self.assertEqual(result, '/dummy/runtime/blink_config.yaml')

    def test_resolve_runtime_path_preserves_absolute_paths(self):
        result = self.config._Configuration__resolve_runtime_path('/absolute/blink_config.yaml')

        self.assertEqual(result, '/absolute/blink_config.yaml')

    def test_get_web_user_dict_empty(self):
        self.config.config["web"]["flask_users"] = []

        result = self.config._Configuration__get_web_user_dict()

        self.assertEqual(result, {})

    def test_get_web_user_dict_invalid_type(self):
        self.config.config["web"]["flask_users"] = "invalid"

        with self.assertRaises(YamlReadError):
            self.config._Configuration__get_web_user_dict()

    def test_get_web_user_dict_invalid_entry(self):
        self.config.config["web"]["flask_users"] = [{"user1": "id1"}, "invalid"]

        with self.assertRaises(YamlReadError):
            self.config._Configuration__get_web_user_dict()

    def test_get_allowed_user_dict_invalid_type(self):
        self.config.config["telegram"]["allowed_user_ids"] = ["invalid"]

        with self.assertRaises(YamlReadError):
            self.config._Configuration__get_allowed_user_dict()

    @patch('os.path.exists', return_value=False)
    @patch('builtins.open', new_callable=mock_open)
    def test_get_telegram_user_state_creates_default_file(self, mock_file, mock_exists):
        result = self.config.get_telegram_user_state()

        self.assertEqual(result, {"enabled": ["user1"], "disabled": []})
        mock_file.assert_called_once_with('/dummy/base/path/user_state.json', 'w', encoding='utf-8')

    @patch('os.path.exists', return_value=False)
    @patch('builtins.open', new_callable=mock_open)
    def test_initialize_user_state_enables_all_telegram_and_web_users(self, mock_file, mock_exists):
        self.config.allowed_user_ids = {"telegram_user": "123"}
        self.config.web_user_dict = {"web_user": "password"}

        state = self.config._Configuration__initialize_user_state()

        written_state = "".join(call.args[0] for call in mock_file().write.call_args_list)
        self.assertEqual(state["telegram"], {"enabled": ["telegram_user"], "disabled": []})
        self.assertEqual(state["web"], {"enabled": ["web_user"], "disabled": []})
        self.assertIn('"telegram"', written_state)
        self.assertIn('"telegram_user"', written_state)
        self.assertIn('"web"', written_state)
        self.assertIn('"web_user"', written_state)

    @patch('os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open, read_data='{"enabled": ["user1"], "disabled": []}')
    def test_get_telegram_user_state_reads_existing_file(self, mock_file, mock_exists):
        result = self.config.get_telegram_user_state()

        self.assertEqual(result, {"enabled": ["user1"], "disabled": []})

    @patch('os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open, read_data='{"enabled": [], "disabled": ["admin_user"]}')
    def test_get_telegram_user_state_keeps_admin_enabled(self, mock_file, mock_exists):
        self.config.admin_users = ["admin_user"]
        self.config.allowed_user_ids = {"admin_user": "123"}
        result = self.config.get_telegram_user_state()

        self.assertEqual(result, {"enabled": ["admin_user"], "disabled": []})

    @patch('os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open, read_data='{"enabled": [], "disabled": []}')
    def test_get_telegram_user_state_rebuilds_empty_state(self, mock_file, mock_exists):
        result = self.config.get_telegram_user_state()

        self.assertEqual(result, {"enabled": ["user1"], "disabled": []})
        mock_file.assert_any_call('/dummy/base/path/user_state.json', 'w', encoding='utf-8')

    @patch('builtins.open', new_callable=mock_open)
    def test_write_telegram_user_state(self, mock_file):
        self.config.write_telegram_user_state({"enabled": ["user1"], "disabled": ["user2"]})

        mock_file.assert_called_with('/dummy/base/path/user_state.json', 'w', encoding='utf-8')

    @patch('os.path.exists', return_value=True)
    @patch('builtins.open', new_callable=mock_open, read_data='{"web": {"enabled": ["user1"], "disabled": ["user2"]}}')
    def test_get_web_user_state_reads_existing_file(self, mock_file, mock_exists):
        result = self.config.get_web_user_state()

        self.assertEqual(result, {"enabled": ["user1"], "disabled": ["user2"]})

    @patch('builtins.open', new_callable=mock_open)
    def test_write_web_user_state(self, mock_file):
        self.config.write_web_user_state({"enabled": ["user1"], "disabled": ["user2"]})

        mock_file.assert_called_with('/dummy/base/path/user_state.json', 'w', encoding='utf-8')

    def test_get_camera_config_state(self):
        result = self.config.get_camera_config_state()

        self.assertEqual(result["photo_general"]["default_camera_type"], "blink")
        self.assertTrue(result["photo_general"]["enable_detect_daylight"])
        self.assertTrue(result["blink"]["enabled"])
        self.assertTrue(result["blink"]["night_vision"])
        self.assertTrue(result["blink"]["image_brightening"])
        self.assertFalse(result["blink"]["refresh_after_snapshot"])
        self.assertTrue(result["picam"]["enabled"])
        self.assertTrue(result["picam"]["night_vision"])
        self.assertTrue(result["picam"]["image_brightening"])

    @patch.object(Configuration, '_Configuration__write_full_yaml_config')
    def test_switch_default_camera_type(self, mock_write):
        self.assertEqual(self.config.default_camera_type, DefaultCam.BLINK)

        result = self.config.switch_default_camera_type()

        self.assertEqual(result, "picam")
        self.assertEqual(self.config.default_camera_type, DefaultCam.PICAM)
        self.assertEqual(self.config.config["photo_general"]["default_camera_type"], "picam")
        mock_write.assert_called_once()

    def test_set_default_camera_type_invalid(self):
        with self.assertRaises(ValueError):
            self.config.set_default_camera_type("invalid")

    @patch.object(Configuration, '_Configuration__write_full_yaml_config')
    def test_set_camera_bool_option(self, mock_write):
        result = self.config.set_camera_bool_option("blink", "night_vision", False)

        self.assertFalse(result)
        self.assertFalse(self.config.blink_night_vision)
        self.assertFalse(self.config.config["blink"]["night_vision"])
        mock_write.assert_called_once()

    @patch.object(Configuration, '_Configuration__write_full_yaml_config')
    def test_set_blink_refresh_after_snapshot(self, mock_write):
        result = self.config.set_camera_bool_option("blink", "refresh_after_snapshot", True)

        self.assertTrue(result)
        self.assertTrue(self.config.blink_refresh_after_snapshot)
        self.assertTrue(self.config.get_camera_config_state()["blink"]["refresh_after_snapshot"])
        self.assertTrue(self.config.config["blink"]["refresh_after_snapshot"])
        mock_write.assert_called_once()

    @patch.object(Configuration, '_Configuration__write_full_yaml_config')
    def test_set_web_photo_option_updates_runtime_state(self, mock_write):
        result = self.config.set_camera_bool_option(
            "web", "take_photo_on_door_open_request", False
        )

        self.assertFalse(result)
        self.assertFalse(self.config.flask_take_photo_on_door_open_request)
        self.assertFalse(
            self.config.get_camera_config_state()["web"]["take_photo_on_door_open_request"]
        )
        self.assertFalse(self.config.config["web"]["take_photo_on_door_open_request"])
        mock_write.assert_called_once()

    def test_set_camera_bool_option_invalid(self):
        with self.assertRaises(ValueError):
            self.config.set_camera_bool_option("blink", "unsupported", True)

    @patch('builtins.open', new_callable=mock_open, read_data='invalid: [yaml')
    @patch('yaml.load', side_effect=yaml.YAMLError('parse error'))
    def test_read_config_yaml_error(self, mock_yaml_load, mock_file):
        with self.assertRaises(YamlReadError):
            self.config._Configuration__read_config('/dummy/base/path/config.yaml')

    @patch('builtins.open', side_effect=PermissionError('denied'))
    def test_read_config_permission_error_is_not_masked(self, mock_file):
        with self.assertRaises(PermissionError):
            self.config._Configuration__read_config('/dummy/base/path/config.yaml')


if __name__ == '__main__':
    unittest.main()
