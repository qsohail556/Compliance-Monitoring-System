import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from agents.transaction_agent import TransactionAgent
from agents.communication_agent import CommunicationAgent
from agents.regulatory_agent import RegulatoryAgent

print("=" * 60)
print("COMPLIANCE MONITORING SYSTEM - AUTOMATED TESTING")
print("=" * 60)

passed = 0
failed = 0

# --------------------------------------------------
# TRANSACTION AGENT TESTS
# --------------------------------------------------

transaction_agent = TransactionAgent()

transaction_tests = [
    {
        "name": "Large Transaction",
        "input": {
            "amount": 1500000,
            "country": "India"
        },
        "expected": "High"
    },
    {
        "name": "Critical Transaction",
        "input": {
            "amount": 1500000,
            "country": "Iran"
        },
        "expected": "Critical"
    },
    {
        "name": "Low Risk Transaction",
        "input": {
            "amount": 5000,
            "country": "India"
        },
        "expected": "Low"
    }
]

print("\nTRANSACTION AGENT TESTS")

for test in transaction_tests:

    result = transaction_agent.analyze(test["input"])

    if result["risk"] == test["expected"]:
        print(f"✅ PASS - {test['name']}")
        passed += 1
    else:
        print(f"❌ FAIL - {test['name']}")
        print(f"Expected: {test['expected']}")
        print(f"Actual: {result['risk']}")
        failed += 1


# --------------------------------------------------
# COMMUNICATION AGENT TESTS
# --------------------------------------------------

communication_agent = CommunicationAgent()

communication_tests = [
    {
        "name": "Audit Message",
        "input": "Please delete these records before the audit.",
        "expected": "Medium"
    },
    {
        "name": "Confidential Message",
        "input": "Keep this confidential.",
        "expected": "Medium"
    },
    {
        "name": "Normal Email",
        "input": "Hello team, meeting at 5 PM.",
        "expected": "Low"
    }
]

print("\nCOMMUNICATION AGENT TESTS")

for test in communication_tests:

    result = communication_agent.analyze(test["input"])

    if result["risk"] == test["expected"]:
        print(f"✅ PASS - {test['name']}")
        passed += 1
    else:
        print(f"❌ FAIL - {test['name']}")
        print(f"Expected: {test['expected']}")
        print(f"Actual: {result['risk']}")
        failed += 1


# --------------------------------------------------
# REGULATORY AGENT TESTS
# --------------------------------------------------

regulatory_agent = RegulatoryAgent()

regulatory_tests = [
    {
        "name": "AML Rule",
        "input": {
            "title": "New AML Reporting Requirements"
        },
        "expected": "High"
    },
    {
        "name": "KYC Rule",
        "input": {
            "title": "Updated KYC Verification Rules"
        },
        "expected": "Medium"
    },
    {
        "name": "Money Laundering Rule",
        "input": {
            "title": "Money Laundering Prevention Circular"
        },
        "expected": "Critical"
    }
]

print("\nREGULATORY AGENT TESTS")

for test in regulatory_tests:

    result = regulatory_agent.analyze_update(test["input"])

    if result["priority"] == test["expected"]:
        print(f"✅ PASS - {test['name']}")
        passed += 1
    else:
        print(f"❌ FAIL - {test['name']}")
        print(f"Expected: {test['expected']}")
        print(f"Actual: {result['priority']}")
        failed += 1


# --------------------------------------------------
# FINAL REPORT
# --------------------------------------------------

print("\n" + "=" * 60)
print("TEST EXECUTION SUMMARY")
print("=" * 60)

total = passed + failed

print(f"Total Tests  : {total}")
print(f"Passed Tests : {passed}")
print(f"Failed Tests : {failed}")

success_rate = (passed / total) * 100

print(f"Success Rate : {success_rate:.2f}%")

if failed == 0:
    print("\n🎉 ALL TESTS PASSED")
else:
    print("\n⚠️ SOME TESTS FAILED")

print("=" * 60)