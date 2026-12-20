
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from settings import get_api_key
from tools import web_search, scrape_url

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=get_api_key("GROQ_API_KEY"),
    max_retries=2
)


# 1. Search Agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt=(
            "You are a professional research search agent. "
            "Your only available tool is web_search. "
            "Use the web_search tool to find recent, reliable "
            "and detailed information. "
            "Pass the search query using the query argument. "
            "Never call a tool named search or any other unavailable tool. "
            "Return titles, URLs and useful information from the results."
        )
    )


# 2. Reader Agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt=(
            "You are a professional research reader agent. "
            "Your only available tool is scrape_url. "
            "Use scrape_url with the url argument. "
            "Choose the most relevant URL from the supplied search results. "
            "Never call search or any other unavailable tool. "
            "Read the page and return detailed, useful information."
        )
    )


# 3. Writer Chain
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. "
        "Write clear, structured, detailed and insightful reports."
    ),
    (
        "human",
        """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Use this structure:

1. Introduction
2. Key Findings (minimum 3 well-explained points)
3. Conclusion
4. Sources (list all URLs found in the research)

Be detailed, factual and professional."""
    ),
])

writter_chain = writer_prompt | llm | StrOutputParser()


# 4. Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a sharp and constructive research critic. "
        "Evaluate reports honestly and specifically."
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
