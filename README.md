# Agentic Software Engineering System

**Project:** Agentic Software Engineering System  
**Primary Use Case:** Scalable URL Shortener  
**Programming Language:** Python 3.13.1  
**Agent Orchestration:** LangGraph  
**Backend:** FastAPI  
**Testing:** Pytest  
**Project Status:** Working Assessment Prototype

---

# 1. Project Overview

The Agentic Software Engineering System is a prototype designed to transform natural-language software requirements into structured, reviewable engineering outcomes.

The system demonstrates how specialized agents can support software engineering activities across the Software Development Lifecycle (SDLC).

The prototype demonstrates three scenarios:

1. **Greenfield Development:** Analyze a new software requirement, propose architecture, decompose engineering tasks, generate engineering artifacts, validate the application and request human approval.
2. **Brownfield Development:** Inspect an existing application, identify its current implementation, analyze impacted modules and document risks before proposing modifications.
3. **Ambiguous Requirements:** Identify missing information, document assumptions, request clarification and prevent implementation from proceeding without sufficient approval.

The main objectives are:

- Requirement understanding.
- Functional and non-functional requirement identification.
- Architecture design.
- Engineering task decomposition.
- Dependency identification.
- Multi-step workflow orchestration.
- Engineering artifact generation.
- Existing codebase analysis.
- Automated application testing.
- Validation and reporting.
- Human-in-the-loop approval.
- Controlled execution.

**Important:** This is an assessment prototype. It demonstrates selected agentic engineering capabilities and is not a fully autonomous production software development platform.

# 2. Assessment Business Use Case

## Mandatory Greenfield Requirement

"Build a scalable URL shortener service with APIs, persistence, and analytics."

The system analyzes this requirement and produces engineering deliverables.

| Engineering area | Expected output |
|---|---|
| Requirements | Functional and non-functional requirements |
| Architecture | Component architecture and data flow |
| Planning | Engineering tasks and dependencies |
| API design | REST API contract |
| Backend | FastAPI URL Shortener application |
| Analytics | URL click tracking |
| Testing | Automated API tests |
| Validation | Test execution results |
| Documentation | Technical design and implementation plan |
| Reporting | Final engineering execution summary |

## URL Shortener Functional Requirements

1. Accept an original URL.
2. Generate a unique short code.
3. Return a short URL.
4. Redirect users to the original URL.
5. Track URL click counts.
6. Provide click analytics.
7. Support optional URL expiration.
8. Reject invalid expiration values.
9. Handle unknown short codes.
10. Provide an application health-check API.

# 3. Technology Stack

## 3.1 Currently Implemented Technologies

| Component | Technology | Responsibility |
|---|---|---|
| Programming language | Python 3.13.1 | Core implementation |
| Agent orchestration | LangGraph | Greenfield workflow orchestration |
| Workflow state | Python TypedDict | Shared workflow information |
| Backend framework | FastAPI | URL Shortener REST APIs |
| Data validation | Pydantic | Request validation |
| Automated testing | Pytest | Test execution |
| API testing | HTTPX / FastAPI TestClient | API validation |
| Human approval | LangGraph interrupt | Approval and workflow resumption |
| Artifact generation | Python JSON and file handling | Engineering deliverables |
| Development environment | PyCharm | Application development |
| Version control | Git | Source management |

## 3.2 Proposed Future Technologies

| Component | Technology | Intended purpose |
|---|---|---|
| Local LLM | Ollama | Local model inference |
| Language model | Llama 3.1 8B | Requirement interpretation and reasoning |
| Database | PostgreSQL | Persistent URL storage |
| Cache | Redis | Frequently accessed URL caching |
| Code quality | Ruff | Static code analysis |
| Observability | OpenTelemetry | Distributed tracing and monitoring |
| Containerization | Docker | Application packaging |
| Deployment | Kubernetes | Scalable deployment |

**Implementation status:**

- The current requirement and analysis agents use Python-based rule logic.
- Ollama is installed locally but is not integrated into the working workflow.
- PostgreSQL is not connected to the application.
- Redis caching is not implemented.
- The current URL Shortener uses Python in-memory dictionaries.
- Ruff, Docker and Kubernetes are future enhancements, not completed implementation components.

# 4. High-Level Architecture

The prototype uses specialized agents and a LangGraph workflow to coordinate the greenfield engineering process.

## 4.1 Greenfield Workflow Architecture

