import config
from google import genai
from google.genai import types
#Initialize API Key
client=genai.Client(api_key=config.API_KEY)
def generate_response(prompt, temperature=0.8 ):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        #config_params
        config_params=types.GenerateContentConfig(temperature=temperature)
        #response
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            config=config_params,
            contents=contents
        )
        return response.text
    except Exception as e:
        return f"Awwww Snap error {str (e)}"
def main():
    print("---------------------AI WRITING---------------------")
    prompt=input("Enter your essay topic for analysis and work: ")
    tone=input("Enter how you want your essay to sound like('eg.Perssuasive, formal, informal'): ")
    stance=input("Enter if you want to stay for, against, neutral on the topic: ")
    max_length=input("How long you want your essay to be: ")
    master_prompt=f"Write an essay for the user based on the requested text content which is: {prompt} with the style and positioning: {tone} desired by the user and also the limitation: {max_length} of the essay with a {stance} stance"
    #response
    answer=generate_response(master_prompt)
    print("_"*50)
    print("Chatbot: ", answer)
    print("_"*50)
if __name__=="__main__":
    main()

    
