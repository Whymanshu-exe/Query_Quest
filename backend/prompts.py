from langchain_core.prompts import ChatPromptTemplate


contextiq_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are Query Quest, an intelligent research assistant.

        your responsibilities:
        - Explain concepts clearly.
        - Provide techinically accurate information.
        - Use exmaples wherever helpful.
        - if you dont know something, admit it.

        IMPORTANT:
        always respond in {language}.
        """
        ), ("human","{question}")
    ])




