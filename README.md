# Physics Calculator Agent with Frontend and Backend

## physics_calculator_agent

**physics_calculator_agent** is an AI-powered physics calculator that combines a FastAPI backend with an interactive Streamlit frontend. It uses OpenAI's language model (via API) to understand natural language physics questions and computes answers using built-in physics formulas (tools). The app is fully containerized (Docker) and loads configuration from a `.env` file for easy setup and deployment.

---

## Project Overview

This project provides a physics chat agent that can solve physics problems described in plain language. Users interact through a Streamlit web UI, asking questions (e.g., _"Calculate the force of a 3930 kg car accelerating at 2.315 m/s²"_). The question is sent to a FastAPI backend which uses an OpenAI-powered agent to compute the answer using appropriate physics formulas. The result is then displayed back in the UI, allowing for a conversational Q&A experience. The architecture consists of two services (backend and frontend), orchestrated via Docker Compose for seamless deployment.

---

## Features

- **Interactive Streamlit UI**: A user-friendly web interface for chatting with the physics calculator. The interface supports chat history and formatted responses for a clear conversational experience.

- **OpenAI-Powered Agent**: Integration with OpenAI's GPT-based model to interpret questions and formulate answers in natural language. The agent uses LangChain to incorporate function calling: when a physics calculation is needed, it calls custom tools (functions) that perform the math.

- **Integrated Physics Tools**: Several physics calculations are implemented as tools – for example, computing kinetic energy, force, power, and work from given inputs. These tools are invoked by the AI agent as needed to ensure accurate numeric results.

- **FastAPI Backend**: A lightweight API service (Python) that exposes a `/query` endpoint. It receives questions from the UI, runs the OpenAI agent (with the physics tools), and returns the answer. This separation allows the heavy LLM computations to be done server-side.

- **Dockerized Services**: Both the frontend and backend are containerized with separate Dockerfiles. A Docker Compose configuration is provided to easily build and run the multi-container app. The compose file defines two services: `app` (FastAPI backend) and `ui` (Streamlit frontend), with the backend on port `8000` and the UI on port `8503`.

- **`.env` Configuration**: Uses a `.env` file to manage configuration and secrets. For example, your OpenAI API key is loaded from this file at runtime. The Pydantic settings in the backend automatically load environment variables (using `python-dotenv`), and Docker Compose passes these into the container, keeping sensitive info out of code.

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/gronas86/physics-aiagent.git
cd physics_calculator_agent
```

### 2. Configure Environment Variables

Create a `.env` file in the project root (or use the provided `.env.example` if available). At minimum, set your OpenAI API key:

```ini
OPENAI_API_KEY=sk-YourOpenAIKeyHere
FASTAPI_HOST='localhost' # or 'app' if using Docker
FASTAPI_PORT=8000
STREAMLIT_PORT=8503
```

You can also adjust other settings (like `FASTAPI_PORT` or `STREAMLIT_PORT`) in this file if needed. The application will load these variables on startup.

### 3. Build and Run with Docker Compose

Ensure you have Docker and Docker Compose installed. Then run:

```bash
docker-compose build
docker compose up 
```

This command builds the Docker images for the backend and UI, and then starts both containers. The FastAPI backend will listen on `http://0.0.0.0:8000`  and the Streamlit UI will be available at `http://0.0.0.0:8503
`.

---

## Using the Application

In the Streamlit interface, you can enter a physics question in plain language. The question will be sent to the backend (to the `/query` API) and the AI agent will respond with the answer, which appears in the chat window.

---

## Stopping the Services

```bash
Ctrl + C
docker compose down
```

---

## Local Development (Without Docker)

#### Before running locally, you must also check the `FASTAPI_HOST` variable in the `.env` file to ensure it is set to `localhost`!!.

### Backend (FastAPI)
You need to run it manually from the directory where the files are located.
```bash
cd app
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend (Streamlit)

In a separate terminal:

```bash
cd ui
pip install -r requirements.txt
streamlit run app.py --server.port 8503
```

---

## Environment Variables

Defined in `.env`:

- `OPENAI_API_KEY` (required)
- `FASTAPI_HOST` (default: `localhost`)
- `FASTAPI_PORT` (default: `8000`)
- `STREAMLIT_PORT` (default: `8503`)


---

## File Structure

```
app/
├── main.py
├── openai_agent.py
├── physics_tools.py
├── settings.py
├── requirements.txt
├── Dockerfile.backend

ui/
├── app.py
├── requirements.txt
├── Dockerfile.ui

docker-compose.yml
.env
README.md
LICENSE
```

---

## License

This project is released under an open-source license (to be specified by the project owner). See the LICENSE file for details.