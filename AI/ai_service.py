import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6KU2w1kf1-Y6dPGYxguL3V8xDH0jVCAw6bmz-z3tle8ug")

def get_ai_recommendation(wasted_gb, usage_pct):
    model = genai.GenerativeModel('gemini-2.5-flash')
    with open("AI/knowledge_base.txt", "r", encoding="utf-8") as f:
        knowledge_base = f.read()

    prompt = f"بصفتك خبير FinOps، الهدر هو {wasted_gb:.2f} GB ونسبة الاستخدام {usage_pct:.2f}%. بناءً على القواعد التالية: {knowledge_base}، قدم توصية احترافية."
    
    response = model.generate_content(prompt)
    return response.text
