# Product Distribution Management System

## 1. Project Overview

A secure web application developed using Python and Flask to manage retail products and inventory. It offers product management and suspicious activity monitoring along with security features like CSRF protection, secure session management, input validation and password hashing and role-based access. The application was tested on it’s functionality and security to identify and correct the security flaws found during the testing process.

## 2. Technologies

- Python
- Flask
- HTML and CSS
- SQLite
- Argon2id
- Flask-WTF
- python-dotenv
- Git and GitHub

## 3. Application Features

- Secure user account creation through the command line
- User authentication and logout
- Role-based access control
- Product creation, viewing, modification and deletion
- Retail inventory management
- Admin password verification for product deletion
- Security Monitoring Centre
- Suspicious activity alerts
- Temporary login restriction

## 4. Security Objectives

- Prevent SQL injection through parameterized queries.
- Protect user passwords using Argon2id hashing.
- Prevent unauthorized access through role-based authorization.
- Validate user inputs on the server side.
- Protect user sessions and authentication processes.
- Prevent cross-site request forgery using CSRF tokens.
- Detect and restrict repeated failed login attempts.
- Mitigate clickjacking and cross-site scripting risks.
- Maintain database integrity.

## 5. User Roles & Access Permissions

| Functionality | Admin | Inventory Manager | Employee |
|---|---|---|---|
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

| File / Folder | Description |
|---|---|
| `app.py` | Main Flask application containing routes, authentication, session configuration and security headers. |
| `retail_db.py` | Database initialization and table creation. |
| `retail_users.py` | User account creation and role validation. |
| `retail_security.py` | Argon2id password hashing and verification. |
| `retail_access.py` | Role-based access control and authorization. |
| `retail_products.py` | Product CRUD operations and input validation. |
| `retail_alerts.py` | Suspicious activity detection, alert management and login rate limiting. |
| `retail_test.py` | Automated functional testing using Selenium. |
| `templates/` | HTML templates for application pages. |
| `style/` | CSS stylesheet for the application interface. |
| `instance/` | Local SQLite database storage, excluded from GitHub. |
| `.env` | Stores the application secret key locally and is excluded from GitHub. |
| `requirements.txt` | Python dependencies required for the project. |
| `.gitignore` | Prevents sensitive and unnecessary files from being committed. |
| `README.md` | Project documentation, installation and usage instructions. |

## 8. Setup and Installation Instructions

### Step 1: Clone the repository

