# SecureVault – System Architecture

## 1. Architecture Overview

SecureVault is a Flask-based application that protects confidential information through authentication, secure database queries, and AES-256-GCM encryption.

## 2. System Workflow

```mermaid
flowchart TD
    A[User / Browser] --> B[Flask Application]
    B --> C[Authentication and CSRF Protection]
    C --> D[SQLAlchemy ORM]
    D --> E[SQLite Database]
    B --> F[Security Layer]
    F --> G[Bcrypt Password Hashing]
    F --> H[AES-256-GCM Encryption]
    H --> E
    E --> I[Encrypted Records]
```

## 3. Main Components

- Frontend: HTML, CSS
- Backend: Python and Flask
- Authentication: Flask-Login
- Password Security: Bcrypt
- Database: SQLite and SQLAlchemy
- Data Encryption: AES-256-GCM
- Testing: Pytest

## 4. Data Protection Workflow

1. User logs in.
2. Flask verifies authentication.
3. User submits confidential information.
4. AES-256-GCM encrypts the information.
5. Encrypted data is stored in SQLite.
6. Authorized users retrieve and decrypt their own records.

## 5. Security Controls

- Parameterized ORM database queries.
- Password hashing.
- CSRF protection.
- User-specific record access.
- Authenticated encryption.
- Tampering detection.
-