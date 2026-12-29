from llm_embeddings_mini_project.src import config

def test_model_names_exist():
    assert config.CHAT_MODEL
    assert config.EMBEDDING_MODEL
