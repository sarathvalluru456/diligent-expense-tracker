# AI_NOTES.md

## AI Tools Used

I used ChatGPT as a development assistant during this assignment. AI was used to speed up implementation, understand FastAPI best practices, and generate an initial structure for the project.

---

## AI-Generated vs. My Contributions

### AI-assisted

- Initial FastAPI project structure
- Basic REST API endpoint implementation
- Pydantic model structure
- JSON file storage approach
- Initial automated test cases
- README template

### Written, reviewed, or modified by me

- Verified every API endpoint manually using FastAPI Swagger UI.
- Tested JSON persistence by restarting the server and confirming data was retained.
- Executed and verified all automated tests until all five tests passed.
- Reviewed the generated code to understand its functionality.
- Ensured the project structure matched the assignment requirements.
- Updated and organized the documentation before submission.

---

## Validation and Improvements

After generating the initial implementation, I:

- Verified that expenses were correctly stored in a local JSON file.
- Confirmed category filtering worked correctly.
- Tested expense summary calculations.
- Verified deletion of expenses.
- Checked API responses and HTTP status codes.
- Ran pytest until all five tests passed successfully.
- Reviewed the README instructions to ensure they worked on a clean project.

---

## AI Suggestions Not Used

Some AI suggestions included adding features such as:

- Database integration
- User authentication
- Frontend interface
- Docker configuration

I decided not to include these because the assignment explicitly stated that a local JSON file was sufficient and recommended keeping the solution focused. Instead, I prioritized correctness, readability, testing, and documentation.

---

## Reflection

AI accelerated development by helping generate an initial implementation and suggesting improvements. However, I manually validated the functionality, tested the application, reviewed the generated code, and ensured the final submission satisfied the assignment requirements.