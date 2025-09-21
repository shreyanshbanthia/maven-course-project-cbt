# CBT Deep Research Treatment Planning System

## Overview

A sophisticated multi-agent system for generating evidence-based Cognitive Behavioral Therapy (CBT) treatment plans. The system uses 5 specialized AI agents with deep research capabilities to transform case narratives into comprehensive, research-backed treatment plans.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                          CBT Deep Research Treatment Planning System                │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                              │
                                              ▼
                                    ┌─────────────────┐
                                    │  Case Narrative │
                                    │   (Text Input)  │
                                    └─────────────────┘
                                              │
                                              ▼
                            ┌─────────────────────────────────────┐
                            │      SimplifiedCBTPlanner          │
                            │         (Orchestrator)             │
                            └─────────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────────────┐
          │                         Sequential Agent Processing                          │
          └───────────────────────────────────────────────────────────────────────────────┘
                                              │
                  ┌───────────────────────────┼───────────────────────────┐
                  │                           │                           │
                  ▼                           ▼                           ▼
        ┌─────────────────┐        ┌─────────────────┐        ┌─────────────────┐
        │   Agent 1-2:    │        │   Agent 3:      │        │   Agent 4-5:    │
        │ Data Extraction │        │ Protocol        │        │ Intervention &  │
        │ & Case Analysis │        │ Research        │        │ Synthesis       │
        └─────────────────┘        └─────────────────┘        └─────────────────┘
                  │                           │                           │
                  └───────────────────────────┼───────────────────────────┘
                                              │
                                              ▼
                                ┌─────────────────────────────┐
                                │    Comprehensive            │
                                │   Treatment Plan            │
                                │     (Text Output)           │
                                └─────────────────────────────┘
```

## Detailed Agent Flow

```
INPUT: Case Narrative
│
│ "Patient is a 23-year-old college student presenting with severe social anxiety..."
│
▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                               AGENT PIPELINE                                       │
└─────────────────────────────────────────────────────────────────────────────────────┘
│
├─► AGENT 1: Clinical Data Extractor
│   ├─ Model: gpt-5-2025-08-07
│   ├─ Tools: WebSearchTool()
│   ├─ Research: DSM-5 criteria, diagnostic standards
│   └─ Output: Structured clinical analysis (text)
│                              │
│                              ▼
├─► AGENT 2: Case Analyst  
│   ├─ Model: o4-mini-deep-research-2025-06-26
│   ├─ Tools: WebSearchTool()
│   ├─ Research: Treatment guidelines, evidence-based practices
│   └─ Output: Case analysis with treatment targets (text)
│                              │
│                              ▼
├─► AGENT 3: Protocol Researcher
│   ├─ Model: o4-mini-deep-research-2025-06-26
│   ├─ Tools: WebSearchTool()
│   ├─ Research: CBT protocols, meta-analyses, effectiveness data
│   └─ Output: Evidence-based protocol recommendations (text)
│                              │
│                              ▼
├─► AGENT 4: Intervention Designer
│   ├─ Model: o4-mini-deep-research-2025-06-26
│   ├─ Tools: WebSearchTool()
│   ├─ Research: Specific techniques, implementation guides
│   └─ Output: Detailed intervention specifications (text)
│                              │
│                              ▼
└─► AGENT 5: Treatment Synthesizer
    ├─ Model: gpt-5-2025-08-07
    ├─ Tools: WebSearchTool()
    ├─ Research: Treatment integration, session planning
    └─ Output: Comprehensive treatment plan (text)
                              │
                              ▼
                    ┌─────────────────────────────┐
                    │     FINAL OUTPUT            │
                    │  Comprehensive Treatment    │
                    │  Plan with Evidence Base    │
                    └─────────────────────────────┘
