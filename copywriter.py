import os
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
product_name = input("Product Name: ").strip()
platform = input("Platform (LinkedIn/Instagram/Email): ").strip()
tone = input("Tone (Professional/Fun/Bold/Casual): ").strip()
prompt = f"""
Write a {tone} marketing copy for a product called "{product_name}",
optimized specifically for {platform}.

Follow these platform rules:
- If LinkedIn: professional, slightly longer, no emojis, focus on value/ROI.
- If Instagram: short, catchy, use emojis, add relevant hashtags.
- If Email: include a subject line, greeting, body, and call-to-action.

Only return the final copy — no explanations, no extra text.
"""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": prompt}],
    temperature=0.8,
    top_p=0.9
)

final_copy = response.choices[0].message.content
print("\n--- Generated Copy ---\n")
print(final_copy)