```text
                 USER REQUIREMENT
                        |
                        v
              REQUIREMENT AGENT
                        |
                        v
              ARCHITECTURE AGENT
                        |
                        v
                PLANNING AGENT
                        |
                        v
              EXECUTION AGENT
                        |
                        v
              ENGINEERING ARTIFACTS
                        |
                        v
              VALIDATION AGENT
                        |
                        v
                VALIDATION RESULT
                   /         \
                PASS          FAIL
                 |              |
                 v              v
             HUMAN REVIEW    WORKFLOW BLOCKED
                 |
                 v
           HUMAN APPROVAL
                 |
                 v
          FINAL ENGINEERING
               SUMMARY
```

## 4.2 Additional Scenario Agents

Brownfield and ambiguous requirement analysis are currently implemented as separate Python entry points.

```text
             EXISTING CODEBASE
                    |
                    v
             BROWNFIELD AGENT
                    |
                    v
           CODEBASE INSPECTION
                    |
                    v
            IMPACT ANALYSIS
                    |
                    v
           BROWNFIELD REPORT


           INCOMPLETE REQUIREMENT
                    |
                    v
            AMBIGUITY AGENT
                    |
                    v
          MISSING REQUIREMENTS
                    |
                    v
          ASSUMPTIONS AND RISKS
                    |
                    v
             HUMAN REVIEW
                    |
             +------+------+
             |             |
           APPROVE         NO
             |             |
             v             v
        FURTHER DESIGN    BLOCKED
```

**Architecture note:** The greenfield workflow is orchestrated through LangGraph. Brownfield and ambiguity scenarios currently execute independently and are not integrated as nodes into the same LangGraph workflow.

# 5. Specialized Agent Responsibilities

## 5.1 Requirement Agent

File: `agents/requirement_agent.py`

Responsibilities:

- Analyze the supplied software requirement.
- Identify functional requirements.
- Identify non-functional requirements.
- Identify assumptions.
- Identify ambiguities.
- Suggest relevant technical components.

Output:

- Normalized requirement information.
- Functional requirements.
- Non-functional requirements.
- Assumptions.
- Ambiguities.
- Suggested technology components.

## 5.2 Architecture Agent

File: `agents/architecture_agent.py`

Responsibilities:

- Identify application components.
- Propose REST API architecture.
- Define application data flow.
- Identify database and caching requirements.
- Recommend scalability considerations.

Output:

- Architecture component information.
- API endpoint definitions.
- Data flow.
- Scalability recommendations.

## 5.3 Planning Agent

File: `agents/planning_agent.py`

Responsibilities:

- Decompose the requirement into engineering tasks.
- Identify task dependencies.
- Define execution order.
- Identify independent tasks.

Example task breakdown:

| Task ID | Task | Dependency |
|---|---|---|
| TASK-01 | Create FastAPI application | None |
| TASK-02 | Define URL database model | TASK-01 |
| TASK-03 | Implement URL creation and redirect APIs | TASK-02 |
| TASK-04 | Implement analytics API | TASK-03 |
| TASK-05 | Define API contract | TASK-01 |
| TASK-06 | Generate tests | TASK-03, TASK-04, TASK-05 |
| TASK-07 | Prepare technical documentation | TASK-01 |
| TASK-08 | Execute validation | TASK-06, TASK-07 |

The current planning agent identifies dependencies and recommends parallel execution of independent tasks. Actual parallel execution of these tasks is not yet implemented.

## 5.4 Execution Agent

File: `agents/execution_agent.py`

Responsibilities:

- Generate engineering documentation.
- Generate API contract information.
- Generate implementation plans.
- Generate test plans.
- Save engineering artifacts.

Current generated artifacts:

- `api_contract.json`
- `implementation_plan.json`
- `test_plan.json`
- `technical_design.md`

The URL Shortener application source code is maintained separately under `generated/url_shortener/app/`. The current execution agent does not autonomously generate or modify this application source code.

## 5.5 Validation Agent

File: `agents/validation_agent.py`

Responsibilities:

- Execute automated tests.
- Capture test output.
- Record process exit status.
- Identify validation failures.
- Generate a JSON validation report.

Output:

`artifacts/validation_results.json`

## 5.6 Brownfield Agent

File: `agents/brownfield_agent.py`

Responsibilities:

