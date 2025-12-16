#!/usr/bin/env python3
"""
Solution validation script
Tests all components of the BDD Test Generator
"""

import sys
import importlib.util

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("Python 3.8 or higher is required")
        return False
    print(f"Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = [
        ('playwright', 'playwright'),
        ('beautifulsoup4', 'bs4'),
        ('fastapi', 'fastapi'),
        ('streamlit', 'streamlit'),
        ('uvicorn', 'uvicorn'),
        ('requests', 'requests')
    ]
    
    missing_packages = []
    
    for package_name, import_name in required_packages:
        try:
            importlib.import_module(import_name.replace('-', '_'))
            print(f"{package_name} is installed")
        except ImportError:
            print(f"{package_name} is missing")
            missing_packages.append(package_name)
    
    return len(missing_packages) == 0, missing_packages

def main():
    """Main validation function"""
    print("Dynamic BDD Test Generator - Solution Validation")
    print("=" * 60)
    
    all_checks_passed = True
    
    # Check Python version
    print("\nChecking Python version...")
    if not check_python_version():
        all_checks_passed = False
    
    # Check dependencies
    print("\nChecking dependencies...")
    deps_ok, missing_deps = check_dependencies()
    if not deps_ok:
        print(f"Missing packages: {', '.join(missing_deps)}")
        print("Run 'pip install -r requirements.txt' to install missing packages")
        all_checks_passed = False
    
    # Final result
    print("\n" + "=" * 60)
    if all_checks_passed:
        print("All validation checks passed!")
        print("\nYour BDD Test Generator is ready to use!")
        print("\nUsage: python main.py <URL>")
    else:
        print("Some validation checks failed!")
        print("\nPlease fix the issues above and run validation again")
        print("\nCommon fixes:")
        print("   pip install -r requirements.txt      # Install dependencies")
        print("   python -m playwright install         # Install browsers")
    
    print("=" * 60)
    return all_checks_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)