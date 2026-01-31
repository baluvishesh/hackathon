# System Architecture

## Overview
The system is built as a web application with a decoupled backend and frontend, supported by a data layer and an ML component.

## Components

### 1. Frontend (Student Portal)
- **Tech Stack**: React (Vite)
- **Role**: User interface for profiling, assessments, and viewing recommendations.

### 2. Backend (API Layer)
- **Tech Stack**: FastAPI (Python)
- **Role**:
    - Manage user profiles and data.
    - Serve assessments.
    - Execute recommendation logic (rules/ML).
    - Provide data for analytics.

### 3. Data Layer
- **Database**: SQLite (MVP) -> PostgreSQL (Production).
- **Stores**: Student profiles, course catalog, career metadata, assessment results.

### 4. ML / Intelligence Layer
- **Role**:
    - Process assessment scores.
    - Map students to potential paths based on historical data (Phase 2).
    - Provide recommendations.

## Data Flow
1. **Input**: Student fills profile & takes assessments.
2. **Process**: Backend scores assessments -> Matches against Academic/Career data.
3. **Output**: Recommended Subjects/Careers presented to Student via Frontend.
