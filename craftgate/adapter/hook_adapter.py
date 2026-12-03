import base64
import hmac
from enum import Enum
from hashlib import sha256
from typing import Optional

from craftgate.adapter.base_adapter import BaseAdapter
from craftgate.model.webhook_data import WebhookData
from craftgate.request_options import RequestOptions


class HookAdapter(BaseAdapter):
    def __init__(self, request_options: RequestOptions) -> None:
        super(HookAdapter, self).__init__(request_options)

    def is_webhook_verified(self, merchant_hook_key: str, incoming_signature: str, webhook_data: WebhookData) -> bool:
        if merchant_hook_key is None or not isinstance(incoming_signature, str) or webhook_data is None:
            return False

        # Enum values are formatted explicitly: "{}".format() of a str Enum gives "WebhookStatus.SUCCESS" on Python 3.11+.
        data = "{}{}{}{}".format(
            self._enum_value(webhook_data.event_type),
            webhook_data.event_timestamp,
            self._enum_value(webhook_data.status),
            webhook_data.payload_id
        )

        signature = self._generate_hash(merchant_hook_key, data)
        if signature is None:
            return False
        # Constant time comparison so the signature cannot be guessed by measuring response times.
        # Compared as bytes because compare_digest rejects non-ASCII str values.
        return hmac.compare_digest(signature.encode("utf-8"), incoming_signature.encode("utf-8"))

    @staticmethod
    def _enum_value(value):
        return value.value if isinstance(value, Enum) else value

    def _generate_hash(self, merchant_hook_key: str, data: str) -> Optional[str]:
        try:
            key_bytes = merchant_hook_key.encode("utf-8")
            data_bytes = data.encode("utf-8")
            digest = hmac.new(key_bytes, data_bytes, sha256).digest()
            return base64.b64encode(digest).decode("utf-8")
        except Exception:
            return None
