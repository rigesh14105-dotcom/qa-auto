import os
import re
from mailosaur import MailosaurClient
from mailosaur.models import SearchCriteria
from playwright.sync_api import Page, expect


class SignupPage:
    def __init__(self, page: Page):
        self.page = page

    def open_signup_form(self):
        self.page.goto(
            "https://authorized-partner.vercel.app/",
            wait_until="domcontentloaded",
            timeout=60000,
        )
        self.page.get_by_role("link", name="Login").click()
        self.page.get_by_role("link", name="Sign Up").click()

    def accept_terms(self):
        self.page.get_by_role("checkbox", name="I agree to the Terms of").click()
        self.page.get_by_role("button", name="Continue").click()

    def fill_personal_details(
        self, first_name: str, last_name: str, email: str, phone: str, password: str
    ):
        self.page.get_by_role("textbox", name="First Name").fill(first_name)
        self.page.get_by_role("textbox", name="Last Name").fill(last_name)
        self.page.get_by_role("textbox", name="Email Address").fill(email)
        self.page.get_by_role("textbox", name="Phone Number").fill(phone)
        self.page.locator('input[name="password"]').fill(password)
        self.page.locator('input[name="confirmPassword"]').fill(password)
        self.page.get_by_role("button", name="Next").click()

    def verify_otp_with_mailosaur(self, email: str):
        api_key = os.getenv("MAILOSAUR_API_KEY")
        server_id = os.getenv("MAILOSAUR_SERVER_ID")

        if not api_key or not server_id:
            raise ValueError(
                "Missing MAILOSAUR_API_KEY or MAILOSAUR_SERVER_ID in .env file"
            )

        client = MailosaurClient(api_key)
        criteria = SearchCriteria()
        criteria.sent_to = email

        print(f"\n[MAILOSAUR] Waiting for OTP email sent to {email}...")
        message = client.messages.get(server_id, criteria, timeout=90000)

        body_text = (
            message.text.body if message.text and message.text.body else ""
        ) + " " + (message.html.body if message.html and message.html.body else "")
        match = re.search(r"\b\d{6}\b", body_text)
        if not match:
            raise ValueError(
                f"Could not find a 6-digit OTP in email body: {body_text[:200]}"
            )

        otp = match.group(0)
        print(f"[MAILOSAUR] Found OTP: {otp}")

        otp_inputs = self.page.locator(
            'input[inputmode="numeric"], input[autocomplete="one-time-code"], input[type="text"]'
        )
        if otp_inputs.count() == 6:
            for i, digit in enumerate(otp):
                otp_inputs.nth(i).fill(digit)
        else:
            otp_inputs.first.fill(otp)

        self.page.get_by_role("button", name="Verify Code").click()

    def fill_agency_details(
        self, name: str, role: str, email: str, website: str, address: str, country: str
    ):
        self.page.get_by_role("textbox", name="Name").fill(name)
        self.page.get_by_role("textbox", name="Role in Agency").fill(role)
        self.page.get_by_role("textbox", name="Email Address").fill(email)
        self.page.get_by_role("textbox", name="Website").fill(website)
        self.page.get_by_role("textbox", name="Address", exact=True).fill(address)

        self.page.get_by_role("combobox").click()
        self.page.get_by_role("textbox", name="Search...").fill(country.lower())
        self.page.get_by_text(country, exact=True).last.click()
        self.page.get_by_role("button", name="Next").click()

    def fill_experience_details(
        self, experience: str, students: str, focus_area: str, metrics: str
    ):
        self.page.get_by_text("Select Your Experience Level").click()
        self.page.get_by_role("option", name=experience, exact=True).click()
        self.page.get_by_role("spinbutton", name="Number of Students Recruited").fill(
            students
        )
        self.page.get_by_role("textbox", name="Focus Area").fill(focus_area)
        self.page.get_by_role("spinbutton", name="Success Metrics").fill(metrics)
        self.page.get_by_role("checkbox", name="Career Counseling").click()
        self.page.get_by_role("button", name="Next").click()

    def fill_business_details_and_submit(
        self, reg_number: str, preferred_country: str, file_path: str
    ):
        self.page.get_by_role("textbox", name="Business Registration Number").fill(
            reg_number
        )
        self.page.get_by_role("combobox", name="Preferred Countries").click()
        self.page.get_by_text(preferred_country, exact=True).click()
        self.page.keyboard.press("Escape")
        self.page.get_by_role("checkbox", name="Universities").click()
        self.page.locator('input[type="file"]').first.set_input_files(file_path)
        self.page.get_by_role("button", name="Submit").click()

    def verify_signup_success(self):
        expect(self.page.get_by_text("Registration completed!").first).to_be_visible(
            timeout=20000
        )