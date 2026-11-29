
from src.agent import run_agent
from src.memory import TravelMemory


def main():

    memory = TravelMemory()
    history = []

    print("=" * 50)
    print("AlmaTrip AI - Travel Route Optimization Agent")
    print("=" * 50)

    print("Destination: Almaty")
    print("Type 'exit' to close the application.")

    while True:

        request = input("\nYou: ").strip()

        if request.lower() == "exit":
            print("Thank you for using AlmaTrip AI!")
            break

        if not request:
            print("Please enter your request.")
            continue

        context = "\n".join(history[-6:])

        full_request = (
            "Previous conversation:\n"
            + context
            + "\nCurrent request:\n"
            + request
        )

        memory.update(status="running")

        try:
            answer, logs = run_agent(full_request)

            print("\nAlmaTrip AI:", answer)

            history.append("User: " + request)
            history.append("Assistant: " + (answer or ""))

            failed = answer in (
                "Model request failed.",
                "Execution limit reached."
            )

            memory.update(
                status="failed" if failed else "finished",
                last_answer=answer,
                tool_logs=logs
            )

            print("\nTools used:")

            for log in logs:
                print(log.get("tool", log.get("error")))

        except Exception:
            memory.update(status="failed")
            print("Unable to complete the request.")


if __name__ == "__main__":
    main()
