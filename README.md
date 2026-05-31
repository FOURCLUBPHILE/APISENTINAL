API Sentinel 🛡️
API Sentinel is a lightweight, Python-based automation framework designed to validate REST API endpoints. It automates the process of sending HTTP requests and verifying server responses, ensuring reliability and reducing manual testing effort.

🚀 Features
Automated API Testing: Supports HTTP methods (GET, POST, PUT).
Status Code Validation: Automatically checks if the server returns the correct HTTP status (e.g., 200 OK, 201 Created).
JSON Data Validation: Verifies the structure and content of JSON responses to ensure data integrity.
Instant Reporting: Provides immediate console feedback on test results (Pass/Fail).


🛠️ Tech Stack
Python 3.x
Requests Library
JSON


📋 Prerequisites
Before running this project, ensure you have Python installed. You also need to install the requests library.

pip install requests
⚙️ Installation & Usage
Clone or download this repository to your local machine.
Navigate to the project directory:
bash

cd path/to/APISENTINAL
Run the test script:
bash

python s_test.py


📊 Output Example
Upon successful execution, you will see a report confirming the tests:

CODE:---------------

Test: Status Code
-> Pass
Test: JSON Data
-> Pass

All tests passed!
📝 Project Scope
This framework is designed to test dummy APIs (like JSONPlaceholder) to demonstrate validation logic. It can be easily extended to test real-world applications by updating the url and validation logic.

MADE BY : TARUN SINGH GAUTAM 
