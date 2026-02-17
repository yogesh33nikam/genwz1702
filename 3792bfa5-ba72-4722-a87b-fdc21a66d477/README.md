```markdown
# Python Multi-Agent Summarization System

## 1. Project Overview

This project implements a Python-based multi-agent system focused on concise text summarization. Its core purpose is to condense arbitrary input text into a compact form of **100 characters or fewer**, making it ideal for use cases like SMS, notifications, or UI elements with strict length constraints. The system is modular and can be integrated into larger workflows or orchestrations.

---

## 2. Architecture Overview

- **Agent-Oriented Design:** The system uses a hierarchical agent model with clear delegation of responsibilities.
- **Standalone and Orchestrated:** While the Summarization Agent can be run independently, it is also designed to be supervised or orchestrated in broader agent workflows.
- **Tool-Based Operations:** All core logic for text summarization is encapsulated in a reusable tool, ensuring separation of concerns and modularity.

---

## 3. Agents & Tools Description

### - Summarization Agent (Supervisor Agent)
- **Description:**  
  Acts as the main entry point for text processing. Responsible for managing the summarization workflow and delegating summarization tasks to its utility agent. Can operate standalone or under a workflow orchestrator.
- **Responsibilities:**  
  - Receives arbitrary text input.
  - Delegates summarization to the utility agent.
  - Ensures output is ≤100 characters and returns it to the user.

  #### - SummarizationAgent001 (Utility Agent)
  - **Description:**  
    A specialized utility agent dedicated to condensing or summarizing text inputs so that the result never exceeds 100 characters. Handles input validation, summarization, and truncation logic.
  - **Assigned Tool(s):**

    ##### - summarize_text_to_100_chars (Tool)
    - **Description (from tool builder):**  
      Condense or summarize the input text to ensure the output is less than or equal to 100 characters. The function applies a simple summarization by preserving the main idea (first and last sentence if possible), and if the result still exceeds 100 characters, it truncates the text to exactly 100 characters.
    - **Usage Logic:**  
      1. Validate that input_text is a string.  
      2. If input_text length is ≤100, return as-is.  
      3. Attempt to summarize by combining first and last sentences, or just the first sentence, or truncate as needed.  
      4. Always ensure the returned text is ≤100 characters.
    - **Inputs:**  
      - `input_text (str)`: Arbitrary user input text.
    - **Outputs:**  
      - `summarized_text (str)`: Condensed or truncated text, ≤100 characters.
    - **When to Use:**  
      Whenever there is a need to condense arbitrary input text to a compact form, not exceeding 100 characters.

---

## 4. Workflow Execution Flow

1. **User Input Stage:**  
   The user provides arbitrary text input to the system (typically via an orchestrator or API endpoint).
2. **Summarization Stage:**  
   - The Summarization Agent delegates the task to SummarizationAgent001.
   - SummarizationAgent001 validates the input and applies the `summarize_text_to_100_chars` tool.
   - If the summarized text exceeds 100 characters, it is truncated.
3. **Output Stage:**  
   The condensed or truncated text (≤100 characters) is returned to the user.
4. **Branching Logic:**  
   - If the summarized result is ≤100 characters, return as-is.
   - If it exceeds 100 characters, truncate to exactly 100 characters and return.

---

## 5. Folder Structure

```
project-root/
├── summarizationagent001.py           # SummarizationAgent001 utility agent implementation
├── summarization_agent.py             # Summarization Agent (supervisor/entrypoint) implementation
├── instructions.txt                   # Step-by-step workflow and agent operation instructions
├── summarize_text_to_100_chars_tool.py# Tool: summarize_text_to_100_chars (if separated)
├── requirements.txt                   # Python dependencies
├── README.md                          # (This file)
└── ...                                # (Other supporting files, configs, or virtual environment)
```

---

## 6. How to Run

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Environment Variables:**
   Ensure your `.env` file is present and properly configured with necessary API keys and endpoints.

3. **Start the Agent:**
   Run either the supervisor or utility agent as required.
   ```bash
   python summarization_agent.py
   ```
   or
   ```bash
   python summarizationagent001.py
   ```

4. **Send Input:**
   Use a REST client, cURL, or your orchestrator to POST text input to the agent's endpoint.

---

## 7. Notes / Constraints

- **No Additional Agents or Tools:**  
  Only the Summarization Agent (supervisor) and SummarizationAgent001 (utility) are present; do not add or infer others.

- **All Summarization Logic Self-Contained:**  
  Summarization and truncation are handled entirely by SummarizationAgent001 using the `summarize_text_to_100_chars` tool.

- **Input Validation:**  
  Input text must be a string; non-string input will raise an error.

- **Integration:**  
  The system can be run standalone or integrated into a broader orchestration workflow.

- **Output Guarantee:**  
  The system always guarantees output text of 100 characters or fewer, preserving as much essential information as possible.

---
```