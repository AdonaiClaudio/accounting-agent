from accounting_agent import config


def test_fornecedor():
    assert config.fornecedor("groq:llama-3.3-70b-versatile") == "groq"
    assert config.fornecedor("openai:gpt-5-mini") == "openai"
