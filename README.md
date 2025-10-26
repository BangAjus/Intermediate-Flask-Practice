# **🚀 Intermediate Flask Practice: API Mechanics Mastery**

This repository holds a collection of self-contained, single-file Python microservices built using the Flask framework. These challenges are designed to reinforce core backend development skills related to request handling, data validation, and authentication simulation—crucial steps before integrating advanced components like databases.


## **✨ Key Focus Areas**

The exercises in this repository specifically target and demonstrate mastery of the following intermediate concepts:

|                         |                                                    |                                                                                                            |
| ----------------------- | -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| **Concept Area**        | **Core Flask Components Used**                     | **Success Criteria**                                                                                       |
| **Request Parsing**     | request.args, request.get\_json(), request.form    | Correctly extracting data from URL queries, JSON bodies, and form data.                                    |
| **Dynamic Routing**     | URL Converters (\<int:id>, \<float:rate>)          | Handling multiple data types within the URL path and resolving ambiguity.                                  |
| **Authentication**      | Request Headers (Authorization), Custom Decorators | Implementing a secure **Bearer Token checker** and returning appropriate 401 Unauthorized responses.       |
| **API Status Codes**    | jsonify, return status\_code                       | Proper usage of **200 OK**, **201 Created**, **204 No Content**, and error codes like **400 Bad Request**. |
| **Validation Logic**    | Python Dictionaries and Control Flow               | Enforcing business rules (e.g., minimum values, data presence) and preventing data structure corruption.   |
| **Data Transformation** | Iteration, Aggregation                             | Processing list payloads into summary data (e.g., grouping totals by category).                            |


## **🛠️ Technology Stack**

- **Backend Framework:** Python 3.x, Flask

- **Request Handling:** Built-in flask.request and flask.jsonify

- **Security:** Simulated Authentication using Custom Python Decorators and Header Inspection.

- **Supporting Modules:** random, string, functools


## **📂 Repository Structure (Single-File Challenges)**

Each challenge is a self-contained API that can be run independently to test a specific feature:

1. **challenge\_1\_validation\_filtering.py:** Focuses on validating POST body data against hardcoded inventory rules.

2. **challenge\_2\_token\_auth.py:** Implements a simple login endpoint and validates a dummy Bearer Token in a protected endpoint.

3. **challenge\_3\_price\_calculator.py:** Uses URL query parameters for calculations, including optional parameter defaults.

4. **challenge\_4\_resource\_manager.py:** Simulates resource management using **PUT** (Update) and **DELETE** methods and the **204 No Content** status code.

5. **challenge\_5\_rate\_limit\_sim.py:** Uses header inspection (X-API-KEY) to simulate rate limiting logic and returns a **429 Too Many Requests** error.

6. **challenge\_6\_data\_aggregation.py:** Processes and groups incoming transactional data from a JSON array into structured category totals.


## **💡 Moving Forward (Next Steps)**

Mastering these intermediate mechanics provides a strong foundation for building professional services. The logical next steps for advanced Flask development include:

1. **Persistence:** Integrating **Flask-SQLAlchemy** with a database (e.g., SQLite, PostgreSQL) to manage persistent CRUD operations.

2. **Architecture:** Modularizing the application using **Flask Blueprints** for structure and scalability.

3. **Security:** Implementing industry-standard security using **JSON Web Tokens (JWT)** for stateless, secure authentication.
