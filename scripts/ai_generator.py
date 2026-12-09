"""Optional AI summaries. No model ID or free-tier assumption is hard-coded."""
import os

def choose_model(complexity:int)->str|None:
    threshold=int(os.getenv("AI_PREMIUM_COMPLEXITY_THRESHOLD","8"))
    premium=os.getenv("OPENAI_MODEL_PREMIUM","").strip()
    budget=os.getenv("OPENAI_MODEL_BUDGET","").strip()
    return (premium if complexity>=threshold and premium else budget or premium or None)

def summarize(title:str,evidence:str,complexity:int)->str|None:
    if os.getenv("ENABLE_AI_GENERATION","false").lower() not in {"1","true","yes"}: return None
    key=os.getenv("OPENAI_API_KEY","").strip();model=choose_model(complexity)
    if not key or not model:
        print("AI disabled: API key/model not configured; use deterministic notebook summary.")
        return None
    try:
        from openai import OpenAI
        response=OpenAI(api_key=key).responses.create(
            model=model,max_output_tokens=int(os.getenv("AI_MAX_OUTPUT_TOKENS","500")),
            input=[
              {"role":"system","content":"Write a factual, concise project description for a forestry research website. Do not invent methods, findings, dates or citations. Return plain text."},
              {"role":"user","content":f"Project: {title}\nNotebook evidence:\n{evidence[:int(os.getenv('AI_MAX_INPUT_CHARS','10000'))]}"}
            ])
        return (response.output_text or "").strip() or None
    except Exception as exc:
        print(f"AI summary unavailable ({type(exc).__name__}); continue without AI.")
        return None