- Inspect an existing application.
- Identify application entry points.
- Detect implemented APIs.
- Identify the current storage approach.
- Check for existing authentication.
- Identify impacted modules.
- Document security and compatibility risks.

Output:

`artifacts/brownfield_impact_report.json`

## 5.7 Ambiguity Agent

File: `agents/ambiguity_agent.py`

Responsibilities:

- Analyze incomplete requirements.
- Identify missing business and technical information.
- Generate clarification questions.
- Document assumptions.
- Request human approval.
- Block further implementation when clarification is required.

Output:

`artifacts/ambiguity_analysis.json`

# 6. LangGraph Orchestration

The greenfield workflow uses LangGraph to coordinate the agents.

## 6.1 Workflow Nodes

| Node | Responsibility |
|---|---|
| Requirements | Requirement analysis |
| Architecture | Architecture design |
| Planning | Task decomposition |
| Execution | Engineering artifact generation |
| Validation | Automated test execution |
| Human Review | Request approval |
| Blocked | Stop workflow when validation fails |
| Summary | Generate final engineering summary |

## 6.2 Workflow Execution

1. Receive the software requirement.
2. Analyze and normalize the requirement.
3. Generate architecture information.
4. Decompose the requirement into engineering tasks.
5. Generate engineering artifacts.
6. Execute automated validation.
7. Check validation results.
8. Request human approval when validation passes.
9. Resume the workflow based on human input.
10. Generate the final engineering summary.

## 6.3 Human Approval

The workflow uses LangGraph interrupt and resume functionality.

Human approval is required after successful validation.

If validation fails, the workflow follows the blocked path instead of proceeding to approval.

The current implementation demonstrates human approval and controlled workflow progression. Automatic code correction and recovery loops are future enhancements.

# 7. Greenfield Scenario — New Application Development

## 7.1 Business Requirement

"Build a scalable URL shortener service with APIs, persistence, and analytics."

## 7.2 Implementation

The greenfield workflow:

1. Analyzes the requirement.
2. Identifies functional and non-functional requirements.
3. Proposes application architecture.
4. Decomposes work into engineering tasks.
5. Generates the API contract.
6. Generates the implementation plan.
7. Generates the test plan.
8. Generates technical design documentation.
9. Executes automated tests against the URL Shortener application.
10. Requests human approval.
11. Produces the final execution summary.

## 7.3 Implemented REST APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Application health check |
| POST | `/api/v1/urls` | Create a short URL |
| GET | `/{code}` | Redirect to the original URL |
| GET | `/api/v1/urls/{code}/analytics` | Retrieve click analytics |

## 7.4 Example URL Creation Request

```http
POST /api/v1/urls
Content-Type: application/json
```

```json
{
    "original_url": "https://example.com/products",
    "expiration_days": 30
}
```

## 7.5 Example Response

```json
{
    "short_code": "abc12345",
    "short_url": "http://localhost:8000/abc12345",
    "original_url": "https://example.com/products",
    "status": "created"
}
```

The actual short code is generated dynamically.

## 7.6 URL Redirect

```http
GET /abc12345
```

The application redirects the user to the original URL.

## 7.7 Analytics API

```http
GET /api/v1/urls/abc12345/analytics
```

Example response:

```json
{
    "short_code": "abc12345",
    "total_clicks": 5
}
```

The click count represents the number of successful redirects recorded by the current running application process.

## 7.8 URL Expiration

The application supports optional expiration in days.

The permitted expiration range is 1 to 365 days.

Invalid expiration values are rejected with an HTTP 400 response.

Expired short URLs return HTTP 410.

## 7.9 Greenfield Execution Command

```bash
python main.py
```

The workflow generates the engineering artifacts, executes validation and requests human approval.

Enter:

```text
yes
```

to approve the generated outputs after successful validation.

# 8. Brownfield Scenario — Existing Application Analysis

## 8.1 Business Requirement

"Add API-key authentication to the URL creation and analytics APIs. Keep the public URL redirect API accessible without authentication."

## 8.2 Objective

Demonstrate how an engineering agent analyzes an existing application before proposing modifications.

The objective is to understand the existing implementation and identify the potential impact of a requested change.

## 8.3 Brownfield Agent Activities

1. Inspect the existing URL Shortener application.
2. Identify the FastAPI application entry point.
3. Detect existing URL creation, redirect and analytics APIs.
4. Identify the current storage implementation.
5. Check whether API-key authentication already exists.
6. Inspect the existing test file.
7. Inspect API contract and technical design artifacts.
8. Identify impacted modules.
9. Document security risks.
10. Document backward-compatibility considerations.
11. Generate a structured impact analysis report.

