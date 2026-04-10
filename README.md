<div align="center">
  
  <h1>🤖 Snarky Web Summarizer</h1>
  <p><i>Turn boring web pages into hilarious, snarky markdown summaries using local AI!</i></p>

  <p>
    <a href="https://github.com/astral-sh/uv"><img src="https://img.shields.io/badge/uv-Fast_Python-purple?style=flat-square" alt="uv Package Manager" /></a>
    <a href="https://ollama.com/"><img src="https://img.shields.io/badge/Ollama-Local_AI-black?style=flat-square&logo=ollama" alt="Ollama Local AI" /></a>
    <img src="https://img.shields.io/badge/Model-qwen2.5:1.5b-blue?style=flat-square" alt="Qwen Model" />
  </p>

  <br />

  <img src="https://github.com/user-attachments/assets/44e25a5d-415a-465a-81e2-99aee639ce6a" alt="Project Screenshot" width="800" style="border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);" />

  <br /><br />

<div align="center">
  <video src="https://github.com/user-attachments/assets/c693bf3f-4dfe-4d53-b111-a691ee750f1a" width="1000" controls muted poster="https://github.com/user-attachments/assets/44e25a5d-415a-465a-81e2-99aee639ce6a">
    Your browser does not support the video tag.
  </video>
</div>


</div>

<hr />

<h2>✨ Features</h2>
<ul>
  <li><strong>100% Local & Free:</strong> Uses <a href="https://ollama.com/">Ollama</a> to run the AI model locally. Zero API costs, zero data privacy concerns.</li>
  <li><strong>Blazing Fast Setup:</strong> Managed by <a href="https://github.com/astral-sh/uv">uv</a>, the insanely fast Python package installer and resolver.</li>
  <li><strong>Snarky Personality:</strong> Generates highly readable, aesthetically spaced, and humorous markdown summaries of any URL.</li>
  <li><strong>Clean Terminal UI:</strong> Beautiful progress spinners and status messages powered by <code>rich</code>.</li>
  <li><strong>Clutter-Free Scraping:</strong> Automatically strips out `<script>`, `<style>`, `<nav>`, and image tags to feed the LLM pure context.</li>
</ul>

<hr />

<h2>🛠️ Prerequisites</h2>
<p>Before you begin, ensure you have the following installed on your machine:</p>
<ol>
  <li><strong>Ollama:</strong> Download and install it from <a href="https://ollama.com/download">ollama.com</a>.</li>
  <li><strong>uv:</strong> Install astral's fast package manager. <br>
    <code>curl -LsSf https://astral.sh/uv/install.sh | sh</code> (Mac/Linux) or <br>
    <code>powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"</code> (Windows)
  </li>
  <li><strong>Python 3.8+</strong></li>
</ol>

<hr />

<h2>🚀 Installation & Setup</h2>

<h3>1. Pull the Local AI Model</h3>
<p>Start Ollama and download the required model (we are using <code>qwen2.5:1.5b</code> for fast, lightweight inference):</p>
<pre><code>ollama run qwen2.5:1.5b</code></pre>
<p><i>Note: Leave the Ollama server running in the background (usually running by default after installation on <code>http://localhost:11434</code>).</i></p>

<h3>2. Clone the Repository</h3>
<pre><code>git clone https://github.com/Devansh501/local-llm-summariser.git
cd local-llm-summariser</code></pre>

<h3>3. Install Dependencies</h3>
<p>Use <code>uv</code> to instantly create a virtual environment and install the required packages:</p>
<pre><code>uv venv
# On Windows use: .venv\Scripts\activate
source .venv/bin/activate 

uv pip install openai beautifulsoup4 requests ipython rich</code></pre>

<hr />

<h2>💻 Usage</h2>
<p>Run the script and pass the URL of the website you want to summarize as an argument:</p>

<pre><code>uv run main.py https://example.com/some-long-article</code></pre>

<p><strong>What happens next?</strong></p>
<ol>
  <li>The <code>rich</code> console will display a sleek loading spinner.</li>
  <li>The script fetches and cleans the HTML.</li>
  <li>Ollama processes the text and generates a snarky markdown response.</li>
  <li>A file named <code>Summary.md</code> is generated in your project root!</li>
</ol>

<hr />

<h2>🤝 Contributing</h2>
<p>Pull requests are welcome! If you have ideas to make the prompt even snarkier or improve the scraping logic, feel free to open an issue or submit a PR.</p>

<div align="center">
  <p>Built with ☕, Python, and Local AI.</p>
</div>
