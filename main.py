from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print("Hello Advanced RAG")
    # print(app.invoke(input={"question": "agent memory?"})) # not web search
    print(app.invoke(input={"question": "How to make pizza?"}))  # web search