## 8.4 Detected Existing Features

The current brownfield analysis detects:

| Feature | Detection result |
|---|---|
| FastAPI application | Present |
| URL creation API | Present |
| Redirect API | Present |
| Analytics API | Present |
| In-memory storage | Present |
| API-key authentication | Not present |

## 8.5 Impacted Modules

| Module | Proposed impact |
|---|---|
| `generated/url_shortener/app/main.py` | Add API-key validation to URL creation and analytics APIs |
| `tests/test_url_shortener.py` | Add valid, missing and invalid API-key tests |
| `artifacts/api_contract.json` | Document API-key authentication |
| `artifacts/technical_design.md` | Document authentication architecture and security risks |

## 8.6 Identified Risks

- API keys must not be hard-coded.
- API keys must not be exposed in application logs.
- Existing clients must be informed about authentication changes.
- Public redirect functionality must remain accessible.
- Authentication changes must be covered by regression tests.

## 8.7 Brownfield Execution

```bash
python run_brownfield.py
```

## 8.8 Generated Output

```text
artifacts/brownfield_impact_report.json
```

The report contains:

- Existing application inspection.
- Detected application features.
- Impacted modules.
- Unchanged behavior.
- Risks.
- Implementation status.

**Current status:** Brownfield analysis completed successfully.

**Important limitation:** The current brownfield agent performs codebase inspection and impact analysis only. It does not implement API-key authentication or modify existing application code.

# 9. Ambiguous Requirement Scenario

## 9.1 Business Requirement

"Build a payment notification service that sends notifications to customers."

## 9.2 Objective

Demonstrate how an agent identifies incomplete requirements and prevents uncontrolled implementation.

The agent should not invent important business requirements when clarification is needed.

## 9.3 Identified Ambiguities

| Area | Clarification required |
|---|---|
| Notification channel | Email, SMS, push notification or multiple channels? |
| Payment events | Successful, failed, pending or refunded payments? |
| Retry policy | How many retries and at what intervals? |
| Delivery guarantee | Is at-least-once delivery sufficient, or is duplicate prevention required? |
| Scale | What is the expected notification volume and peak requests per second? |
| Security | What customer information can be included and what authentication is required? |

## 9.4 Documented Assumptions

1. The service will expose REST APIs.
2. Payment events will be received from an existing payment system.
3. Customer contact details will be obtained from an authorized source.
4. Failed notification attempts will be logged.

## 9.5 Execution

```bash
python run_ambiguous.py
```

The agent:

1. Analyzes the supplied requirement.
2. Identifies missing information.
3. Generates clarification questions.
4. Records assumptions.
5. Requests human approval.
6. Updates the implementation status based on the response.

Enter:

```text
no
```

to demonstrate that the system blocks implementation pending clarification.

## 9.6 Expected Output

```text
Human review required.

Approve these assumptions for further design? (yes/no): no

Implementation blocked. Clarification is required.

Final status: blocked_pending_clarification
```

Generated report:

```text
artifacts/ambiguity_analysis.json
```

**Current status:** Ambiguity detection and human approval demonstration completed successfully.

# 10. Proposed Target Database Design

The following database design represents the proposed architecture for a future persistent implementation.

It is not connected to the current running URL Shortener application.

## 10.1 URLs Table

| Column | Type | Description |
|---|---|---|
| id | BIGINT | Primary key |
| original_url | TEXT | Original URL |
| short_code | VARCHAR | Unique short code |
| created_at | TIMESTAMP | Creation time |
| expires_at | TIMESTAMP | Expiration time |
| is_active | BOOLEAN | URL status |

## 10.2 Click Events Table

| Column | Type | Description |
|---|---|---|
| id | BIGINT | Primary key |
| short_code | VARCHAR | Short URL identifier |
| clicked_at | TIMESTAMP | Click time |
| user_agent | TEXT | Client information |
| referrer | TEXT | Referring source |

## 10.3 Persistence and Caching Limitations

The current application uses:

```python
urls = {}
analytics = {}
```

These Python dictionaries store URL information and click counts in application memory.

Consequences:

- Data is lost when the application restarts.
- Multiple application instances do not share storage.
- Persistent database operations are not available.
- Redis caching is not implemented.
- The current implementation is not suitable for production-scale distributed deployment.

