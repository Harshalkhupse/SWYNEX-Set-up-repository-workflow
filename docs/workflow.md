# Repository Workflow Diagram

```mermaid
flowchart TD
    A[Original practice-data.csv] --> B[Create Working Copy]
    B --> C[Feature Branch]
    C --> D[Python Validation Script]
    D --> E{Validation Passed?}
    E -->|Yes| F[Develop Branch]
    E -->|No| G[Save Failure Evidence]
    F --> H[Release Branch]
    H --> I[Review and Approval]
    I --> J[Main Branch (Local Pre-push Guard)]
    J --> K[Final Output]
```
