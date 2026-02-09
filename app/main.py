from dotenv import load_dotenv
load_dotenv()
from app.agents.research_agent import run_research_agent


def main():

    print("🔎 Research Agent Ready\n")

    while True:

        topic = input("Research topic: ")

        if topic == "exit":
            break

        report = run_research_agent(topic)

        print("\n📄 Research Summary:\n")
        print(report)
        print("\n")


if __name__ == "__main__":
    main()