## 10.4 Proposed Enhancements

- PostgreSQL for persistent URL records.
- Redis for frequently accessed URL mappings.
- Database indexes for efficient URL lookups.
- Persistent click-event storage.
- Cache invalidation and database fallback.
- Database migrations and connection management.

**The PostgreSQL and Redis components are architectural proposals only. They must not be represented as implemented features.**

# 11. Validation and Quality Engineering

Validation is an important stage of the greenfield workflow.

The validation agent invokes Pytest using the Python interpreter running the project.

## 11.1 Test Execution Command

```bash
python -m pytest tests -v
```

## 11.2 Actual Test Results

The current URL Shortener application has successfully passed six automated tests.

| Test case | Description | Result |
|---|---|---|
| Health API | Verify application health endpoint | PASSED |
| URL creation | Verify short URL creation | PASSED |
| URL redirect | Verify redirection to original URL | PASSED |
| Analytics | Verify click count retrieval | PASSED |
| Unknown short code | Verify HTTP 404 handling | PASSED |
| Invalid expiration | Verify invalid expiration handling | PASSED |

### Test Summary

```text
Total tests: 6
Passed: 6
Failed: 0

Execution result: SUCCESS
```

## 11.3 Validation Report

The validation agent generates:

```text
artifacts/validation_results.json
```

The report includes:

- Validation status.
- Process exit code.
- Complete test output.
- Identified issues.

## 11.4 Current Validation Scope

Implemented:

- Automated API tests.
- Positive test scenarios.
- Negative test scenarios.
- HTTP response validation.
- Test execution reporting.
- Workflow validation gate.

Not yet implemented:

- Ruff static analysis.
- Security scanning.
- PostgreSQL integration testing.
- Redis integration testing.
- Performance and load testing.
- Automated defect correction.
- Full regression testing across multiple services.

# 12. Controlled Autonomy and Human Approval

The prototype demonstrates controlled execution using LangGraph.

## 12.1 Autonomous Activities Currently Demonstrated

- Requirement analysis.
- Architecture proposal.
- Task decomposition.
- Engineering artifact generation.
- Automated test execution.
- Validation reporting.
- Brownfield impact analysis.
- Ambiguity identification.

## 12.2 Human Approval

Human approval is requested after successful greenfield validation.

The system also requests approval of assumptions in the ambiguous scenario.

The system blocks further progress when validation fails or when assumptions are not approved.

## 12.3 Future Approval Controls

Additional controls can be introduced for:

- Database migrations.
- External integrations.
- Security-sensitive changes.
- Production deployments.
- Infrastructure changes.
- Operations affecting production systems.

The prototype does not deploy to production or modify production infrastructure.

# 13. Error Handling and Recovery

The current validation agent captures test failures and records them in the validation report.

The LangGraph workflow routes failed validation to a blocked state.

Future enhancements can introduce a controlled recovery process:

1. Capture the failure.
2. Identify the failing test.
3. Inspect the relevant source code.
4. Identify the probable root cause.
5. Propose a correction.
6. Request approval where appropriate.
7. Re-run the affected tests.
8. Execute regression tests.
9. Record the final outcome.

Automatic code repair, recovery agents and retry loops are not implemented in the current prototype.

# 14. Actual Project Directory Structure

```text
scb/
│
├── agents/
│   ├── __init__.py
│   ├── requirement_agent.py
│   ├── architecture_agent.py
│   ├── planning_agent.py
│   ├── execution_agent.py
│   ├── validation_agent.py
│   ├── brownfield_agent.py
│   └── ambiguity_agent.py
│
├── artifacts/
│   ├── api_contract.json
│   ├── implementation_plan.json
│   ├── test_plan.json
│   ├── technical_design.md
│   ├── validation_results.json
│   ├── brownfield_impact_report.json
│   └── ambiguity_analysis.json
│
├── generated/
│   └── url_shortener/
│       └── app/
│           ├── __init__.py
│           └── main.py
│
├── orchestrator/
│   ├── __init__.py
│   └── workflow.py
│
├── tests/
│   ├── __init__.py
│   └── test_url_shortener.py
│
├── validation/
│   └── __init__.py
│
├── state.py
├── main.py
├── run_brownfield.py
├── run_ambiguous.py
├── test_requirement_agent.py
├── test_architecture_planning.py
├── test_execution_agent.py
├── test_validation_agent.py
└── README.md
```

