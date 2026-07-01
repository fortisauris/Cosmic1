#!/usr/bin/env python3
"""
Test runner script for Cosmic1 project.

Run this script to execute all unit tests.
"""
import subprocess
import sys
import os

def run_tests():
    """Run all unit tests using pytest."""
    print("Running Cosmic1 unit tests...")
    print("=" * 50)
    
    # Check if pytest is available
    try:
        import pytest
    except ImportError:
        print("pytest is not installed. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pytest"])
    
    # Run tests with coverage if available
    try:
        import pytest_cov
        cmd = [sys.executable, "-m", "pytest", "--cov=.", "--cov-report=term", "tests/"]
    except ImportError:
        cmd = [sys.executable, "-m", "pytest", "tests/"]
    
    # Run the tests
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    return result.returncode == 0


def run_linting():
    """Run code linting with flake8."""
    print("\nRunning code linting...")
    print("=" * 50)
    
    try:
        import flake8
    except ImportError:
        print("flake8 is not installed. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flake8"])
    
    # Run flake8 on the source code
    cmd = [sys.executable, "-m", "flake8", ".", "--exclude=tests,venv,.venv"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    return result.returncode == 0


def main():
    """Main function to run all checks."""
    print("Cosmic1 Project Test Suite")
    print("=" * 50)
    
    # Run tests
    tests_passed = run_tests()
    
    # Run linting
    linting_passed = run_linting()
    
    # Summary
    print("\n" + "=" * 50)
    print("SUMMARY:")
    print(f"Tests: {'PASS' if tests_passed else 'FAIL'}")
    print(f"Linting: {'PASS' if linting_passed else 'FAIL'}")
    
    if tests_passed and linting_passed:
        print("All checks passed! ✅")
        return 0
    else:
        print("Some checks failed! ❌")
        return 1


if __name__ == '__main__':
    sys.exit(main())