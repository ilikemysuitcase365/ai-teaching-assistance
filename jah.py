import streamlit as st
import google.generativeai as g
from google.generativeai import types
client=g.configure(api_key="AIzaSyAfQFi3TK_-JbRXkr6OIuJQ6q33bosuWMk")
def generate_response(prompt, temperature=0.3):
  """Generate a response from Gemini API"""
  try:
      contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
      config_params = types.GenerativeContentConfig(temperature=temperature)
      response = client.models.generate_content(model="gemini-2.0-flash", contents=contents, config=config_params)
      return response.text
  except Exception as e:
    return f"Error: {str(e)}"
def setup_ui():
    st.title("Ai teaching assistance")
    st.write("Ask me anything!")
    user_input = st.text_input("enter your question here:")
    if user_input:
      st.write("your question:  {user_input")
      response = generate_response(user_input)
      st.write("AI response: {response}")
    else:
       st.write("please enter a question")
def main():
   setup_ui()
if __name__ == "__main__":
   main()