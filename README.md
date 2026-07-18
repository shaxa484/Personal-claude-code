# Personal Claude Code (WIP)

A lightweight, Python-based replica of *Claude Code*. This project is an experimental AI coding assistant that uses Large Language Models (LLMs) to understand codebases and autonomously perform actions via tool calling.

> **Note:** This project is currently a Work in Progress (WIP) and is under active development. 

## ⚡ Current Capabilities
The assistant currently supports three core agentic tools that allow it to interact with your local environment:
* **`READ`:** Can read and analyze local files and directory structures.
* **`WRITE`:** Can autonomously create, edit, and save files or folders.
* **`BASH`:** Can execute terminal commands (e.g., running tests, listing directories, or installing dependencies).

##  Installation & Setup

```bash
# Clone the repository
git clone https://github.com/shaxa484/Personal-claude-code.git
cd Personal-claude-code

# Install dependencies (using uv)
uv sync

# Set up your API key
export OPENROUTER_API_KEY="your_api_key_here"

# Give the permission
chmod +x your_program.sh

# Run the script
./your_program.sh
```

## 🗺️ Roadmap (Upcoming Features)
I am actively working on expanding the assistant's capabilities. Upcoming features include:
- [ ] **Web Search / Browsing Ability:** Giving the agent the ability to search the web for up-to-date documentation and debugging solutions.
- [ ] **Custom "Skills" System:** A modular architecture where users can add their own Python scripts as "skills" that the AI can trigger.
- [ ] **Context Management:** Better handling of large codebases by chunking and summarizing files before reading.
- [ ] **UI / Visuals:** Adding TUI and demonstrations once the API routing is fully optimized.
```
