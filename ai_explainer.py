import ollama


def ask_ai(paper_text, question):

    prompt = f"""
You are an AI Research Paper Explainer.

Use the research paper below to answer the user's question.

Research Paper:
{paper_text}

User Question:
{question}

Instructions:
- Answer only using information from the paper when possible.
- Explain difficult concepts in simple language.
- If the answer is not available in the paper, clearly say so.
- Give a detailed but easy-to-understand answer.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]