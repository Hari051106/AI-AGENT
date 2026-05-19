from datetime import datetime

try:
    from langchain_community.tools import DuckDuckGoSearchRun
except ImportError:
    from langchain_community.tools.ddg_search import DuckDuckGoSearchRun

try:
    from langchain_community.tools import Tool
except ImportError:
    from langchain_core.tools import Tool

def save_to_txt(content: str):
    with open("output.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()}\n")
        f.write(content)
        f.write("\n\n")

    return "Saved successfully"

save_file = Tool.from_function(
    func=save_to_txt,
    name="save_to_txt",
    description="Saves the given data to a text file with a timestamp. The filename can be specified, but defaults to 'output.txt'."
)
search_tool = DuckDuckGoSearchRun()