```

## Web Research Integration

```
                    ┌─────────────────────────────────────────────────────────────┐
                    │                    Web Research Layer                       │
                    └─────────────────────────────────────────────────────────────┘
                                                    │
                                                    ▼
                            ┌───────────────────────────────────────┐
                            │          WebSearchTool()              │
                            │    (Available to All Agents)         │
                            └───────────────────────────────────────┘
                                                    │
                    ┌───────────────────────────────┼───────────────────────────────┐
                    │                               │                               │
                    ▼                               ▼                               ▼
        ┌─────────────────────┐        ┌─────────────────────┐        ┌─────────────────────┐
        │   Research Sources  │        │   Clinical Guidelines│        │   Latest Studies    │
        │                     │        │                     │        │                     │
        │ • PubMed/MEDLINE   │        │ • NICE Guidelines   │        │ • Meta-analyses     │
        │ • Clinical Journals │        │ • APA Standards     │        │ • RCTs              │
        │ • Treatment Manuals │        │ • DSM-5 Updates    │        │ • Systematic Reviews│
        └─────────────────────┘        └─────────────────────┘        └─────────────────────┘
                    │                               │                               │
                    └───────────────────────────────┼───────────────────────────────┘
                                                    │
                                                    ▼
                                        ┌─────────────────────┐
                                        │ Evidence Integration │
                                        │   into Agent        │
                                        │    Responses        │
                                        └─────────────────────┘
```

## Data Flow Sequence

```
┌─────────┐    ┌─────────────┐    ┌──────────────┐    ┌──────────────┐    ┌────────────┐
│ User    │    │ Notebook    │    │ CBT Planner  │    │ Agent Queue  │    │ Web Search │
│         │    │ Interface   │    │ Orchestrator │    │              │    │ Tools      │
└────┬────┘    └──────┬──────┘    └───────┬──────┘    └───────┬──────┘    └─────┬──────┘
     │                │                   │                   │                 │
     │ 1. process_case(narrative)         │                   │                 │
     ├──────────────► │                   │                   │                 │
     │                │                   │                   │                 │
     │                │ 2. create SimplifiedCBTPlanner()      │                 │
     │                ├─────────────────► │                   │                 │
     │                │                   │                   │                 │
     │                │                   │ 3. run_agent_analysis() x5          │
     │                │                   ├─────────────────► │                 │
     │                │                   │                   │                 │
     │                │                   │                   │ 4. WebSearch    │
     │                │                   │                   ├───────────────► │
     │                │                   │                   │                 │
     │                │                   │                   │ 5. Search Results
     │                │                   │                   │ ◄───────────────┤
     │                │                   │                   │                 │
     │                │                   │ 6. Agent Response │                 │
     │                │                   │ ◄─────────────────┤                 │
     │                │                   │                   │                 │
     │                │ 7. Final Treatment Plan               │                 │
     │                │ ◄─────────────────┤                   │                 │
     │                │                   │                   │                 │
     │ 8. Treatment Plan Text             │                   │                 │
     │ ◄──────────────┤                   │                   │                 │
     │                │                   │                   │                 │
