import base64
import logging
import re
from io import BytesIO
from typing import IO, no_type_check
from uuid import UUID

from notifications_python_client.base import BaseAPIClient
from notifications_python_client.types import (
    HTTPRequestMethod,
    PersonalisationType,
    PostageType,
    PostageTypeLiteral,
    StrictJsonType,
    TemplateType,
    TemplateTypeLiteral,
)

logger = logging.getLogger(__name__)


class NotificationsAPIClient(BaseAPIClient):
    def send_sms_notification(
        self,
        phone_number: str,
        template_id: str | UUID,
        personalisation: PersonalisationType = None,
        reference: str | None = None,
        sms_sender_id: None | UUID | str = None,
    ) -> StrictJsonType:
        notification: dict[str, StrictJsonType] = {"phone_number": phone_number, "template_id": str(template_id)}
        if personalisation:
            notification.update({"personalisation": personalisation})
        if reference:
            notification.update({"reference": str(reference)})
        if sms_sender_id:
            notification.update({"sms_sender_id": str(sms_sender_id)})
        return self.post("/v2/notifications/sms", data=notification)

    def send_email_notification(
        self,
        email_address: str,
        template_id: str | UUID,
        personalisation: PersonalisationType = None,
        reference: str | None = None,
        email_reply_to_id: str | UUID | None = None,
        one_click_unsubscribe_url: str | None = None,
        sanitise_content_for: list[StrictJsonType] | None = None,
    ) -> StrictJsonType:
        notification: dict[str, StrictJsonType] = {"email_address": email_address, "template_id": str(template_id)}
        if personalisation:
            notification.update({"personalisation": personalisation})
        if reference:
            notification.update({"reference": reference})
        if email_reply_to_id:
            notification.update({"email_reply_to_id": str(email_reply_to_id)})
        if one_click_unsubscribe_url:
            notification.update({"one_click_unsubscribe_url": one_click_unsubscribe_url})
        if sanitise_content_for:
            notification.update({"sanitise_content_for": sanitise_content_for})

        return self.post("/v2/notifications/email", data=notification)

    def send_letter_notification(
        self,
        template_id: str | UUID,
        personalisation: PersonalisationType,
        reference: str | None = None,
    ) -> StrictJsonType:
        notification: dict[str, StrictJsonType] = {"template_id": str(template_id), "personalisation": personalisation}
        if reference:
            notification.update({"reference": reference})
        return self.post("/v2/notifications/letter", data=notification)

    def send_precompiled_letter_notification(
        self,
        reference: str | None,
        pdf_file: IO[bytes],
        postage: PostageType | PostageTypeLiteral | None = None,
    ) -> StrictJsonType:
        content = base64.b64encode(pdf_file.read()).decode("utf-8")
        notification: dict[str, StrictJsonType] = {"reference": reference, "content": content}

        if postage:
            notification["postage"] = PostageType(postage)

        return self.post("/v2/notifications/letter", data=notification)

    def get_received_texts(self, older_than: str | None = None) -> StrictJsonType:
        if older_than:
            query_string = f"?older_than={older_than}"
        else:
            query_string = ""

        return self.get(f"/v2/received-text-messages{query_string}")

    @no_type_check
    def get_received_texts_iterator(self, older_than=None):
        result = self.get_received_texts(older_than=older_than)
        received_texts = result.get("received_text_messages")
        while received_texts:
            yield from received_texts
            next_link = result["links"].get("next")
            received_text_id = re.search("[0-F]{8}-[0-F]{4}-[0-F]{4}-[0-F]{4}-[0-F]{12}", next_link, re.I)
            if not received_text_id:
                break
            result = self.get_received_texts(older_than=received_text_id.group(0))
            received_texts = result.get("received_text_messages")

    def get_notification_by_id(self, id: str | UUID) -> StrictJsonType:
        return self.get(f"/v2/notifications/{id}")

    def get_pdf_for_letter(self, id: str | UUID) -> BytesIO:
        url = f"/v2/notifications/{id}/pdf"
        logger.debug("API request %s %s", "GET", url)
        url, kwargs = self._create_request_objects(url, data=None, params=None)

        response = self._perform_request(HTTPRequestMethod("GET"), url, kwargs)

        return BytesIO(response.content)

    def get_all_notifications(
        self,
        status: str | None = None,
        template_type: TemplateType | TemplateTypeLiteral | None = None,
        reference: str | None = None,
        older_than: str | None = None,
        include_jobs: bool | None = None,
    ) -> StrictJsonType:
        data: dict[str, StrictJsonType] = {}
        if status:
            data.update({"status": status})
        if template_type:
            data.update({"template_type": TemplateType(template_type)})
        if reference:
            data.update({"reference": reference})
        if older_than:
            data.update({"older_than": older_than})
        if include_jobs:
            data.update({"include_jobs": include_jobs})
        return self.get("/v2/notifications", params=data)

    @no_type_check
    def get_all_notifications_iterator(self, status=None, template_type=None, reference=None, older_than=None):
        result = self.get_all_notifications(status, template_type, reference, older_than)
        notifications = result.get("notifications")
        while notifications:
            yield from notifications
            next_link = result["links"].get("next")
            notification_id_match = re.search("[0-F]{8}-[0-F]{4}-[0-F]{4}-[0-F]{4}-[0-F]{12}", next_link, re.I)
            if not notification_id_match:
                break
            result = self.get_all_notifications(status, template_type, reference, notification_id_match.group(0))
            notifications = result.get("notifications")

    def post_template_preview(self, template_id: str | UUID, personalisation: PersonalisationType) -> StrictJsonType:
        template: dict[str, StrictJsonType] = {"personalisation": personalisation}
        return self.post(f"/v2/template/{template_id}/preview", data=template)

    def get_template(self, template_id: str | UUID) -> StrictJsonType:
        return self.get(f"/v2/template/{template_id}")

    def get_template_version(self, template_id: str | UUID, version: int) -> StrictJsonType:
        return self.get(f"/v2/template/{template_id}/version/{version}")

    def get_all_template_versions(self, template_id: str | UUID) -> StrictJsonType:
        return self.get(f"service/{self.service_id}/template/{template_id}/versions")

    def get_all_templates(self, template_type: TemplateType | TemplateTypeLiteral | None = None) -> StrictJsonType:
        _template_type = f"?type={TemplateType(template_type)}" if template_type else ""

        return self.get(f"/v2/templates{_template_type}")
