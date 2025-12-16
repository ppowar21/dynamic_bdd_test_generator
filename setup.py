#!/usr/bin/env python3
"""
Setup script for installing Playwright browsers and dependencies
"""

import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n[SETUP] {description}")
    print("=" * 50)
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"[SUCCESS] {description} completed successfully")
        if result.stdout:
            print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Error during {description}")
        print(f"Error: {e}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        return False
    return True

def main():
    """Main setup function"""
    print("Setting up Dynamic BDD Test Generator")
    print("This will install all required dependencies and browsers")
    
    # Install Python dependencies
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        sys.exit(1)
    
    # Install Playwright browsers
    if not run_command("python -m playwright install", "Installing Playwright browsers"):
        sys.exit(1)
    
    print(f"\n{'='*60}")
    print("[SUCCESS] Setup completed successfully!")
    print('='*60)
    print("\nNext steps:")
    print("1. Run validation: python validate_solution.py")
    print("2. Generate BDD tests: python main.py <URL>")
    print("3. Try web interface: streamlit run streamlit_app.py")

if __name__ == "__main__":
    main()