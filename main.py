from openai import OpenAI
from bs4 import BeautifulSoup
import requests
from IPython.display import Markdown, display
import sys
from rich.console import Console

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def fetch_website_contents(url):
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")
    title = soup.title.string if soup.title else "No title found"
    if soup.body:
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        text = ""
    return (title + "\n\n" + text)[:2_000]

client = OpenAI(base_url="http://localhost:11434/v1",api_key="random text")

system_prompts="""
You are a snarky assistant that analyzes the contents of a website,
and provides a  detailed, humorous summary, ignoring text that might be navigation related.
Respond in markdown. Do not wrap the markdown in a code block - respond just with the markdown.
Keep the formatting of markdown aesthetic and catchy and spaced out and comfortable. If needed give flowcharts and depictions for in-depth explanations.
Avoid markdown tag in markdown.
"""

user_prompts="""
Here are the contents of a website.
Provide a summary of this website.
If it includes news or announcements, then summarize these too.
"""


def make_messages(data):
    return [
        {"role":"system","content":system_prompts},
        {"role":"user","content":f"{user_prompts} \n \n {data}"}
    ]

console = Console()

def main():
    if len(sys.argv) < 2:
        console.print("[red]Usage: uv run main.py <URL>[/red]")
        return;

    website=sys.argv[1]

    with console.status(f"[bold green]Analyzing {website}...", spinner="dots"):
        try:
            data = fetch_website_contents(website)
            messages = make_messages(data)
            response = client.chat.completions.create(model="qwen2.5:1.5b",messages=messages)
            summary = response.choices[0].message.content
            with open("Summary.md",'w',encoding="utf-8") as f:
                f.write(f"# Summary for {website} \n\n")
                f.write(summary)
        except Exception as e:
            console.print(f"[red]An error occurred: {e}[/red]")
    console.print(f"[bold blue]Done![/bold blue] Summary saved to [italic]Summary.md[/italic]!!")

main();
