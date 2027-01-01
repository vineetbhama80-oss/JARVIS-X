from groq import Groq
from core.config import GROQ_API_KEY, MODEL_NAME
from core.memory import conversation, add_message


client = Groq(api_key=GROQ_API_KEY)


def calculate_confidence(text):
    length_score = min(len(text) / 300, 1.0)

    punctuation_bonus = 0.1 if "." in text else 0
    structure_bonus = 0.1 if "\n" in text else 0

    return min(
        length_score + punctuation_bonus + structure_bonus,
        1.0
    )


def ask_ai(prompt, state=None):

    try:

        print("\n==============================")
        print("AI REQUEST")
        print("==============================")
        print("Prompt:", prompt)
        print("Model:", MODEL_NAME)

        if state:
            state.set_thinking(True)
            state.set_confidence(0.0)

        add_message("user", prompt)

        stream = client.chat.completions.create(
            model=MODEL_NAME,
            messages=conversation,
            temperature=0.7,
            stream=True
        )

        reply_chunks = []

        for chunk in stream:

            if not chunk.choices:
                continue

            content = chunk.choices[0].delta.content

            if content:
                print(content, end="", flush=True)
                reply_chunks.append(content)

        print()

        reply = "".join(reply_chunks).strip()

        if not reply:
            raise Exception("Groq returned an empty response.")

        add_message("assistant", reply)

        if state:
            state.set_thinking(False)

            confidence = calculate_confidence(reply)
            state.set_confidence(confidence)

        print("==============================")
        print("AI RESPONSE SUCCESS")
        print("==============================")

        return reply

    except Exception as e:

        print("\n")
        print("==============================")
        print("!!! GROQ ERROR !!!")
        print("==============================")
        print(type(e).__name__)
        print(str(e))
        print("==============================")
        print()

        if state:
            state.set_thinking(False)
            state.set_confidence(0.0)

        return "Sorry Sir, I couldn't process that request."