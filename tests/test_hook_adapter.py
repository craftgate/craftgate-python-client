# -*- coding: utf-8 -*-
import unittest

from craftgate import Craftgate, RequestOptions
from craftgate.model import WebhookData, WebhookEventType, WebhookStatus

MERCHANT_HOOK_KEY = "Aoh7tReTybO6wOjBmOJFFsOR53SBojEp"
VALID_SIGNATURE = "0wRB5XqWJxwwPbn5Z9TcbHh8EGYFufSYTsRMB74N094="


class HookAdapterTest(unittest.TestCase):

    def setUp(self):
        options = RequestOptions(api_key="api-key", secret_key="secret-key", base_url="https://example.invalid")
        self.hook = Craftgate(options).hook()
        self.webhook_data = WebhookData(
            event_type=WebhookEventType.API_VERIFY_AND_AUTH,
            event_timestamp=1661521221,
            status=WebhookStatus.SUCCESS,
            payload_id="584"
        )

    def test_should_verify_valid_signature(self):
        self.assertTrue(self.hook.is_webhook_verified(MERCHANT_HOOK_KEY, VALID_SIGNATURE, self.webhook_data))

    def test_should_verify_valid_signature_with_string_values(self):
        webhook_data = WebhookData(event_type="API_VERIFY_AND_AUTH", event_timestamp=1661521221, status="SUCCESS",
                                   payload_id="584")
        self.assertTrue(self.hook.is_webhook_verified(MERCHANT_HOOK_KEY, VALID_SIGNATURE, webhook_data))

    def test_should_reject_invalid_signature(self):
        for signature in ["0wRB5XqWJxwwPbn5Z9TcbHh8EGYFufSYTsRMB74N095=", "", VALID_SIGNATURE[1:],
                          VALID_SIGNATURE + "A", u"Bsa498wcnaasd4bhx8anxıxcsdnxanalkdjcahxhd"]:
            self.assertFalse(self.hook.is_webhook_verified(MERCHANT_HOOK_KEY, signature, self.webhook_data), signature)

    def test_should_reject_missing_arguments(self):
        self.assertFalse(self.hook.is_webhook_verified(None, VALID_SIGNATURE, self.webhook_data))
        self.assertFalse(self.hook.is_webhook_verified(MERCHANT_HOOK_KEY, None, self.webhook_data))
        self.assertFalse(self.hook.is_webhook_verified(MERCHANT_HOOK_KEY, b"bytes", self.webhook_data))
        self.assertFalse(self.hook.is_webhook_verified(MERCHANT_HOOK_KEY, VALID_SIGNATURE, None))


if __name__ == "__main__":
    unittest.main()
