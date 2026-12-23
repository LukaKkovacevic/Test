from groq import Groq

r = Groq().chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content":
        "Poruka: 'Ne radi mi nalog!' Odgovori samo: HITNO ili NIJE HITNO"}],
)
print(r.choices[0].message.content)