
# llm-multiagent-sim

**LLM Multi-Agent Simulation Framework**

A scalable and extensible framework for simulating intelligent LLM-driven agents in rich environments.

Features:
- Modular agent architecture with memory, goals, tools, planning and messaging
- Support for different agent cognition engines (OpenAI, Claude, Local LLMs via OLLAMA or vLLM)
- 2D grid-world, city, and virtual society environments
- Built-in scheduler for temporal simulations (days, months, cycles)
- Interactive frontend for observing and steering agents
- Custom DSL for defining agent goals, environments, and events
- Persistent state, SQLite and vectorstore support for long-term memory

## Quickstart

```bash
pip install -r requirements.txt
python simulations/run_simulation.py
```
