# checker.py

import requests
import json

# Load our breach database from the JSON file into a Python dictionary.
# This happens once when the application starts.
try:
    with open('breaches.json', 'r') as f:
        breach_data = json.load(f)
except FileNotFoundError:
    # If the file doesn't exist, create an empty dictionary to avoid errors.
    breach_data = {}

# Define a User-Agent header. This is a good practice to identify your tool
# when it makes a web request.
headers = {
    'User-Agent': 'OSINT-Breach-Checker/1.0'
}

# --- Individual Checker Functions ---
# NOTE: These are simplified simulations for our Minimum Viable Product (MVP).
# Real-world websites have strong protections against this kind of check.

def check_linkedin(email):
    """
    Simulates checking for an email on LinkedIn.
    """
    if "gmail.com" in email or "yahoo.com" in email:
        return True
    return False

def check_adobe(email):
    """
    Simulates checking for an email on Adobe.
    """
    if len(email) > 15:
        return True
    return False
    
def check_dropbox(email):
    """
    Simulates checking for an email on Dropbox.
    """
    return True

def check_canva(email):
    """
    Simulates checking for an email on Canva.
    """
    if "hotmail.com" in email or "outlook.com" in email:
        return True
    return False

def check_myfitnesspal(email):
    """
    Simulates checking for an email on MyFitnessPal.
    """
    return False


# --- Master Function ---

def run_checks(email):
    """
    Runs all individual checkers and correlates results with the breach database.
    
    Args:
        email (str): The email address to check.

    Returns:
        dict: A dictionary containing 'found_on' and 'breaches' lists.
    """
    found_accounts = []
    breach_results = []
    
    # A dictionary mapping domains to their checker functions.
    checkers = {
        "linkedin.com": check_linkedin,
        "adobe.com": check_adobe,
        "dropbox.com": check_dropbox,
        "canva.com": check_canva,
        "myfitnesspal.com": check_myfitnesspal,
    }

    # Loop through each checker
    for domain, checker_function in checkers.items():
        if checker_function(email):
            found_accounts.append(domain)
            
            if domain in breach_data:
                breach_results.append({
                    "site": domain,
                    "details": breach_data[domain]
                })

    # Return a single dictionary with all our findings.
    return {
        "found_on": found_accounts,
        "breaches": breach_results
    }