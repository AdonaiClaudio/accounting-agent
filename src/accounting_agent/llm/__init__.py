"""Ligação ao LLM. Troca-se de fornecedor só no .env (LLM_MODEL=fornecedor:modelo)."""
from langchain.chat_models import init_chat_model

from accounting_agent import config


def get_llm(modelo: str | None = None, **kwargs):
    modelo = modelo or config.LLM_MODEL
    config.verificar_chave(modelo)
    return init_chat_model(modelo, **kwargs)
