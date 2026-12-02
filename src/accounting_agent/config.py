"""Configuração lida do ficheiro .env (os segredos nunca ficam no código)."""
import os

from dotenv import load_dotenv

load_dotenv()

LLM_MODEL = os.getenv("LLM_MODEL", "groq:llama-3.3-70b-versatile")

CHAVES = {
    "groq": "GROQ_API_KEY",
    "google_genai": "GOOGLE_API_KEY",
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
}


def fornecedor(modelo: str = LLM_MODEL) -> str:
    return modelo.split(":", 1)[0]


def verificar_chave(modelo: str = LLM_MODEL) -> None:
    nome = CHAVES.get(fornecedor(modelo))
    if nome and not os.getenv(nome):
        raise SystemExit(
            f"Falta a chave {nome}. Copia .env.example para .env e põe lá a tua chave."
        )
