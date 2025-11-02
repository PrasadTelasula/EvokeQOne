"""
Test script to debug QA Team Portal login flow.
Tests the complete login journey and captures detailed information.
"""
from playwright.sync_api import sync_playwright, Page
import json
from datetime import datetime
import os

def test_login_flow():
    """Test the complete login flow and capture all details."""

    # Create screenshots directory
    screenshots_dir = "/Users/prasad/Documents/projects/EvokeQOne/test_screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)

    report = {
        "timestamp": datetime.now().isoformat(),
        "steps": [],
        "console_logs": [],
        "console_errors": [],
        "network_requests": [],
        "final_status": None
    }

    with sync_playwright() as p:
        # Launch browser with visible UI
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            record_video_dir=screenshots_dir
        )
        page = context.new_page()

        # Capture console messages
        def handle_console(msg):
            log_entry = f"[{msg.type}] {msg.text}"
            report["console_logs"].append(log_entry)
            if msg.type in ['error', 'warning']:
                report["console_errors"].append(log_entry)
            print(f"Console {msg.type}: {msg.text}")

        page.on("console", handle_console)

        # Capture network requests
        def handle_request(request):
            if '/api/' in request.url:
                report["network_requests"].append({
                    "method": request.method,
                    "url": request.url,
                    "type": "request"
                })
                print(f"API Request: {request.method} {request.url}")

        def handle_response(response):
            if '/api/' in response.url:
                try:
                    status = response.status
                    url = response.url

                    # Try to get response body for API calls
                    try:
                        body = response.json()
                    except:
                        try:
                            body = response.text()
                        except:
                            body = "Unable to parse response"

                    report["network_requests"].append({
                        "method": response.request.method,
                        "url": url,
                        "status": status,
                        "type": "response",
                        "body": body
                    })
                    print(f"API Response: {status} {url}")
                    print(f"Response body: {body}")
                except Exception as e:
                    print(f"Error capturing response: {e}")

        page.on("request", handle_request)
        page.on("response", handle_response)

        try:
            # Step 1: Navigate to homepage
            print("\n=== STEP 1: Navigate to Homepage ===")
            page.goto("http://localhost:5174", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=f"{screenshots_dir}/01_homepage.png")

            report["steps"].append({
                "step": 1,
                "description": "Navigate to homepage",
                "url": page.url,
                "success": True
            })
            print(f"Current URL: {page.url}")

            # Step 2: Look for Admin Login button
            print("\n=== STEP 2: Find Admin Login Button ===")

            # Try multiple possible selectors
            selectors = [
                'a:has-text("Admin Login")',
                'button:has-text("Admin Login")',
                '[href="/admin/login"]',
                '[href="/admin"]',
                'a[href*="admin"]',
                'text=Admin Login',
                'text=Admin'
            ]

            admin_button = None
            found_selector = None
            for selector in selectors:
                try:
                    element = page.locator(selector).first
                    if element.count() > 0:
                        admin_button = element
                        found_selector = selector
                        print(f"Found Admin Login button with selector: {selector}")
                        break
                except:
                    continue

            if not admin_button:
                # Take screenshot of current page to see what's there
                page.screenshot(path=f"{screenshots_dir}/02_no_admin_button.png")

                # Get all links on the page
                all_links = page.locator('a').all()
                print(f"\nAll links found on page:")
                for i, link in enumerate(all_links):
                    try:
                        text = link.text_content()
                        href = link.get_attribute('href')
                        print(f"  {i+1}. Text: '{text}' | Href: '{href}'")
                    except:
                        pass

                report["steps"].append({
                    "step": 2,
                    "description": "Find Admin Login button",
                    "success": False,
                    "error": "Admin Login button not found",
                    "available_links": [link.text_content() for link in all_links]
                })
                report["final_status"] = "FAILED: Admin Login button not found"
                return report

            # Highlight and screenshot the button
            admin_button.highlight()
            page.screenshot(path=f"{screenshots_dir}/02_admin_button_found.png")

            report["steps"].append({
                "step": 2,
                "description": "Find Admin Login button",
                "selector": found_selector,
                "success": True
            })

            # Step 3: Click Admin Login
            print("\n=== STEP 3: Click Admin Login ===")
            admin_button.click()
            page.wait_for_timeout(2000)
            page.screenshot(path=f"{screenshots_dir}/03_after_click_admin.png")

            report["steps"].append({
                "step": 3,
                "description": "Click Admin Login button",
                "url_after_click": page.url,
                "success": True
            })
            print(f"Current URL after click: {page.url}")

            # Step 4: Verify on login page
            print("\n=== STEP 4: Verify Login Page ===")

            # Check if we're on a login page
            if '/login' not in page.url and '/admin' not in page.url:
                report["steps"].append({
                    "step": 4,
                    "description": "Verify login page",
                    "success": False,
                    "error": f"Not on login page. Current URL: {page.url}"
                })
                report["final_status"] = f"FAILED: Not redirected to login page. Current URL: {page.url}"
                return report

            # Look for email input
            email_selectors = [
                'input[name="email"]',
                'input[type="email"]',
                'input[placeholder*="email" i]',
                '#email'
            ]

            email_input = None
            for selector in email_selectors:
                try:
                    element = page.locator(selector).first
                    if element.count() > 0:
                        email_input = element
                        print(f"Found email input with selector: {selector}")
                        break
                except:
                    continue

            # Look for password input
            password_selectors = [
                'input[name="password"]',
                'input[type="password"]',
                'input[placeholder*="password" i]',
                '#password'
            ]

            password_input = None
            for selector in password_selectors:
                try:
                    element = page.locator(selector).first
                    if element.count() > 0:
                        password_input = element
                        print(f"Found password input with selector: {selector}")
                        break
                except:
                    continue

            if not email_input or not password_input:
                page.screenshot(path=f"{screenshots_dir}/04_login_form_not_found.png")
                report["steps"].append({
                    "step": 4,
                    "description": "Verify login page",
                    "success": False,
                    "error": "Login form inputs not found",
                    "email_input_found": email_input is not None,
                    "password_input_found": password_input is not None
                })
                report["final_status"] = "FAILED: Login form not found"
                return report

            page.screenshot(path=f"{screenshots_dir}/04_login_page.png")

            report["steps"].append({
                "step": 4,
                "description": "Verify login page",
                "url": page.url,
                "success": True
            })

            # Step 5: Fill login form
            print("\n=== STEP 5: Fill Login Form ===")

            email_input.fill("admin@evoketech.com")
            page.wait_for_timeout(500)
            password_input.fill("admin123")
            page.wait_for_timeout(500)

            page.screenshot(path=f"{screenshots_dir}/05_form_filled.png")

            report["steps"].append({
                "step": 5,
                "description": "Fill login form",
                "email": "admin@evoketech.com",
                "password": "admin123",
                "success": True
            })
            print("Form filled with credentials")

            # Step 6: Submit form
            print("\n=== STEP 6: Submit Login Form ===")

            # Find submit button
            submit_selectors = [
                'button[type="submit"]',
                'button:has-text("Sign In")',
                'button:has-text("Login")',
                'button:has-text("Log In")',
                'input[type="submit"]'
            ]

            submit_button = None
            for selector in submit_selectors:
                try:
                    element = page.locator(selector).first
                    if element.count() > 0:
                        submit_button = element
                        print(f"Found submit button with selector: {selector}")
                        break
                except:
                    continue

            if not submit_button:
                page.screenshot(path=f"{screenshots_dir}/06_no_submit_button.png")
                report["steps"].append({
                    "step": 6,
                    "description": "Submit login form",
                    "success": False,
                    "error": "Submit button not found"
                })
                report["final_status"] = "FAILED: Submit button not found"
                return report

            # Click submit and wait for response
            submit_button.click()
            print("Submit button clicked, waiting for response...")
            page.wait_for_timeout(3000)

            page.screenshot(path=f"{screenshots_dir}/06_after_submit.png")

            report["steps"].append({
                "step": 6,
                "description": "Submit login form",
                "url_after_submit": page.url,
                "success": True
            })
            print(f"Current URL after submit: {page.url}")

            # Step 7: Check result
            print("\n=== STEP 7: Check Login Result ===")

            # Check for error messages
            error_selectors = [
                '.error',
                '.error-message',
                '[role="alert"]',
                '.alert-error',
                'text=error',
                'text=invalid',
                'text=incorrect'
            ]

            errors_found = []
            for selector in error_selectors:
                try:
                    elements = page.locator(selector).all()
                    for elem in elements:
                        try:
                            if elem.is_visible():
                                text = elem.text_content()
                                if text:
                                    errors_found.append(text)
                                    print(f"Error message found: {text}")
                        except:
                            pass
                except:
                    continue

            # Check if redirected to dashboard
            is_on_dashboard = '/dashboard' in page.url
            is_on_admin = '/admin' in page.url and '/login' not in page.url

            page.screenshot(path=f"{screenshots_dir}/07_final_state.png")

            if is_on_dashboard or is_on_admin:
                report["steps"].append({
                    "step": 7,
                    "description": "Check login result",
                    "success": True,
                    "redirected_to_dashboard": True,
                    "final_url": page.url
                })
                report["final_status"] = f"SUCCESS: Logged in and redirected to {page.url}"
                print(f"✓ Login successful! Redirected to: {page.url}")
            else:
                report["steps"].append({
                    "step": 7,
                    "description": "Check login result",
                    "success": False,
                    "redirected_to_dashboard": False,
                    "final_url": page.url,
                    "error_messages": errors_found
                })
                report["final_status"] = f"FAILED: Login did not redirect to dashboard. Final URL: {page.url}"
                if errors_found:
                    report["final_status"] += f". Errors: {', '.join(errors_found)}"
                print(f"✗ Login failed. Final URL: {page.url}")
                if errors_found:
                    print(f"Error messages: {errors_found}")

            # Wait a bit more to see final state
            page.wait_for_timeout(2000)

        except Exception as e:
            print(f"\n❌ Exception occurred: {str(e)}")
            report["final_status"] = f"ERROR: {str(e)}"
            page.screenshot(path=f"{screenshots_dir}/error_state.png")

        finally:
            # Close browser
            context.close()
            browser.close()

    return report