Additional files such as `.venv`, `.pytest_cache` and Python cache directories are not shown.

# 15. Environment Setup

## 15.1 Prerequisites

- Windows 10 or Windows 11.
- Python 3.13.1.
- Git Bash.
- PyCharm or another Python IDE.
- Git.

## 15.2 Create the Virtual Environment

From the project root:

```bash
python -m venv .venv
```

## 15.3 Activate the Virtual Environment

For Git Bash:

```bash
source .venv/Scripts/activate
```

## 15.4 Install Required Dependencies

```bash
python -m pip install fastapi uvicorn pytest httpx langgraph pydantic
```

## 15.5 Verify the Environment

```bash
python --version
```

Expected:

```text
Python 3.13.1
```

Verify the main dependencies:

```bash
python -c "import fastapi, pytest, httpx, langgraph; print('Dependencies OK')"
```

Expected:

```text
Dependencies OK
```

# 16. Running the Application

The project supports independent execution of its three assessment scenarios.

## 16.1 Greenfield Workflow

```bash
python main.py
```

Expected workflow stages:

```text
AGENTIC ENGINEERING WORKFLOW

HUMAN REVIEW REQUIRED

Validation passed.
Generated files are ready for review.

Approve generated outputs? (yes/no):
```

Enter `yes` to approve.

Expected final summary fields:

```text
validation_passed: True
validation_exit_code: 0
validation_issues: []
human_approved: True
final_status: approved
```

## 16.2 Brownfield Scenario

```bash
python run_brownfield.py
```

Expected:

- Existing application inspection.
- Detected features.
- Impacted modules.
- Security risks.
- Brownfield report generation.

Output:

```text
artifacts/brownfield_impact_report.json
```

## 16.3 Ambiguous Requirement Scenario

```bash
python run_ambiguous.py
```

Enter:

```text
no
```

Expected:

```text
Implementation blocked. Clarification is required.

Final status: blocked_pending_clarification
```

Output:

```text
artifacts/ambiguity_analysis.json
```

# 17. Running the URL Shortener API Independently

The generated FastAPI application can also be started independently.

Run:

```bash
python -m uvicorn generated.url_shortener.app.main:app --reload
```

Expected local application address:

```text
http://127.0.0.1:8000
```

Open the FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

Use the Swagger UI to execute the available endpoints.

The application currently runs with in-memory storage. Restarting the application resets its URL records and click counts.

# 18. Observability and Execution Monitoring

The current prototype records validation output and workflow execution results.

The generated validation report includes test execution output and process status.

Future observability enhancements can include:

| Metric | Purpose |
|---|---|
| Agent execution time | Identify slow agents |
| Workflow duration | Measure end-to-end execution |
| Task completion rate | Measure workflow progress |
| Test pass percentage | Measure validation success |
| Validation failures | Identify engineering defects |
| Retry count | Monitor recovery behavior |
| LLM response time | Monitor model performance when integrated |
| Token usage | Track LLM consumption when integrated |
| Agent errors | Identify execution failures |

Potential integrations:

- Python structured logging.
- OpenTelemetry.
- Prometheus.
- Grafana.
- Dynatrace.
- Datadog.

These integrations are future enhancements and are not part of the current running prototype.

# 19. Security and Risk Management

Security considerations identified during the assessment include:

- API-key authentication for protected endpoints.
- Secure secret management.
- Avoiding hard-coded credentials.
- Avoiding secret exposure in logs.
- URL input validation.
- Protection against malicious URL redirection.
- API rate limiting.
- Database access restrictions.
- Safe handling of customer information.
- Human approval for sensitive changes.
- Isolation of generated code execution.

The current application does not yet implement API-key authentication.

The brownfield scenario identifies this as a proposed change and documents the impacted modules and security considerations.

# 20. Current Implementation Status

The following table distinguishes completed work from proposed enhancements.

