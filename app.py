from classifier import classify_intent
from router import route_and_respond
from logger import log_route

def main():

    print("AI Intent Router")
    print("Type 'exit' to quit")

    while True:

        message = input("\nUser: ")

        if message.lower() == "exit":
            break

        intent = classify_intent(message)

        # Confidence threshold (production improvement)
        if intent["confidence"] < 0.7:
            intent["intent"] = "unclear"

        response = route_and_respond(message, intent)

        print("\nIntent:", intent["intent"])
        print("Confidence:", intent["confidence"])
        print("\nResponse:\n", response)

        log_route(
            intent["intent"],
            intent["confidence"],
            message,
            response
        )


if __name__ == "__main__":
    main()