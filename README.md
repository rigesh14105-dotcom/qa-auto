# Authorized Partner – Automated Signup Flow (Playwright + Pytest)

End-to-end UI test automation for the **Authorized Partner** registration flow using Python, Playwright, Pytest, Page Object Model (POM), and Mailosaur for automated OTP retrieval.

## Project Structure
- `pages/signup_page.py` – Page Object Model (`SignupPage`) encapsulating all registration steps and Mailosaur OTP verification.
- `tests/test_signup.py` – End-to-end signup test covering Terms, Personal Details, OTP Verification, Agency Details, Experience, Business Registration, and File Upload.
- `test_data/sample.png` – Sample document used for file upload testing.
- `conftest.py` – Pytest configuration.
- `requirements.txt` – Python dependencies.

## Setup & Installation
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies and Playwright browsers:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```
3. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   Fill in your `MAILOSAUR_API_KEY` and `MAILOSAUR_SERVER_ID` inside `.env`.

## Running the Test
```bash
pytest tests/test_signup.py --headed -s
```