| Capability | Status |
|---|---|
| Requirement analysis | Implemented |
| Functional requirement identification | Implemented |
| Non-functional requirement identification | Implemented |
| Architecture proposal | Implemented |
| Task decomposition | Implemented |
| Task dependency definition | Implemented |
| LangGraph workflow | Implemented |
| Engineering artifact generation | Implemented |
| FastAPI URL Shortener | Implemented |
| URL creation | Implemented |
| URL redirection | Implemented |
| Click analytics | Implemented |
| URL expiration validation | Implemented |
| Automated API tests | Implemented |
| Validation report | Implemented |
| Human approval | Implemented |
| Brownfield codebase inspection | Implemented |
| Brownfield impact report | Implemented |
| Ambiguity identification | Implemented |
| Assumption documentation | Implemented |
| Clarification-based blocking | Implemented |
| PostgreSQL persistence | Not implemented |
| Redis caching | Not implemented |
| Ollama workflow integration | Not implemented |
| LLM-based reasoning | Not implemented |
| Actual parallel task execution | Not implemented |
| Autonomous code modification | Not implemented |
| API-key authentication | Not implemented |
| Automated recovery agent | Not implemented |
| Production deployment | Not implemented |
| Performance/load testing | Not implemented |

# 21. Future Enhancements

The following enhancements can extend the prototype into a more complete agentic engineering platform.

## 21.1 LLM Integration

Integrate Ollama and Llama 3.1 to support advanced requirement understanding, code reasoning and generation.

## 21.2 Persistent Storage

Integrate PostgreSQL for durable URL mappings and analytics data.

## 21.3 Caching

Integrate Redis for frequently accessed short URL lookups.

## 21.4 Advanced Brownfield Analysis

Introduce repository analysis, dependency analysis, API dependency mapping and automated change-impact detection.

## 21.5 Code Generation

Introduce controlled source-code generation, reviewable patches and human approval before applying modifications.

## 21.6 Advanced Testing

Introduce:

- Integration testing.
- Contract testing.
- Security testing.
- Performance testing.
- Regression testing.

## 21.7 Observability

Integrate OpenTelemetry, Prometheus and Grafana for agent-level and workflow-level monitoring.

## 21.8 Deployment

Introduce Docker and Kubernetes deployment after application persistence, security and operational requirements are implemented.

# 22. Assessment Deliverables

The prototype demonstrates the following assessment capabilities:

| Assessment requirement | Demonstration |
|---|---|
| Understand requirements | Requirement Agent |
| Decompose engineering work | Planning Agent |
| Propose architecture | Architecture Agent |
| Orchestrate multi-step execution | LangGraph |
| Generate reviewable engineering outputs | Execution Agent |
| Validate engineering outputs | Validation Agent |
| Analyze an existing codebase | Brownfield Agent |
| Identify impacted modules | Brownfield impact report |
| Handle ambiguous requirements | Ambiguity Agent |
| Document assumptions | Ambiguity analysis report |
| Request human approval | LangGraph interrupt and ambiguity approval |
| Report execution outcomes | Final engineering summary and JSON artifacts |

# 23. Project Success Criteria

The current prototype successfully demonstrates:

1. Acceptance of natural-language software requirements.
2. Structured requirement analysis.
3. Architecture proposal.
4. Engineering task decomposition.
5. Multi-step LangGraph orchestration.
6. Generation of reviewable engineering artifacts.
7. A working FastAPI URL Shortener prototype.
8. Automated API test execution.
9. Validation result reporting.
10. Human approval after successful validation.
11. Existing codebase inspection.
12. Impacted-module identification.
13. Ambiguous requirement detection.
14. Assumption documentation.
15. Controlled blocking when clarification is required.

The current prototype has passed six automated URL Shortener tests.

# 24. Conclusion

The Agentic Software Engineering System demonstrates a structured approach to applying agent-based automation across software engineering activities.

It covers greenfield development, brownfield analysis and ambiguous requirement handling.

The greenfield workflow demonstrates requirement analysis, architecture proposal, task planning, engineering artifact generation, automated validation and human approval.

The brownfield scenario demonstrates existing application inspection and change-impact analysis.

The ambiguous scenario demonstrates clarification questions, assumption documentation and controlled blocking.

The prototype establishes a foundation for further enhancements, including LLM integration, PostgreSQL persistence, Redis caching, advanced code generation, parallel task execution, observability and production deployment.

**Final Project Status:** Working assessment prototype with three demonstrated scenarios and six passing automated tests.

---

**Project:** Agentic Software Engineering System  
**Primary Use Case:** Scalable URL Shortener  
**Language:** Python 3.13.1  
**Orchestration:** LangGraph  
**Backend:** FastAPI  
**Testing:** Pytest  
**Validation:** 6 Passed, 0 Failed  
**Scenarios:** Greenfield, Brownfield and Ambiguous Requirements