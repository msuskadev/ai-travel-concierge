import re
from typing import Optional

from langfuse import Langfuse
from langfuse.types import (
    MaskOtelSpansParams,
    MaskOtelSpansResult,
    OtelSpanPatch,
)

email_pattern = re.compile(r"\b[\w.-]+?@[\w.-]+?\.\w+?\b")
phone_pattern = re.compile(r"(?<!\w)(?:\+\s*)?\d(?:[\s().-]*\d){8,14}(?!\w)")
credit_card_pattern = re.compile(r"(?<!\w)\d(?:[ -]?\d){12,18}(?!\w)")

def mask_otel_spans(
    *, params: MaskOtelSpansParams
) -> Optional[MaskOtelSpansResult]:
    patches = {}

    for identifier, span in params.spans.items():
        replacements = {}

        for key, value in span.attributes.items():
            if isinstance(value, str):
                masked_value = email_pattern.sub("[ZAMASKOWANY EMAIL]", value)
                masked_value = credit_card_pattern.sub("[ZAMASKOWANY NUMER KARTY KREDYTOWEJ]", masked_value)
                masked_value = phone_pattern.sub("[ZAMASKOWANY NUMER TELEFONU]", masked_value)

                if masked_value != value:
                    replacements[key] = masked_value

        if replacements:
            patches[identifier] = OtelSpanPatch(set_attributes=replacements)

    return MaskOtelSpansResult(span_patches=patches)
