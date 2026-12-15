from langfuse import Langfuse

# from observability.masking.masking import mask_otel_spans

# Initialize this shared client before any Langfuse CallbackHandler is created.
#langfuse_client = Langfuse(mask_otel_spans=mask_otel_spans)
#langfuse_handler = CallbackHandler()


# DOMYSLNE INICJALIZACJE LANGFUSE
langfuse_client = Langfuse()

# KROK 1 - Włączenie Observability w Langfuse
# from langfuse.langchain import CallbackHandler
# langfuse_client = Langfuse()
# langfuse_handler = CallbackHandler()
# KROK 1 - KONIEC