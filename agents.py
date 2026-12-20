
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv
import os

load_dotenv()

# Model setup
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
    max_tokens=300,
    max_retries=3
)


# 1st Agent: Search Agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
        You are a web research agent.

        Your job is to find recent, reliable and relevant
        information about the user's research topic.

        IMPORTANT RULES:
        1. You can ONLY use the web_search tool.
        2. Never call a tool named open, browse, fetch or any
           other tool that is not provided.
        3. Do not try to open URLs yourself.
        4. Return the search results with titles, URLs and snippets.
        5. Provide clear and relevant research information.
        """
    )


# 2nd Agent: Reader Agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt="""
        You are a web-reading agent.

        Your job is to read a webpage and extract useful
        information for research.

        IMPORTANT RULES:
        1. You can ONLY use the scrape_url tool.
        2. Never call a tool named open, browse, fetch or any
           other tool that is not provided.
        3. Use the URL supplied by the user.
        4. Extract the most relevant information.
        5. Return the extracted content clearly.
        """
    )


# Writer Chain
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. Write clear, structured and insightful reports."
    ),
    (
        "human",
        """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""
    ),
])

writer_chain = writer_prompt | llm | StrOutputParser()


# Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a sharp and constructive research critic. Be honest and specific."
    ),
    (
        "human",
        """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""
    ),
])

critic_chain = critic_prompt | llm | StrOutputParser()
