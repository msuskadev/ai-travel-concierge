from langfuse import Langfuse
from langfuse.langchain import CallbackHandler

from observability.masking.masking import mask_otel_spans


# Initialize this shared client before any Langfuse CallbackHandler is created.
langfuse_client = Langfuse(mask_otel_spans=mask_otel_spans)
langfuse_handler = CallbackHandler()
