import os
import openai
import streamlit as st
from dotenv import load_dotenv

#Load environment variable
load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")
#title icon
st.set_page_config(page_title="AI Powered: Debate Bpt",page_icon="🤖")

#Title and description
st.title("🧠AI Debate Bot🧠")
st.write("Enter a topic below, Our AI bots will argue it! let me know your POV who Won!!🥇")


#Generate Argument
def generate_argument(role, topic, previous_response):
    prompt = f""" You are skilled debater on the {'PRO' if role=='pro' else 'CON'} side of the topic: '{topic}'.
    {'Your opponent said: ' + previous_response  if previous_response else ''}
    Reply with a strong, persuasive and respecful argument( max 1 sentence.)"""
    
    #provide the response
    response= openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content.strip()

def generate_debate(topic, rounds):
    prev =None
    for i in range(rounds):
        st.markdown(f"Round {i+1}")
        pro = generate_argument("pro",topic,prev)
        st.markdown(f"PRO: {pro}")
        prev = pro
        
        #con
        con = generate_argument("con",topic,prev)
        st.markdown(f"CON: {con}")
        prev = con

def main():
    #get user input
    topic = st.text_input("Debate Topic","Gen AI is important topic for student.")
    rounds = st.slider("Number of Debate Rounds you want to have",1,5,2)#startrange,endrange,defaultrange
    
    if st.button("Start Debate") and topic:
        generate_debate(topic,rounds)
        
if __name__=='__main__':
    main()