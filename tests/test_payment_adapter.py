# -*- coding: utf-8 -*-
import unittest

from craftgate import Craftgate, RequestOptions

CALLBACK_KEY = "merchantThreeDsCallbackKeySndbox"
VALID_HASH = "1d3fa1e51fe7c350185c5a7f8c3ff513a991367b08c16a56f4ab9abeb738a1e1"


def params(hash_val=None):
    result = {
        "paymentId": "5",
        "conversationData": "conversation-data",
        "conversationId": "conversation-id",
        "status": "SUCCESS",
        "completeStatus": "WAITING"
    }
    if hash_val is not None:
        result["hash"] = hash_val
    return result


class PaymentAdapterTest(unittest.TestCase):

    def setUp(self):
        options = RequestOptions(api_key="api-key", secret_key="secret-key", base_url="https://example.invalid")
        self.payment = Craftgate(options).payment()

    def test_should_verify_valid_3ds_callback_hash(self):
        self.assertTrue(self.payment.is_3d_secure_callback_verified(CALLBACK_KEY, params(VALID_HASH)))

    def test_should_reject_invalid_3ds_callback_hash(self):
        for hash_val in ["1d3fa1e51fe7c350185c5a7f8c3ff513a991367b08c16a56f4ab9abeb738a1e2", "", VALID_HASH[1:],
                         VALID_HASH + "0", u"ı" + VALID_HASH[1:]]:
            self.assertFalse(self.payment.is_3d_secure_callback_verified(CALLBACK_KEY, params(hash_val)), hash_val)

    def test_should_reject_missing_3ds_callback_arguments(self):
        self.assertFalse(self.payment.is_3d_secure_callback_verified(CALLBACK_KEY, params()))
        self.assertFalse(self.payment.is_3d_secure_callback_verified(None, params(VALID_HASH)))
        self.assertFalse(self.payment.is_3d_secure_callback_verified(CALLBACK_KEY, None))


if __name__ == "__main__":
    unittest.main()
