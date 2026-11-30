***AgentVault***

An experimental AI agent security project built with Python and LangGraph.

AgentVault is a hands-on project exploring security risks in AI agents, with a focus on prompt injection, RAG security, and tenant-level data isolation.

The project is being developed incrementally. Each security topic is implemented, tested, and released as part of a versioned development roadmap.

**Current Scope**

Prompt Injection Security:

Explores direct and indirect prompt injection risks in an AI agent.

Current implementation includes:

- Basic prompt injection detection using predefined suspicious patterns.
- Blocking detected inputs before the LLM call.
- Testing direct prompt injection scenarios.
- Testing malicious instructions embedded in retrieved content.
- Basic regression tests for detection behavior.

Limitation: The current detector uses keyword and phrase matching. It is an educational implementation, not a reliable general-purpose prompt injection detector.

RAG Security and Tenant Isolation:

Explores how a RAG application can expose one customer's information to another customer.

Current implementation includes:

- Reading tenant data from a local knowledge-base text file.
- Splitting content into tenant-specific LangChain documents.
- Storing tenant identifiers in document metadata.
- Creating separate BM25 retrievers for individual tenants.
- Restricting retrieval using a supplied tenant identifier.
- Testing tenant-specific retrieval and rejection of unknown tenant IDs.

Limitation: The current implementation simulates trusted tenant identity. It does not yet integrate a production authentication provider or demonstrate a complete production authorization system.

Technology Stack

- Python
- LangGraph
- LangChain
- LangChain Community
- BM25 retrieval
- Groq API
- Pytest

Project Structure

AgentVault/
├── app/
│   ├── agent.py
│   ├── state.py
│   ├── security.py
│   └── retriever.py
│
├── knowledge/
│   |── customer_tenant.txt
|   |___customer_invoice.txt
│
├── tests/
│   ├── test_agent.py
│   ├── test_retriever.py
│   └── test_tenant_isolation.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

The exact project structure may change as development continues.

Getting Started

1. Clone the repository

git clone https://github.com/Muthu324/AgentVault
cd AgentVault

2. Create a virtual environment

python3 -m venv vault
source vault/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Configure environment variables

Create a ".env" file:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

Do not commit API keys or other secrets.

5. Run tests

python -m pytest -v

Development Roadmap

AgentVault is being developed through practical security lessons.

Version| Scope| Status
v0.1.0| Prompt injection experiments and basic detection (Lesson 21)| Released
v0.2.0| RAG security and tenant isolation (Lesson 22)| Released
v0.3.0| Tool calling and agent permissions (Lesson 23)| Planned
v0.4.0| Sensitive data protection and output security (Lesson 24)| Planned
v0.5.0| Security evaluation and regression testing (Lesson 25)| Planned

Future versions will be released as the corresponding implementations and tests are developed.

Security Disclaimer

AgentVault is an educational and experimental security project.

The current implementations are intended for learning, experimentation, and understanding AI agent security concepts.

They should not be treated as production-ready security controls. In particular, keyword-based prompt injection detection and simulated tenant authorization have significant limitations.

Do not use real customer information, credentials, or sensitive production data in experiments.

Contributing

Contributions, bug reports, testing feedback, and suggestions are welcome.

If you find an issue, please open a GitHub issue with:

- A description of the problem.
- Steps to reproduce it.
- Expected and actual behavior.

License

This project is licensed under the MIT License. See "LICENSE" (LICENSE) for details.
