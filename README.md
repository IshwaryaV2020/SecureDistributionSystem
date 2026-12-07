# Product Distribution Management System

## 1. Project Overview

A secure web application developed using Python and Flask to manage retail products and inventory. It offers product management and suspicious activity monitoring with security features like CSRF protection, secure session management, input validation, password hashing and role-based access controls. The application is also tested for it’s functionality and security to identify and correct the security flaws found during the testing process.

### Live Application Demo

The Product Distribution Management System is hosted on PythonAnywhere and can be accessed using the following link:

**Primary Application URL:**

[Launch Application](https://ishwaryasubha.pythonanywhere.com/)

The application is hosted independently using PythonAnywhere. The application can also be launched locally by following the setup and installation instructions provided in this README.

for demo purpose, credentials are given below. The following user accounts are available to show the app's role-based access control.

| Username | User Role | Password |
|----------|-----------|----------|
| admin | Administrator | Adminishwarya@2020 |
| manager | Inventory Manager | Managerishwarya@2020 |
| employee123 | Employee | Employeeishwarya@2020 |

## 2. Technologies

- Python
- Flask
- HTML and CSS
- SQLite
- Argon2id
- Flask-WTF
- Git and GitHub

## 3. Application Features

- Secure user account creation
- User authentication and logout
- Role-based access control
- Product creation, viewing, modification and deletion
- Retail inventory management
- Admin password verification for product deletion
- Security Monitoring Centre
- Suspicious activity alerts
- Temporary login restriction

## 4. Security Objectives

- To prevent SQL injection through parameterized queries.
- To protect user passwords using Argon2id hashing.
- To ensure no unauthorized access occurs through role-based authorization.
- Validation of user inputs on the server side.
- Protection of user sessions and authentication processes.
- To prevent cross-site request forgery using CSRF tokens.
- Detect and restrict any repeated failed login attempts.
- Preventing any clickjacking and cross-site scripting risks.
- To maintain database integrity and availabilty.

## 5. User Roles & Access Permissions

| Functionality | Admin | Inventory Manager | Employee |
|---------------|-------|-------------------|----------|
| View products | Yes | Yes | Yes |
| Add products | Yes | Yes | No |
| Modify products | Yes | Yes | No |
| Delete products | Yes | No | No |
| Security Monitoring Centre | Yes | No | No |

## 6. Security Controls

- Argon2id password hashing
- Parameterized SQL queries
- Server-side input validation
- Role-based authorization
- CSRF token protection
- Secure session management
- Environment-based secret key configuration
- Database integrity constraints
- Login rate limiting
- HTTP security response headers
- Suspicious activity detection
- Flask debug mode disabled

## 7. Project Structure

| Folder | Description |
|--------|-------------|
| `app.py` | Main Flask application containing routes, authentication, session configuration and security headers |
| `retail_db.py` | Database initialization and table creation |
| `retail_users.py` | User account creation and role validation |
| `retail_security.py` | Argon2id password hashing and verification |
| `retail_access.py` | Role-based access control and authorization |
| `retail_products.py` | Product CRUD operations and input validation. |
| `retail_alerts.py` | Suspicious activity detection, alert management and login rate limiting |
| `retail_test.py` | Automated functional testing using Selenium. |
| `templates/` | HTML templates for application pages. |
| `style/` | CSS stylesheet for the application interface. |
| `instance/` | Local SQLite database storage, excluded from GitHub. |
| `requirements.txt` | Python dependencies required for the project. |
| `.gitignore` | Prevents sensitive and unnecessary files from being committed. |
| `README.md` | Project documentation, installation and usage instructions. |

## 8. Setup and Installation Instructions

### Step 1: Cloning the repository

git clone https://github.com/IshwaryaV2020/SecureDistributionSystem.git
cd SecureDistributionSystem

### Step 2: Creating a virtual environment

python -m venv .venv

### Step 3: To activate the virtual environment, execute

.\.venv\Scripts\Activate.ps1

### Step 4: Next, install dependencies for project

python -m pip install -r requirements.txt

### Step 5: Initialise the database

python -c "from retail_db import create_retail_db; create_retail_db()"

### Step 6: Create user accounts

python retail_users.py


Enter a username, select a valid user role and provide a password containing 15 to 128 characters.

Available roles:

- admin
- inventory_manager
- employee

### Step 7: Configuring the application secret key

We should generate a secret key and store it in a local ‘.env’ file and then execute the below powershell command.

python -c "import secrets; from pathlib import Path; Path('.env').open('x').write('RETAIL_SECRET_KEY=' + secrets.token_hex(32) + '\n')"

By doing this, secret key is auto loaded using Python-dotenv whenever the application is starts. We have to configure this only once. The ‘.env’ file is hidden using ‘.gitignore’ to protect sensitive configuration information from being exposed to GitHub. The secret key is stored as environment variable instead of being hardcoded in the application.

### Step 8: Start the application by executing

python app.py

### Step 9: To access the application

We have to open a web browser and navigate to: http://127.0.0.1:5000

## 9. Usage Guidelines

### Login:
Enter the username and password created during account setup. Successful authentication redirects the user to the homepage.

### Product Management:
Select Product Management from the homepage to view the retail inventory. Available product management operations depend on the assigned user role.

### Product Addition and Modification:
Administrators and inventory managers can use to add and modify products by providing valid product details, including name, category, price, quantity, description and SKU.

### Product Deletion:
Only administrators can delete products. Additional password verification is required before confirming permanent deletion.

### Security Monitoring Centre:
Administrators can access the Security Monitoring Centre to view suspicious activity alerts including repeated failed login attempts and unauthorized access attempts and failed password verification during product deletion.

### Logout:
Select Logout to terminate the current user session and return to the login page.

## 10. Security Improvements

| Security Control | Implementation |
|------------------|----------------|
| Password security | Argon2id password hashing |
| SQL injection prevention | Parameterized SQL queries |
| Access control | Server-side role-based authorization |
| Input validation | Validation of product details, user roles and account information |
| Database security | Unique, NOT NULL and CHECK constraints |
| CSRF protection | Flask-WTF CSRF tokens for POST requests |
| Session security | HttpOnly, SameSite=Lax and a 15-minute session lifetime configuration |
| Secret key protection | Environment variable configuration |
| Brute-force mitigation | Temporary login restriction after three failed attempts within five minutes |
| Clickjacking protection | X-Frame-Options and CSP frame-ancestors directives |
| XSS mitigation | Content-Security-Policy and Jinja template escaping |
| MIME-type protection | X-Content-Type-Options header |
| Suspiciousactivity monitoring | Security alerts stored in the database |
| Debug configuration | Flask debug mode disabled |
| Repository security | Database, virtual environment and sensitive configuration files excluded using .gitignore |

## 11. Testing Process

Functional and security testing were performed throughout the development process to validate application functionality and the impact of security controls.

| Tool | Purpose |
|------|---------|
| Selenium | Automated functional testing |
| Burp Suite Community Edition | Web application security testing |
| Bandit | Static Application Security Testing (SAST) |
| Python and SQLite | Database integrity and input validation testing |

### Functional Testing

Selenium was used to verify successful user login, to check invalid credential rejection and product management page access. Manual testing was done to check product CRUD operations, role-based permissions, logout functionality and suspicious activity alerts.

### Security Testing

Burp Suite and manual security testing were used to check SQL injection input handling, unauthorized access restrictions, CSRF protection, HTTP security response headers and login rate limiting.

### Static Application Security Testing

Bandit was used to test the Python application source code for potential security weaknesses. The initial scan identified one high-severity finding related with Flask debug mode.

### Security Remediation

| Identified Weakness | Control Implemented |
|---------------------|---------------------|
| Flask debug mode enabled | Disabled debug mode |
| Missing HTTP security headers | Implemented X-Frame-Options, X-Content-Type-Options and Content-Security-Policy |
| Unrestricted repeated login attempts | Implemented temporary login rate limiting |

### Final Bandit Scan Results

| Parameter | Initial Scan | Final Scan |
|-----------|--------------|------------|
| Lines of code scanned | 452 | 470 |
| High-severity findings | 1 | 0 |
| Medium-severity findings | 0 | 0 |
| Low-severity findings | 0 | 0 |

Regression testing was performed following security remediation to verify that existing application functionality remained operational.

## 12. Security Limitations

The application is built for local development. For production deployment, this involves having an https config and a production server as Secure cookie is not enabled for local http testing. Login rate limiting is based on in-memory storage and will be cleared when the application restarts. Temporary account lockouts can also be caused by username-based logon restrictions. The Bandit scan didn't find any security issues, but it doesn't mean that the application is completely secure.

## 13. Version Control

Git and GitHub were used throughout the development lifecycle to maintain regular commits including application development, database integration, authentication, authorization, security controls, functional testing and security remediation.

## 14. Contributions and References

This application is developed for individual academic assessment purpose for the Secure Web Development module of the MSc in Cybersecurity programme. The following frameworks, libraries, tools and security resources were used for the development and testing of the application:

- Python: [https://docs.python.org/3/](https://docs.python.org/3/)
- Flask: [https://flask.palletsprojects.com/en/stable/](https://flask.palletsprojects.com/en/stable/)
- SQLite: [https://www.sqlite.org/docs.html](https://www.sqlite.org/docs.html)
- Argon2-cffi: [https://argon2-cffi.readthedocs.io/](https://argon2-cffi.readthedocs.io/)
- Flask-WTF: [https://flask-wtf.readthedocs.io/en/stable/](https://flask-wtf.readthedocs.io/en/stable/)
- Jinja: [https://jinja.palletsprojects.com/en/stable/](https://jinja.palletsprojects.com/en/stable/)
- Python-dotenv: [https://pypi.org/project/python-dotenv/](https://pypi.org/project/python-dotenv/)
- Selenium: [https://www.selenium.dev/documentation](https://www.selenium.dev/documentation)
- Burp Suite: [https://portswigger.net/burp/documentation](https://portswigger.net/burp/documentation)
- Bandit: [https://bandit.readthedocs.io/en/latest/](https://bandit.readthedocs.io/en/latest/)
- Git: [https://git-scm.com/doc](https://git-scm.com/doc)
- GitHub: [https://docs.github.com/](https://docs.github.com/)
- OWASP: [https://cheatsheetseries.owasp.org/](https://cheatsheetseries.owasp.org/)

## 15. Development Status

Application development, functional testing, security testing, vulnerability controls implementation after testing have been completed.