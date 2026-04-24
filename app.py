from llm_service import generate_story

print("🏛️ AI Historical Story Generator")

while True:

    event = input("\nEnter historical event/period (or 'exit'): ")
    if event.lower() == "exit":
        break

    characters = input("Enter characters (optional): ")
    tone = input("Enter tone (dramatic/emotional/documentary): ")

    story = generate_story(event, characters, tone)

    print("\n📖 Story:\n")
    print(story)