```powershell
git clone https://github.com/IshwaryaV2020/SecureDistributionSystem.git
cd SecureDistributionSystem
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install project dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Initialize the database

```powershell
python -c "from retail_db import create_retail_db; create_retail_db()"
```

### Step 6: Create user accounts

```powershell
python retail_users.py
```

Enter a username, select a valid user role and provide a password containing 15 to 128 characters.

Available roles:

- admin
- inventory_manager
- employee

### Step 7: Configure the application secret key

```powershell
python -c "import secrets; from pathlib import Path; Path('.env').open('x').write('RETAIL_SECRET_KEY=' + secrets.token_hex(32) + '\n')"
```

The secret key is generated once and stored locally in the
.env file. The application will automatically load the secret key
using python-dotenv. The .env file is kept away from GitHub
to prevent the exposing of sensitive configuration details.

### Step 8: Start the application

```powershell
python app.py
```

### Step 9: Access the application

Open a web browser and navigate to: http://127.0.0.1:5000

## 9. Usage Guidelines

### User Login:

Enter the username and password created during account setup. Successful authentication redirects the user to the homepage.

### Product Management:

Select Product Management from the homepage to view the retail inventory. Available product management operations depend on the assigned user role.

### Product Addition and Modification:

Administrators and inventory managers can add and modify products by providing valid product details, including name, category, price, quantity, description and SKU.

### Product Deletion:

Only administrators can delete products. Additional password verification is required before confirming permanent deletion.

### Security Monitoring Centre:

Administrators can access the Security Monitoring Centre to view suspicious activity alerts including repeated failed login attempts and unauthorized access attempts and failed password verification during product deletion.

### Logout:

Select Logout to terminate the current user session and return to the login page.

## 10. Security Improvements

| Security Control | Implementation |
|---|---|
| Password security | Argon2id password hashing |
| SQL injection prevention | Parameterized SQL queries |
| Access control | Server-side role-based authorization |
| Input validation | Validation of product details, user roles and account information |
| Database security | Unique, NOT NULL and CHECK constraints |
| CSRF protection | Flask-WTF CSRF tokens for POST requests |
| Session security | HttpOnly, SameSite=Lax and a 15-minute session lifetime configuration |
| Secret key protection | Local .env configuration with automatic loading using python-dotenv |
| Brute-force mitigation | Temporary login restriction after three failed attempts within five minutes |
| Clickjacking protection | X-Frame-Options and CSP frame-ancestors directives |
| XSS mitigation | Content-Security-Policy and Jinja template escaping |
| MIME-type protection | X-Content-Type-Options header |
| Suspicious activity monitoring | Security alerts stored in the database |
| Debug configuration | Flask debug mode disabled |
| Repository security | Database, virtual environment and sensitive configuration files excluded using .gitignore |

## 11. Testing Process

Functional and security testing were performed throughout the development process to validate application functionality and the impact of security controls.

| Tool | Purpose |
|---|---|
| Selenium | Automated functional testing. |
| Burp Suite Community Edition | Web application security testing. |
| Bandit | Static Application Security Testing (SAST). |
| Python and SQLite | Database integrity and input validation testing. |

### Functional Testing

Selenium was used to verify:

- Successful user login.
- Invalid credential rejection.
- Product Management page access.

Manual testing was also performed to verify product CRUD operations, role-based permissions, logout functionality and suspicious activity alerts.

### Security Testing

Burp Suite and manual security testing were used to evaluate:

- SQL injection input handling.
- Unauthorized access restrictions.
- CSRF protection.
- HTTP security response headers.
- Login rate limiting.

### Static Application Security Testing

Bandit was used to test the Python application source code for potential security weaknesses. The initial scan identified one high-severity finding related with Flask debug mode.

### Security Remediation

| Identified Weakness | Control Implemented |
|---|---|
| Flask debug mode enabled | Disabled debug mode |
| Missing HTTP security headers | Implemented X-Frame-Options, X-Content-Type-Options and Content-Security-Policy |
| Unrestricted repeated login attempts | Implemented temporary login rate limiting |

### Final Bandit Scan Results

| Parameter | Initial Scan | Final Scan |
|---|---|---|
| Lines of code scanned | 452 | 470 |
| High-severity findings | 1 | 0 |
| Medium-severity findings | 0 | 0 |
| Low-severity findings | 0 | 0 |
| Lines skipped | 0 | 0 |

Regression testing was performed following security remediation to verify that existing application functionality remained operational.

## 12. Security Limitations

- The application is designed for local development and academic demonstration.
- HTTPS and a production WSGI server are required for production deployment.
- The Secure cookie attribute is disabled for local HTTP testing.
- Login rate limiting uses in-memory storage and is getting reset when the application restarts.
- Username based login restrictions may allow temporary account lockouts.
- Zero Bandit findings do not guarantee that the application is free from all vulnerabilities.

## 13. Version Control

Git and GitHub were used throughout the development lifecycle to maintain regular commits covering application development, database integration, authentication, authorization, security controls, functional testing and security remediation.

## 14. Contributions and References

This project was developed as an individual academic assessment for the Secure Web Development module of the MSc in Cybersecurity programme. The following frameworks, libraries, tools and security resources were used for the development and testing of the application:

- Python:
- Flask:
- SQLite:
- Argon2-cffi:
- Flask-WTF:
- Selenium:
- Burp Suite
- Bandit:
- Git:

## 15. Development Status

Application development, functional testing, security testing, vulnerability remediation and retesting have been completed.