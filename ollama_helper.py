import ollama

def explain_paper(text):

    prompt = f"""
You are an AI Research Paper Assistant.

Analyze the following research paper and explain it in simple language.

Give the following sections:

1. Paper Summary
2. Problem Statement
3. Objectives
4. Methodology
5. Dataset Used
6. Results
7. Advantages
8. Limitations
9. Future Scope
10. Simple explanation for a student

Research Paper:
{text}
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