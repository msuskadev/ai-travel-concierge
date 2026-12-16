from langfuse import Langfuse
from langfuse.langchain import CallbackHandler


# DOMYSLNE INICJALIZACJE LANGFUSE
langfuse_client = Langfuse()

# KROK 1 - Włączenie Observability w Langfuse
# langfuse_client = Langfuse()
# langfuse_handler = CallbackHandler()
# KROK 1 - KONIEC

# KROK 8 - Maskowanie danych w Langfuse
# UWAGA: ZAKOMENTUJ WSZYSTKIE POPRZEDNIE INICJALIZACJE LANGFUSE, 
# ABY UNIKNĄĆ KONFLIKTÓW
# from observability.masking.masking import mask_otel_spans

# langfuse_client = Langfuse(mask_otel_spans=mask_otel_spans)
# langfuse_handler = CallbackHandler()
# KROK 8 - KONIEC