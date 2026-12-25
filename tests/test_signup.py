import os
import time
from dotenv import load_dotenv
from playwright.sync_api import Page
from pages.signup_page import SignupPage

load_dotenv()


def test_partner_signup(page: Page):
    server_id = os.getenv("MAILOSAUR_SERVER_ID")
    unique_email = f"qa-{int(time.time())}@{server_id}.mailosaur.net"
    signup = SignupPage(page)

    # 1. Open Sign Up & Accept Terms
    signup.open_signup_form()
    signup.accept_terms()

    # 2. Step 1: Personal Details
    signup.fill_personal_details(
        first_name="Rigesh",
        last_name="Sharma",
        email=unique_email,
        phone="9800001308",
        password="#Automationpractice1",
    )

    # 3. Step 2: Email OTP Verification (automated via Mailosaur)
    signup.verify_otp_with_mailosaur(unique_email)

    # 4. Step 3: Agency Details
    signup.fill_agency_details(
        name="QA agency",
        role="Associate QA Engineer",
        email=unique_email,
        website="www.example.com",
        address="Nepal",
        country="Nepal",
    )

    # 5. Step 4: Experience & Focus Area
    signup.fill_experience_details(
        experience="1 year",
        students="200",
        focus_area="Australia",
        metrics="100",
    )

    # 6. Step 5: Business Registration & File Upload
    signup.fill_business_details_and_submit(
        reg_number="Register",
        preferred_country="Canada",
        file_path="test_data/sample.png",
    )

    # 7. Assertion: Verify registration success
    signup.verify_signup_success()