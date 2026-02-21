from hf import generate_response
import time

def  temperature_prompt():
    print("Advanced prompt engineering temperature with instructions")

    print("temperature exploration ")
    base=input("Enter a creative prompt: ").strip()
    for t,label in [(0.1,"low-Deterministic"),(0.5,"medium-balanced"),(0.9,"high-creative")]:
        print(f"===={label}====")
        print(generate_response(base,temperature=t,max_tokens=512))
        time.sleep(1)

    print("instruction based prompt")
    topic=input("choose a topic (eg.: climate change, space exploration): ").strip()
    prompt=[
        f"Summarize  key facts about {topic} in 3-4 sentences"
        f"Explain {topic} as i am 10 years old child"
        f"write a pro/con list about {topic}"
        f"create a fiuctional news headline from 2050 about {topic}"
    ]

    for i,p in enumerate(prompt,1):
        print("instruction: ",i)
        print(p)
        print(generate_response(p,temperature=0.7,max_tokens=512))
        time.sleep(1)

    print("your own instruction prompt")
    custom=input("Enter your own instruction based prompt").strip()
    try:
        temp=float(input("provide temperature between 0.1 to 1.0"))
        if not (0.1<=temp<=1.0):
            raise ValueError
    except ValueError:
        print("Invalid input, using 0.7")
        temp=0.7

        print("your prompt at temperature", temp)
        print(generate_response(custom,temperature=temp,max_tokens=512))

if __name__=="__main__":
    temperature_prompt()