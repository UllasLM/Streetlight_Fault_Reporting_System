# LightWatch — Agentic Streetlight Fault Reporting System (Streamlit)

A beginner-friendly Python + Streamlit + SQLite project. Citizens submit streetlight complaints; a small agent workflow analyses the description, assigns priority, routes it to a team, and recommends an action. A dashboard lets the maintenance user update report status.

## What makes it agentic?
The `FaultCoordinator` in `agents.py` orchestrates three focused agents:
1. **Triage Agent** — reads the complaint and classifies issue + priority.
2. **Routing Agent** — selects a department and recommended action.
3. **Response Agent** — creates an acknowledgement for the citizen.

This is a transparent, rule-based agentic prototype. It does not call a paid AI service or train a machine-learning model. You can explain it as an AI-inspired multi-agent workflow in your demo. Real-world deployment would need human review, security, and integration with the city's maintenance system.

## Features
- Submit a fault report with name, location and description.
- Automatic category and priority detection.
- Automatic department routing and recommended action.
- SQLite database stores reports.
- Dashboard shows total, open, in-progress and resolved counts.
- Maintenance user can update status.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- VS Code (recommended)

## Run on Windows (VS Code)

1. Extract the ZIP file.
2. Open the extracted `Streetlight_Fault_Reporting_Streamlit` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:
   ```powershell
   py -m venv venv
   ```
5. Activate it in PowerShell:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, run this once in that terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```
   If using Command Prompt instead:
   ```bat
   venv\Scripts\activate
   ```
6. Install the required package:
   ```powershell
   python -m pip install -r requirements.txt
   ```
7. Start the application:
   ```powershell
   python -m streamlit run app.py
   ```
8. Streamlit should open your browser automatically. If not, visit:
   `http://localhost:8501`
9. To stop the server, click the terminal and press `Ctrl + C`.

The SQLite database file `streetlight.db` is created automatically the first time the app runs. Keep it in the project folder.

## Test the agent workflow
Submit these sample descriptions and compare the results:

| Description | Expected priority | Expected route |
|---|---|---|
| The streetlight is not working and the road is dark | High | Streetlight Maintenance Team |
| The lamp keeps flickering at night | Medium | Electrical Maintenance Team |
| There are sparks and an exposed wire near the pole | Critical | Emergency Electrical Team |
| The light cover is dirty | Normal | Ward Maintenance Team |

The rules are in `agents.py`. You can add or adjust keywords there.

## Project structure
```text
Streetlight_Fault_Reporting_Streamlit/
├── app.py              # Streamlit user interface and application flow
├── agents.py           # Triage, routing, response and coordinator agents
├── database.py         # SQLite database operations
├── requirements.txt    # Python dependency
├── README.md           # Setup and run guide
├── streetlight.db      # Created automatically on first run
└── static/             # Reserved for optional static assets
```

## Agile demonstration in your PPT
You can demonstrate Agile without adding complexity to the application. Present the work as a 2-week sample project with four short sprints:

- **Sprint 1 — Planning & UI:** define user stories, scope, wireframe and project setup.
- **Sprint 2 — Core reporting:** build the complaint form, Streamlit pages and SQLite storage.
- **Sprint 3 — Agent workflow:** implement triage, priority, routing and acknowledgement agents.
- **Sprint 4 — Dashboard & testing:** build report tracking, test sample complaints, fix issues and prepare demo.

Suggested user stories:
- As a citizen, I want to submit a streetlight complaint so that the fault is recorded.
- As a maintenance officer, I want to see priority and assigned team so that urgent faults can be handled first.
- As a maintenance officer, I want to update the complaint status so that progress is visible.

For your PPT, include: problem statement, objectives, proposed solution, architecture, agent workflow, Agile sprint plan, screenshots, test cases, limitations and future scope.

## Important limitations
- Priority is estimated from keywords; it can make mistakes.
- There is no login or role-based access in this classroom prototype.
- It does not send real SMS/email notifications or connect to municipal systems.
- Critical reports are labelled and routed in the prototype; no real emergency dispatch happens.
- Do not enter private personal information. For a real deployment, add authentication, validation, audit logs, privacy controls and human approval.
