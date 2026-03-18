from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory

load_dotenv()

model = ChatGroq(model="llama-3.1-8b-instant")

store = {}

def get_session_history(session_id : str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Answer all questions to the best of your ability."),
        MessagesPlaceholder(variable_name="messages"),
        ("human", "{input}")
    ]
)

chain = prompt | model
config = {"configurable": {"session_id": "firstSession"}}
with_message_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    history_messages_key="messages",
    input_messages_key="input"
)

if __name__ == '__main__':
    while True:
        user_input = input(">")
        if user_input.lower() in ["exit", "quit"]: break

        for r in with_message_history.stream(
                {"input": user_input},
            config=config,
        ):
            print(r.content, end="", flush=True)


