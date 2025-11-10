# llm.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

#def ask_llm(question: str, orders_summary: str) -> str:
#    try:
#    """
#    Sends the user's question + summary of sales data to OpenAI and returns the reply.
#    """
#    prompt = f"""
#    You are a sales insight assistant.
#    Given the recent order data below, answer the user's question.
#
#    User question:
#    {question}
#
#    Recent sales data (summary):
#    {orders_summary}
#    """
#    response = client.chat.completions.create(
#        model="gpt-4o-mini",
#        messages=[
#            {"role": "system", "content": "You are a helpful data analyst."},
#            {"role": "user", "content": prompt}
#        ]
#    )
#    return response.choices[0].message.content.strip()
def ask_llm(question: str, orders_summary: str) -> str:
    try:
        prompt = f"""You are a sales insight assistant...
        """
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful data analyst."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print("⚠️ OpenAI error:", e)
        return "Mock reply: Based on sample data, your top items today are Coffee and Sandwich."


