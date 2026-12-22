import unittest
from unittest.mock import Mock, patch

import requests

from fish_retry import request_voice


def reply(code):
    return Mock(status_code=code, ok=code == 200, headers={'Retry-After': '3'})


@patch('fish_retry.time.sleep')
@patch('fish_retry.requests.post')
class VoiceRetryTests(unittest.TestCase):
    def speak(self):
        return request_voice('offline', headers={'model': 's3-pro-free'})

    def test_transient_failure(self, post, sleep):
        post.side_effect = [requests.ConnectionError(), reply(429), reply(200)]
        self.assertTrue(self.speak().ok)
        self.assertEqual(post.call_count, 3)
        self.assertEqual(sleep.call_count, 2)

    def test_stop_at_cap(self, post, sleep):
        post.return_value = reply(503)
        with self.assertRaises(RuntimeError):
            self.speak()
        self.assertEqual(post.call_count, 3)
        self.assertEqual(sleep.call_args_list[0].args, (3,))

    def test_permanent_error_or_paid_model(self, post, sleep):
        post.return_value = reply(401)
        with self.assertRaises(RuntimeError):
            self.speak()
        with self.assertRaises(ValueError):
            request_voice('offline', headers={'model': 'other'})
        post.assert_called_once()
        sleep.assert_not_called()