```

## Agent Specialization

### 1. Clinical Data Extractor
**Purpose**: Extract and analyze clinical information from case narratives
- **Model**: gpt-5-2025-08-07 (advanced reasoning for complex extraction)
- **Research Focus**: DSM-5 criteria, diagnostic standards, symptom validation
- **Output**: Comprehensive clinical analysis with research verification

### 2. Case Analyst
**Purpose**: Identify treatment targets and analyze case complexity
- **Model**: o4-mini-deep-research (enhanced research capabilities)
- **Research Focus**: Treatment guidelines, evidence-based prioritization
- **Output**: Treatment targets, risk assessment, sequencing recommendations

### 3. Protocol Researcher
**Purpose**: Find best-practice CBT protocols for identified conditions
- **Model**: o4-mini-deep-research-2025-06-26 (advanced research capabilities)
- **Research Focus**: Gold-standard protocols, effectiveness data, meta-analyses
- **Output**: Protocol recommendations with evidence base

### 4. Intervention Designer
**Purpose**: Design specific CBT techniques and implementation guides
- **Model**: o4-mini-deep-research (enhanced research capabilities)
- **Research Focus**: Specific techniques, implementation research, innovation
- **Output**: Detailed intervention specifications with evidence

### 5. Treatment Synthesizer
**Purpose**: Integrate all research into comprehensive treatment plan
- **Model**: gpt-5-2025-08-07 (advanced reasoning for comprehensive synthesis)
- **Research Focus**: Treatment integration, session planning, best practices
- **Output**: Complete evidence-based treatment plan

## Technical Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                              Databricks Environment                                │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────────────────────┐  │
│  │   Python 3.12   │    │   OpenAI SDK    │    │      Agents SDK              │  │
│  │                 │    │   (≥ 1.88)      │    │      (≥ 0.0.19)              │  │
│  └─────────────────┘    └─────────────────┘    └─────────────────────────────────┘  │
│                                                                                     │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────────────────────┐  │
│  │   Pydantic      │    │   Async I/O     │    │      Web Search Tools         │  │
│  │   (≥ 2.10.0)    │    │                 │    │                               │  │
│  └─────────────────┘    └─────────────────┘    └─────────────────────────────────┘  │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                              External APIs                                         │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────────────────────┐  │
│  │   OpenAI API    │    │   Web Search    │    │      Research Databases        │  │
│  │                 │    │   Services      │    │                               │  │
│  │ • GPT-5-2025    │    │                 │    │ • PubMed                      │  │
│  │ • o4-mini-deep  │    │ • Real-time     │    │ • Clinical Guidelines         │  │
│  │   research      │    │   search        │    │ • Meta-analyses               │  │
│  └─────────────────┘    └─────────────────┘    └─────────────────────────────────┘  │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

## Key Features

### ✓ Simplified Architecture
- **Direct text-to-text processing** without complex JSON parsing
- **Streamlined flow** focusing on research quality over format complexity
- **Error-free processing** with no schema validation issues

### ✓ Deep Research Integration
- **Extensive web searches** for current evidence and protocols
- **Real-time research** verification and enhancement
- **Evidence-based recommendations** with proper citations

### ✓ Advanced Data Structures
- **Individual Pydantic schemas** for type safety across all agents
- **Structured JSON output** for easy integration with clinical systems
- **Comprehensive data models** for clinical information and treatment plans

### ✓ Real-Time Processing
- **Streaming progress updates** during analysis phases
- **Live progress tracking** with detailed agent activity logs
- **Interactive processing** with real-time research citations

### ✓ Professional Output
- **Comprehensive treatment plans** ready for clinical review
- **Research-backed interventions** with implementation guidance
- **Clear session structure** with homework assignments and progress measures

### ✓ Cost-Effective Design
- **Optimized model selection** for different agent roles
- **No unnecessary parsing steps** reducing API calls
- **Focus on quality analysis** over complex data structures

## Setup & Installation

### Package Requirements

```bash
# Install required packages with compatible versions
%pip install "openai>=1.88" "openai-agents>=0.0.19" "pydantic>=2.10.0" --upgrade

# For Databricks environments, restart Python after installation
dbutils.library.restartPython()
```

### Environment Configuration

```python
# Configure OpenAI API key
# Option 1: Databricks secrets (recommended for production)
api_key = dbutils.secrets.get(scope="your_scope", key="openai_api_key")

# Option 2: Environment variable (for local development)
api_key = os.getenv("OPENAI_API_KEY")

# Configure the client
from openai import AsyncOpenAI
from agents import set_default_openai_client

client = AsyncOpenAI(api_key=api_key, timeout=600.0)
set_default_openai_client(client)

# Optional: Disable tracing for cleaner output
os.environ["OPENAI_AGENTS_DISABLE_TRACING"] = "1"
```

## Usage

```python
# Basic usage - Direct processing
result = await process_case(narrative_text)
print("COMPREHENSIVE TREATMENT PLAN:")
print("=" * 60)
print(result)

# Advanced usage - Using the planner class directly
planner = SimplifiedCBTPlanner()
treatment_plan = await planner.process_case_narrative(narrative_text)
print(treatment_plan)

# Alternative processing with display formatting
result = await process_case_with_display(narrative_text)
print(result)
```

## Output Format

The system produces comprehensive text-based treatment plans containing:

- **Clinical Analysis**: Evidence-based case understanding
- **Treatment Targets**: Primary and secondary intervention focuses
- **Protocol Recommendations**: Research-backed CBT approaches
- **Intervention Design**: Specific techniques with implementation guides
- **Treatment Synthesis**: Integrated plan with session structure
- **Research Citations**: Supporting evidence and current guidelines

---

*This system represents a production-ready solution for evidence-based CBT treatment planning, optimized for clinical environments requiring comprehensive, research-backed therapeutic recommendations.*
