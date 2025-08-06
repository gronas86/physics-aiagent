from collections import defaultdict
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain.agents import OpenAIFunctionsAgent, AgentExecutor
from app.settings import settings
from app.physics_tools import (
    tool_calculate_work,
    tool_calculate_power,
    tool_calculate_force,
    tool_calculate_kinetic_energy
)

# Memory store for multiple sessions
memory_store = defaultdict(ChatMessageHistory)

# Initialize the LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.8,
    api_key=settings.openai_api_key
)


#
def create_agent_executor():
    # Create tools for the agent
    tools = [
        tool_calculate_work,
        tool_calculate_power,
        tool_calculate_force,
        tool_calculate_kinetic_energy
    ]
    # Create the OpenAI Functions Agent with the tools
    agent = OpenAIFunctionsAgent.from_llm_and_tools(
        llm=llm,
        tools=tools,
    )
    # Create the AgentExecutor with the agent and tools
    agentai_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True
    )
    # Create a RunnableWithMessageHistory to maintain chat history
    agent_with_history = RunnableWithMessageHistory(
        agentai_executor,
        lambda session_id: memory_store[session_id],
        input_messages_key='input',
        history_messages_key='chat_history',
        verbose=True
    )
    return agent_with_history

if __name__ == "__main__":
    # Example usage for testing the agent executor
    agent_executor = create_agent_executor()
    response = agent_executor.invoke(
    {
        "input": "Розрахуй силу автомобіля масою 3930 кг, "
              "що прискорюється з прискоренням 2,315 м/с²."
    },
        config={"configurable": {"session_id": "user_1"}}
    )
    print(response["output"])