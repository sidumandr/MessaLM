MessaLM is a minimalist conversational AI application built using LangChain and Groq (Llama 3.1). It features a robust session-based messaging history, allowing the model to maintain context and remember previous interactions within a single session.

## Key Features

- **Session Management:** Utilizes `session_id` to segregate and manage different chat threads.
- **Dynamic Memory:** Implements `InMemoryChatMessageHistory` to store and retrieve dialogue context during runtime.
- **Streaming Support:** Real-time token streaming for a more responsive and natural user experience.
- **High Performance:** Powered by the Groq Llama 3.1 8B model for low-latency inference.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/sidumandr/MessaLM.git
   cd MessaLM
   
2. Create and activate a virtual environment:
    ```bash
   python3 -m venv .venv
    source .venv/bin/activate  # macOS/Linux
    .venv\Scripts\activate     # Windows

3. Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    Create a .env file in the root directory and add your Groq API key:

4. Create a .env file in the root directory and add your Groq and Langchain API key:   
    ```plaintext
    GROQ_API_KEY=yourApi
    LANGCHAIN_API_KEY=yourApi

## Usage

Run the application via terminal:

    python main.py

* Type your message and press Enter to chat.

* Type exit or quit to terminate the session.

## Project Structure
    main.py: Core logic containing the LangChain LCEL chain and history management.

    .env: Environment file for sensitive API credentials (excluded from Git).

    requirements.txt: List of Python dependencies.

## Technical Requirements
* Python 3.9+
* langchain
* langchain-groq
* python-dotenv