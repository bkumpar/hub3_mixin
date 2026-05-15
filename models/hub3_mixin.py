# -*- coding: utf-8 -*-
# © 2026 Boris Kumpar. All rights reserved.
# License OPL-1 (https://www.odoo.com/documentation/user/licence.html)

import base64
import logging
from io import BytesIO

from odoo import models

_logger = logging.getLogger(__name__)


class Hub3Mixin(models.AbstractModel):
    _name = 'hub3.mixin'
    _description = 'HUB-3 PDF417 Barcode Mixin'

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def _generate_hub3_barcode(
        self,
        amount,
        payer_name,
        payer_address,
        payer_city,
        receiver_name,
        receiver_address,
        receiver_city,
        receiver_iban,
        model,
        reference_number,
        purpose_code,
        payment_description,
        currency='EUR',
    ):
        """
        Generate a HUB-3 compliant PDF417 barcode and return it as a
        base64-encoded PNG string, ready to embed in reports or Binary fields.

        :param float amount: Payment amount (e.g. 123.45)
        :param str payer_name: Full name of the payer (max 35 chars)
        :param str payer_address: Street address of the payer (max 35 chars)
        :param str payer_city: City of the payer (max 35 chars)
        :param str receiver_name: Full name of the receiver (max 35 chars)
        :param str receiver_address: Street address of the receiver (max 35 chars)
        :param str receiver_city: City of the receiver (max 35 chars)
        :param str receiver_iban: Receiver IBAN (e.g. HR1210010051863000160)
        :param str model: Croatian payment model code (e.g. HR00, HR01)
        :param str reference_number: Poziv na broj primatelja
        :param str purpose_code: ISO 20022 purpose code (e.g. TAXS, OTHR)
        :param str payment_description: Short payment description (max 35 chars)
        :param str currency: Currency code, default EUR
        :return: Base64-encoded PNG string or False on error
        :rtype: str or bool
        """
        try:
            hub3_text = self._build_hub3_text(
                amount=amount,
                payer_name=payer_name,
                payer_address=payer_address,
                payer_city=payer_city,
                receiver_name=receiver_name,
                receiver_address=receiver_address,
                receiver_city=receiver_city,
                receiver_iban=receiver_iban,
                model=model,
                reference_number=reference_number,
                purpose_code=purpose_code,
                payment_description=payment_description,
                currency=currency,
            )
            return self._encode_pdf417(hub3_text)
        except Exception as e:
            _logger.exception("HUB-3 barcode generation failed: %s", e)
            return False

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _build_hub3_text(
        self,
        amount,
        payer_name,
        payer_address,
        payer_city,
        receiver_name,
        receiver_address,
        receiver_city,
        receiver_iban,
        model,
        reference_number,
        purpose_code,
        payment_description,
        currency,
    ):
        """
        Build the 23-line HUB-3 plain-text string.

        HUB-3 format (Croatian payment standard):
            Line 1:  HRVHUB30
            Line 2:  Currency (e.g. EUR)
            Line 3:  Amount formatted as %.2f (e.g. 1234.56)
            Line 4:  Payer name        (max 35)
            Line 5:  Payer address     (max 35)
            Line 6:  Payer city        (max 35)
            Line 7:  Receiver name     (max 35)
            Line 8:  Receiver address  (max 35)
            Line 9:  Receiver city     (max 35)
            Line 10: Receiver IBAN
            Line 11: Payment model     (e.g. HR00)
            Line 12: Reference number  (poziv na broj)
            Line 13: Purpose code      (e.g. TAXS)
            Line 14: Payment description (max 35)
            Lines 15-23: empty (padding to exactly 23 lines)
        """
        lines = [
            'HRVHUB30',
            currency[:3],
            '%.2f' % amount,
            payer_name[:35] if payer_name else '',
            payer_address[:35] if payer_address else '',
            payer_city[:35] if payer_city else '',
            receiver_name[:35] if receiver_name else '',
            receiver_address[:35] if receiver_address else '',
            receiver_city[:35] if receiver_city else '',
            receiver_iban or '',
            model or '',
            reference_number or '',
            purpose_code[:4] if purpose_code else 'OTHR',
            payment_description[:35] if payment_description else '',
        ]

        while len(lines) < 23:
            lines.append('')

        return '\n'.join(lines)

    def _encode_pdf417(self, hub3_text):
        """
        Encode HUB-3 text as a PDF417 barcode and return base64 PNG.
        Requires: pdf417gen, Pillow
        """
        import pdf417gen

        codes = pdf417gen.encode(hub3_text, columns=6, security_level=2)
        image = pdf417gen.render_image(codes, scale=2, ratio=2, padding=5)

        buffer = BytesIO()
        image.save(buffer, format='PNG')
        return base64.b64encode(buffer.getvalue()).decode('utf-8')
