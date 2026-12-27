# SWYNEX-AI-Internship
AI Internship Task 1 - Support Knowledge Assistant
# SWYNEX Technologies – AI Internship

## Task 1: Define Support Intents and Test Cases

### Project Overview
This project demonstrates a simulated Support Knowledge Assistant. The objective is to identify user support requests, classify them into appropriate intents, provide expected responses, and abstain when a request cannot be safely answered.

### Objectives
- Identify and group customer support intents.
- Define expected answers for each intent.
- Create rules for unsupported or privacy-related requests.
- Develop a Python-based demonstration.
- Validate the assistant using different test cases.

### Intents Identified

| Intent | Expected Action |
|---|---|
| Password Reset | Answer |
| Billing Question | Route to Support |
| Unknown Request | Abstain |

### Technologies Used
- Python
- CSV
- JSON
- GitHub

### Project Structure
```text
SWYNEX-AI-Internship/
├── README.md
├── input/
├── output/
├── src/
└── evidence/
```

### Validation and Testing

Three test scenarios were evaluated:

1. **Normal Input:** Checks whether the assistant provides the expected response.
2. **Missing Input:** Checks whether the assistant abstains when required information is missing.
3. **Constraint Violation:** Checks whether the assistant refuses an unsupported or privacy-related request.

**Result:** All three validation test cases passed in the demonstration.

### Limitations
- Uses simulated practice data.
- Uses predefined rules rather than a trained machine learning model.
- Does not connect to real customer databases or production systems.
- Does not perform real identity verification.

### Learning Outcomes
- Understanding intent classification.
- Working with CSV and JSON files.
- Implementing basic Python logic.
- Understanding abstention and responsible AI behaviour.
- Performing validation and documenting results.

### Conclusion
This project provided practical exposure to support intent identification, response handling, responsible AI behaviour, and test-case validation as part of the SWYNEX Technologies Artificial Intelligence Internship.