if __name__ == "__main__":
    print("=" * 80)
    print("QA TEAM PORTAL - LOGIN FLOW TEST")
    print("=" * 80)

    report = test_login_flow()

    # Save report to JSON
    report_path = "/Users/prasad/Documents/projects/EvokeQOne/login_test_report.json"
    with open(report_path, 'w') as f:
        json.dump(report, indent=2, fp=f)

    print("\n" + "=" * 80)
    print("TEST REPORT SUMMARY")
    print("=" * 80)

    print(f"\nTimestamp: {report['timestamp']}")
    print(f"\nFinal Status: {report['final_status']}")

    print(f"\n📝 Steps Completed: {len(report['steps'])}")
    for step in report['steps']:
        status = "✓" if step['success'] else "✗"
        print(f"  {status} Step {step['step']}: {step['description']}")
        if not step['success'] and 'error' in step:
            print(f"     Error: {step['error']}")

    print(f"\n🌐 Network Requests: {len([r for r in report['network_requests'] if r['type'] == 'request'])}")
    for req in report['network_requests']:
        if req['type'] == 'request':
            print(f"  → {req['method']} {req['url']}")
        elif req['type'] == 'response':
            print(f"  ← {req['status']} {req['url']}")
            if 'body' in req and req['body']:
                print(f"     Body: {req['body']}")

    if report['console_errors']:
        print(f"\n⚠️  Console Errors: {len(report['console_errors'])}")
        for error in report['console_errors']:
            print(f"  {error}")

    print(f"\n📊 Full report saved to: {report_path}")
    print(f"📸 Screenshots saved to: /Users/prasad/Documents/projects/EvokeQOne/test_screenshots/")
    print("=" * 80)
