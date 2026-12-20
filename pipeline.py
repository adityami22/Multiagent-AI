
import time

from agents import build_reader_agent, build_search_agent, writter_chain, critic_chain
from rich import print


def run_research_pipeline(topic: str) -> dict:
    state = {}

    pipeline_start = time.time()

    # search agent working
    print("\n" + " =" * 50)
    print("step 1 - search agent is working ...")
    print("=" * 50)

    start_time = time.time()

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_results"] = search_result["messages"][-1].content
    print("\n search result", state["search_results"])

    print("\nSearch execution time:",
          round(time.time() - start_time, 2), "seconds")

    # reader agent
    print("\n" + " =" * 50)
    print("step 2 - reader agent is working ...")
    print("=" * 50)

    start_time = time.time()

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            ("user",
             f"Based on the following search results about '{topic}', "
             f"pick the most relevant URL and scrape it for deeper content.\n\n"
             f"Search Results:\n{state['search_results'][:800]}")
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content
    print("\nscraped content: \n", state["scraped_content"])

    print("\nReader execution time:",
          round(time.time() - start_time, 2), "seconds")

    # writer agent
    print("\n" + " =" * 50)
    print("step 3 - Writer is drafting the report ...")
    print("=" * 50)

    start_time = time.time()

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writter_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n Final Report\n", state["report"])

    print("\nWriter execution time:",
          round(time.time() - start_time, 2), "seconds")

    # critic agent
    print("\n" + " =" * 50)
    print("step 4 - critic is reviewing the report ")
    print("=" * 50)

    start_time = time.time()

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    print("\n critic report\n", state["feedback"])

    print("\nCritic execution time:",
          round(time.time() - start_time, 2), "seconds")

    # total pipeline execution time
    print("\n" + "=" * 50)
    print("TOTAL PIPELINE EXECUTION TIME")
    print("=" * 50)

    print("Total time:",
          round(time.time() - pipeline_start, 2), "seconds")

    return state


if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)
