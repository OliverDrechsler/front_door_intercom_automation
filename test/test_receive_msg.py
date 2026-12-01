import unittest
from concurrent.futures import Future
from unittest.mock import MagicMock, Mock, patch, AsyncMock
import asyncio
import threading
import queue
import tempfile
import os
import telebot
from config import config_util
from config.data_class import Camera_Task, Open_Door_Task
from bot.receive_msg import ReceivingMessage


class TestReceivingMessage(unittest.TestCase):

    def setUp(self):
        self.shutdown_event = threading.Event()
        self.restart_event = threading.Event()
        self.config = Mock(spec=config_util.Configuration)
        self.loop = asyncio.new_event_loop()
        self.camera_task_queue_async = AsyncMock(asyncio.Queue)
        self.door_open_task_queue = queue.Queue()
        self.bot = MagicMock(spec=telebot.TeleBot)
        self.bot.message_handler.side_effect = lambda *args, **kwargs: (lambda func: func)

        self.config.bot = self.bot
        self.config.telegram_chat_nr = 123456
        self.config.allowed_user_ids = {"user1": "111", "user2": "222", "admin_user": "333"}
        self.config.admin_users = ["admin_user"]
        self.config.otp_password = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
        self.config.otp_length = 6
        self.config.hash_type = 'sha1'
        self.config.otp_interval = 30
        self.config.get_telegram_user_state = MagicMock(return_value={"enabled": ["user1"], "disabled": ["user2"]})
        self.config.write_telegram_user_state = MagicMock()
        self.config.web_user_dict = {"admin_user": "webadminpw", "web_user": "webpw"}
        self.config.get_web_user_state = MagicMock(return_value={"enabled": ["admin_user"], "disabled": ["web_user"]})
        self.config.write_web_user_state = MagicMock()
        self.config.telegram_take_photo_on_door_open_request = True

        self.receiving_message = ReceivingMessage(
            self.shutdown_event,
            self.config,
            self.loop,
            self.camera_task_queue_async,
            self.door_open_task_queue,
            self.restart_event,
        )

    @staticmethod
    def _mock_run_coroutine_threadsafe(coroutine, loop):
        coroutine.close()
        future = Future()
        future.set_result(None)
        return future

    def test_start_bot_polling(self):
        self.receiving_message.bot.infinity_polling = MagicMock()
        self.receiving_message.start()
        self.receiving_message.bot.infinity_polling.assert_called_once()

    def test_stop_bot_polling(self):
        self.receiving_message.bot.stop_polling = MagicMock()
        self.receiving_message.bot.remove_webhook = MagicMock()
        self.receiving_message.stop()
        self.receiving_message.bot.stop_polling.assert_called_once()
        self.receiving_message.bot.remove_webhook.assert_called_once()

    @patch('telebot.types.Message')
    def test_receive_any_msg_text(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"
        mock_message.text = "123456"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)
        self.receiving_message._ReceivingMessage__validate_msg_text_has_code = MagicMock(return_value=True)

        self.receiving_message.receive_any_msg_text(mock_message)
        self.receiving_message._ReceivingMessage__validate_msg_text_has_code.assert_called_once_with(message=mock_message)

    @patch('telebot.types.Message')
    def test_take_foto(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)

        with patch('bot.receive_msg.asyncio.run_coroutine_threadsafe',
                   side_effect=self._mock_run_coroutine_threadsafe):
            self.receiving_message.take_foto(mock_message)

        self.camera_task_queue_async.put.assert_called_once()

    @patch('telebot.types.Message')
    def test_command_logs_sender_username_and_id(self, MockMessage):
        mock_message = MockMessage()
        mock_message.text = "/foto extra-value"
        mock_message.from_user.id = "111"
        mock_message.from_user.username = "telegram_user"
        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=False)

        with patch.object(self.receiving_message.logger, "info") as mock_info:
            self.receiving_message.take_foto(mock_message)

        mock_info.assert_called_once_with(
            "Received Telegram command %s with value %s from user %s (id=%s)",
            "/foto",
            "extra-value",
            "telegram_user",
            "111",
        )

    @patch('telebot.types.Message')
    def test_take_picam_foto(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)

        with patch('bot.receive_msg.asyncio.run_coroutine_threadsafe',
                   side_effect=self._mock_run_coroutine_threadsafe):
            self.receiving_message.take_picam_foto(mock_message)

        self.camera_task_queue_async.put.assert_called_once()

    @patch('telebot.types.Message')
    def test_take_blink_foto(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)

        with patch('bot.receive_msg.asyncio.run_coroutine_threadsafe',
                   side_effect=self._mock_run_coroutine_threadsafe):
            self.receiving_message.take_blink_foto(mock_message)

        self.camera_task_queue_async.put.assert_called_once()

    @patch('telebot.types.Message')
    def test_register_bink_authentication(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)
        self.receiving_message._ReceivingMessage__rcv_blink_auth = MagicMock()

        self.receiving_message.register_bink_authentication(mock_message)
        self.receiving_message._ReceivingMessage__rcv_blink_auth.assert_called_once_with(mock_message)

    @patch('telebot.types.Message')
    def test_rcv_blink_auth_invalid_token(self, MockMessage):
        mock_message = MockMessage()
        mock_message.text = "/blink_auth abc123"

        self.receiving_message._ReceivingMessage__rcv_blink_auth(mock_message)

        self.bot.reply_to.assert_called_once_with(message=mock_message, text="no blink token detected")

    @patch('telebot.types.Message')
    def test_get_allowed(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        self.receiving_message._ReceivingMessage__get_allowed_user = MagicMock(return_value=True)

        result = self.receiving_message._ReceivingMessage__get_allowed(mock_message)
        self.assertTrue(result)

    @patch('telebot.types.Message')
    def test_get_allowed_user(self, MockMessage):
        mock_message = MockMessage()
        mock_message.from_user.id = "111"

        result = self.receiving_message._ReceivingMessage__get_allowed_user(mock_message)
        self.assertTrue(result)

    @patch('telebot.types.Message')
    def test_get_allowed_user_returns_false_for_disabled_user(self, MockMessage):
        mock_message = MockMessage()
        mock_message.from_user.id = "222"

        result = self.receiving_message._ReceivingMessage__get_allowed_user(mock_message)
        self.assertFalse(result)

    @patch('telebot.types.Message')
    def test_get_allowed_user_returns_false_for_unknown_user(self, MockMessage):
        mock_message = MockMessage()
        mock_message.from_user.id = "999"

        result = self.receiving_message._ReceivingMessage__get_allowed_user(mock_message)
        self.assertFalse(result)

    @patch('telebot.types.Message')
    def test_enable_user_updates_json_state(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/enable user2"
        mock_message.from_user.id = "333"  # admin_user ID

        self.receiving_message.enable_user(mock_message)

        self.config.write_telegram_user_state.assert_called_once_with(
            {"enabled": ["user1", "user2"], "disabled": []}
        )
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="user2 enabled")

    @patch('telebot.types.Message')
    def test_enable_user_matches_case_insensitive(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/enable UsEr2"
        mock_message.from_user.id = "333"  # admin_user ID

        self.receiving_message.enable_user(mock_message)

        self.config.write_telegram_user_state.assert_called_once_with(
            {"enabled": ["user1", "user2"], "disabled": []}
        )
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="user2 enabled")

    @patch('telebot.types.Message')
    def test_disable_user_updates_json_state(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/disable user1"
        mock_message.from_user.id = "333"  # admin_user ID

        self.receiving_message.disable_user(mock_message)

        self.config.write_telegram_user_state.assert_called_once_with(
            {"enabled": [], "disabled": ["user2", "user1"]}
        )
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="user1 disabled")

    @patch('telebot.types.Message')
    def test_disable_user_blocks_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/disable admin_user"
        mock_message.from_user.id = "333"  # admin_user ID

        self.receiving_message.disable_user(mock_message)

        self.config.write_telegram_user_state.assert_not_called()
        self.bot.reply_to.assert_called_once_with(
            message=mock_message, text="admin_user is admin and cannot be disabled"
        )

    @patch('telebot.types.Message')
    def test_enable_user_ignores_non_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/enable user2"
        mock_message.from_user.id = "111"  # user1 ID

        self.receiving_message.enable_user(mock_message)

        self.config.write_telegram_user_state.assert_not_called()

    @patch('telebot.types.Message')
    def test_enable_user_accepts_admin_id(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/enable user2"
        mock_message.from_user.id = "333"  # admin_user ID

        self.config.admin_users = ["admin_user"]

        self.receiving_message.enable_user(mock_message)

        self.config.write_telegram_user_state.assert_called_once_with(
            {"enabled": ["user1", "user2"], "disabled": []}
        )

    @patch('telebot.types.Message')
    def test_list_user_sends_user_status(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)

        self.receiving_message.list_user(mock_message)

        self.bot.reply_to.assert_called_once_with(
            message=mock_message,
            text=(
                "Telegram users:\nEnabled users:\n- user1\n\nDisabled users:\n- user2\n\n"
                "Web users:\nEnabled users:\n- admin_user\n\nDisabled users:\n- web_user"
            )
        )

    @patch('telebot.types.Message')
    def test_web_enable_user_updates_json_state(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/web_enable web_user"
        mock_message.from_user.id = "333"  # admin_user ID

        self.receiving_message.enable_web_user(mock_message)

        self.config.write_web_user_state.assert_called_once_with(
            {"enabled": ["admin_user", "web_user"], "disabled": []}
        )
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="web user web_user enabled")

    @patch('telebot.types.Message')
    def test_web_disable_user_blocks_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.text = "/web_disable admin_user"
        mock_message.from_user.id = "333"  # admin_user ID

        self.config.get_web_user_state = MagicMock(return_value={"enabled": ["admin_user", "web_user"], "disabled": []})
        self.receiving_message.disable_web_user(mock_message)

        self.config.write_web_user_state.assert_not_called()
        self.bot.reply_to.assert_called_once_with(
            message=mock_message, text="admin_user is admin and cannot be disabled"
        )

    @patch('telebot.types.Message')
    def test_list_web_user_sends_user_status(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)

        self.receiving_message.list_web_user(mock_message)

        self.bot.reply_to.assert_called_once_with(
            message=mock_message,
            text="Enabled web users:\n- admin_user\n\nDisabled web users:\n- web_user"
        )

    @patch('telebot.types.Message')
    def test_list_user_ignores_not_allowed_user(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "999"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=False)

        self.receiving_message.list_user(mock_message)

        self.bot.reply_to.assert_not_called()

    @patch('telebot.types.Message')
    def test_send_help_sends_command_overview(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)

        self.receiving_message.send_help(mock_message)

        self.bot.send_message.assert_called_once()
        kwargs = self.bot.send_message.call_args.kwargs
        self.assertEqual(kwargs["chat_id"], mock_message.chat.id)
        self.assertIn("/list_user", kwargs["text"])
        self.assertIn("/camera_get", kwargs["text"])
        self.assertIn("/camera_switch", kwargs["text"])
        self.assertIn("/camera_set", kwargs["text"])
        self.assertIn("/restart", kwargs["text"])
        self.assertIn("/help", kwargs["text"])

    @patch('telebot.types.Message')
    def test_send_help_ignores_not_allowed_user(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "999"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=False)

        self.receiving_message.send_help(mock_message)

        self.bot.reply_to.assert_not_called()

    @patch('telebot.types.Message')
    def test_get_camera_config_sends_state(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"

        self.receiving_message._ReceivingMessage__get_allowed = MagicMock(return_value=True)
        self.config.get_camera_config_state = MagicMock(return_value={
            "photo_general": {"default_camera_type": "blink", "enable_detect_daylight": True},
            "blink": {"enabled": True, "night_vision": False, "image_brightening": True},
            "picam": {"enabled": True, "night_vision": True, "image_brightening": False},
            "telegram": {"take_photo_on_door_open_request": True},
            "web": {"take_photo_on_door_open_request": True},
        })

        self.receiving_message.get_camera_config(mock_message)

        self.bot.reply_to.assert_called_once()
        kwargs = self.bot.reply_to.call_args.kwargs
        self.assertIn("photo_general.default_camera_type: blink", kwargs["text"])
        self.assertIn("blink.night_vision: False", kwargs["text"])

    @patch('telebot.types.Message')
    def test_switch_camera_calls_config_for_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "333"

        self.receiving_message._ReceivingMessage__is_admin = MagicMock(return_value=True)
        self.config.switch_default_camera_type = MagicMock(return_value="picam")

        self.receiving_message.switch_camera(mock_message)

        self.config.switch_default_camera_type.assert_called_once()
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="default_camera_type switched to picam")

    @patch('telebot.types.Message')
    def test_set_camera_config_updates_bool_option(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "333"
        mock_message.text = "/camera_set blink night_vision off"

        self.receiving_message._ReceivingMessage__is_admin = MagicMock(return_value=True)
        self.config.set_camera_bool_option = MagicMock(return_value=False)

        self.receiving_message.set_camera_config(mock_message)

        self.config.set_camera_bool_option.assert_called_once_with(
            section="blink", option="night_vision", value=False
        )
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="blink.night_vision set to False")

    @patch('telebot.types.Message')
    def test_set_camera_config_invalid_usage(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "333"
        mock_message.text = "/camera_set"

        self.receiving_message._ReceivingMessage__is_admin = MagicMock(return_value=True)

        self.receiving_message.set_camera_config(mock_message)

        self.bot.reply_to.assert_called_once_with(
            message=mock_message,
            text="Usage: /camera_set <section> <option> <on|off>",
        )

    @patch('telebot.types.Message')
    def test_restart_requests_full_restart_for_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "333"
        mock_message.text = "/restart"

        self.receiving_message.restart(mock_message)

        self.assertTrue(self.restart_event.is_set())
        self.assertTrue(self.shutdown_event.is_set())
        self.bot.reply_to.assert_called_once_with(message=mock_message, text="Restarting application...")
        self.bot.stop_polling.assert_called_once()

    @patch('telebot.types.Message')
    def test_restart_ignores_non_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"
        mock_message.text = "/restart"

        self.receiving_message.restart(mock_message)

        self.assertFalse(self.restart_event.is_set())
        self.assertFalse(self.shutdown_event.is_set())
        self.bot.reply_to.assert_not_called()
        self.bot.stop_polling.assert_not_called()

    @patch('telebot.types.Message')
    def test_list_queued_tasks_for_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "333"
        mock_message.text = "/queue"
        self.receiving_message.camera_task_queue_async = asyncio.Queue()
        self.receiving_message.camera_task_queue_async.put_nowait(
            Camera_Task(photo=True, blink_mfa="sensitive-token")
        )
        self.door_open_task_queue.put(Open_Door_Task(open=True))

        def run_coroutine(coroutine, loop):
            future = Future()
            try:
                future.set_result(loop.run_until_complete(coroutine))
            except Exception as error:
                future.set_exception(error)
            return future

        with patch('bot.receive_msg.asyncio.run_coroutine_threadsafe', side_effect=run_coroutine):
            self.receiving_message.list_queued_tasks(mock_message)

        report = self.bot.reply_to.call_args.kwargs["text"]
        self.assertIn("Total queued tasks: 2", report)
        self.assertIn("Camera queue: 1", report)
        self.assertIn("Door-open queue: 1", report)
        self.assertIn("Camera_Task (photo, blink_mfa=set)", report)
        self.assertIn("Open_Door_Task (open=True)", report)
        self.assertNotIn("sensitive-token", report)

    @patch('telebot.types.Message')
    def test_list_queued_tasks_ignores_non_admin(self, MockMessage):
        mock_message = MockMessage()
        mock_message.chat.id = "123456"
        mock_message.from_user.id = "111"
        mock_message.text = "/queue"

        with patch('bot.receive_msg.asyncio.run_coroutine_threadsafe') as run_coroutine:
            self.receiving_message.list_queued_tasks(mock_message)

        run_coroutine.assert_not_called()
        self.bot.reply_to.assert_not_called()

    def test_schedule_camera_task_logs_scheduling_failure(self):
        with patch('bot.receive_msg.asyncio.run_coroutine_threadsafe',
                   side_effect=RuntimeError("loop closed")), \
                patch.object(self.receiving_message.logger, 'error') as mock_error:
            self.receiving_message._ReceivingMessage__schedule_camera_task(
                Camera_Task(chat_id="123456", reply=True, photo=True)
            )

        mock_error.assert_called_once()

    def test_validate_msg_text_has_code(self):
        mock_message = MagicMock()
        mock_message.text = "123456"

        self.receiving_message._ReceivingMessage__verify_otp_code_in_msg = MagicMock(return_value=True)

        result = self.receiving_message._ReceivingMessage__validate_msg_text_has_code(mock_message)
        self.assertTrue(result)

    @patch('telebot.types.Message')
    @patch('pyotp.TOTP.verify')
    def test_verify_otp_code_in_msg(self, MockVerify, MockMessage):
        mock_message = MockMessage()
        mock_message.text = "123456"

        MockVerify.return_value = True

        result = self.receiving_message._ReceivingMessage__verify_otp_code_in_msg(mock_message)
        self.assertTrue(result)
        self.assertFalse(self.door_open_task_queue.empty())
        task = self.door_open_task_queue.get()
        self.assertEqual(task.open, True)
        self.assertEqual(task.reply, True)
        self.assertEqual(task.chat_id, 123456)
        self.assertEqual(task.message, mock_message)


if __name__ == '__main__':
    unittest.main()
