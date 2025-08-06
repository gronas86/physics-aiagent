from collections import defaultdict
import dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain.agents import OpenAIFunctionsAgent, AgentExecutor
from physics_tools import (
    tool_calculate_work,
    tool_calculate_power,
    tool_calculate_force,
    tool_calculate_kinetic_energy
)

dotenv.load_dotenv()

memory_store = defaultdict(ChatMessageHistory)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.8,
    api_key=os.getenv("OPENAI_API_KEY")
)


def create_agent_executor():
    tools = [
        tool_calculate_work,
        tool_calculate_power,
        tool_calculate_force,
        tool_calculate_kinetic_energy
    ]
    agent = OpenAIFunctionsAgent.from_llm_and_tools(
        llm=llm,
        tools=tools,
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True
    )

    agent_with_history = RunnableWithMessageHistory(
        agent_executor,
        lambda session_id: memory_store[session_id],
        input_messages_key='input',
        history_messages_key='chat_history',
        verbose=True
    )
    return agent_with_history

agent_executor = create_agent_executor()
response = agent_executor.invoke(
    {"input": "Розрахуй силу автомобіля масою 3930 кг, що прискорюється з прискоренням 2,315 м/с²."},
    config={"configurable": {"session_id": "user_1"}}
)

print(response["output"])