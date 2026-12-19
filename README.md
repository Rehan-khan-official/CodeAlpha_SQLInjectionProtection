🔐 SecureVault – AWS Deployed Secure Notes Application

SecureVault is a cloud-hosted secure note-taking application built using Python and Flask. It provides user authentication, SQL injection protection, and encrypted storage of confidential notes.

The application is deployed on an AWS EC2 Ubuntu server using Gunicorn and Nginx.

🚀 Project Overview

SecureVault demonstrates the integration of web application security and AWS cloud deployment.

Key Features

- User registration and authentication
- Password-protected access to secure notes
- SQL injection protection
- AES-based encryption for stored notes
- Secure session management
- Persistent SQLite database
- AWS EC2 deployment

🛠️ Technologies Used

Category| Technology
Programming| Python
Backend| Flask
Frontend| HTML, CSS, JavaScript
Database| SQLite
Encryption| AES-256-GCM
Application Server| Gunicorn
Web Server| Nginx
Operating System| Ubuntu Linux
Cloud Platform| AWS EC2
Version Control| Git & GitHub

☁️ AWS Deployment Architecture

"SecureVault AWS Architecture" (screenshots/aws-architecture.png)

Deployment Components

1. AWS EC2: Hosts the application on an Ubuntu Linux instance.
2. Nginx: Acts as the reverse proxy.
3. Gunicorn: Runs the Flask application.
4. Flask: Handles authentication, application logic and encryption functions.
5. SQLite: Stores user information and encrypted records.

📸 Application Screenshots

Login Page

"Login Page" (screenshots/login-page.png)

Registration Page

"Registration Page" (screenshots/registration-page.png)

Secure Notes

"Secure Notes" (screenshots/secure-notes.png)

Saved Note

"Saved Note" (screenshots/saved-note.png)

🧪 Testing Performed

- User registration
- Successful login
- Invalid password rejection
- SQL injection login attempt rejection
- Secure note creation
- Data persistence after logout and login
- Protected route access control
- Application restart verification
- Database plaintext check

🔒 Security Considerations

- Application secrets are stored in an environment file.
- The ".env" file is excluded from Git.
- Database note content is stored in an encrypted field.
- Authentication is required to access protected notes.

Note: The current demonstration deployment uses HTTP. HTTPS configuration and further production security auditing remain future improvements.

📚 Learning Outcomes

Through this project, I gained practical experience with:

- Deploying Python applications on AWS EC2.
- Configuring Ubuntu Linux servers.
- Setting up Gunicorn and Nginx.
- Managing application services using systemd.
- Working with environment variables and application secrets.
- Testing authentication and SQL injection protection.
- Understanding cloud-hosted application architecture.

👨‍💻 Author

Rehan Shakil Khan

BSc Computer Science Graduate | AWS Certified Solutions Architect – Associate

GitHub: "Rehan-khan-official" (https://github.com/Rehan-khan-official)

---

Built as a practical cloud computing and application security project.
