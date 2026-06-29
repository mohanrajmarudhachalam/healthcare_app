#!/usr/bin/env python3
"""
Focused test for phone-matching endpoints after _phone_query() fix.
Tests only GET /api/bookings?phone= and PATCH /api/bookings/{id}/cancel?phone=
"""

import requests
import sys
from urllib.parse import quote_plus

# Read base URL from frontend/.env
with open("/app/frontend/.env") as f:
    for line in f:
        if line.startswith("REACT_APP_BACKEND_URL="):
            BASE_URL = line.split("=", 1)[1].strip() + "/api"
            break

print(f"🔗 Testing against: {BASE_URL}\n")

# Test counters
passed = 0
failed = 0
test_results = []


def test(name, condition, details=""):
    global passed, failed
    if condition:
        passed += 1
        print(f"✅ {name}")
        test_results.append({"name": name, "status": "PASS", "details": details})
    else:
        failed += 1
        print(f"❌ {name}")
        if details:
            print(f"   {details}")
        test_results.append({"name": name, "status": "FAIL", "details": details})


print("=" * 80)
print("TEST 1: GET /api/bookings?phone= with multiple phone format variations")
print("=" * 80)

# 1a. Create a booking with phone "+91 98765 43210" and service_id="gp"
print("\n1a. Creating booking with phone '+91 98765 43210' and service_id='gp'...")
create_payload = {
    "service_id": "gp",
    "date": "2025-06-15",
    "slot": "10:00 AM - 10:30 AM",
    "name": "Rajesh Kumar",
    "phone": "+91 98765 43210",
    "address": "123 MG Road, Bangalore, Karnataka 560001"
}

try:
    r = requests.post(f"{BASE_URL}/bookings", json=create_payload, timeout=10)
    if r.status_code == 200:
        booking = r.json()
        booking_id = booking["id"]
        stored_phone = booking["phone"]
        print(f"   ✓ Booking created: ID={booking_id}, stored_phone={stored_phone}")
        test("Create booking with formatted phone", True, f"ID={booking_id}, phone={stored_phone}")
    else:
        print(f"   ✗ Failed to create booking: {r.status_code} {r.text}")
        test("Create booking with formatted phone", False, f"Status {r.status_code}: {r.text}")
        sys.exit(1)
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("Create booking with formatted phone", False, str(e))
    sys.exit(1)

# 1b. GET /api/bookings?phone=9876543210 (without country code)
print("\n1b. GET /api/bookings?phone=9876543210 (without country code)...")
try:
    r = requests.get(f"{BASE_URL}/bookings?phone=9876543210", timeout=10)
    if r.status_code == 200:
        bookings = r.json()
        found = any(b["id"] == booking_id for b in bookings)
        if found:
            print(f"   ✓ Found booking {booking_id} in results (count={len(bookings)})")
            test("GET bookings with phone=9876543210", True, f"Found booking in {len(bookings)} results")
        else:
            print(f"   ✗ Booking {booking_id} NOT found in results (count={len(bookings)})")
            print(f"   Returned IDs: {[b['id'] for b in bookings]}")
            test("GET bookings with phone=9876543210", False, f"Booking {booking_id} not in results")
    else:
        print(f"   ✗ Request failed: {r.status_code} {r.text}")
        test("GET bookings with phone=9876543210", False, f"Status {r.status_code}")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("GET bookings with phone=9876543210", False, str(e))

# 1c. GET /api/bookings?phone=%2B91%2098765%2043210 (URL-encoded formatted phone)
print("\n1c. GET /api/bookings?phone=%2B91%2098765%2043210 (URL-encoded formatted)...")
encoded_phone = quote_plus("+91 98765 43210")
try:
    r = requests.get(f"{BASE_URL}/bookings?phone={encoded_phone}", timeout=10)
    if r.status_code == 200:
        bookings = r.json()
        found = any(b["id"] == booking_id for b in bookings)
        if found:
            print(f"   ✓ Found booking {booking_id} in results (count={len(bookings)})")
            test("GET bookings with phone=%2B91%2098765%2043210", True, f"Found booking in {len(bookings)} results")
        else:
            print(f"   ✗ Booking {booking_id} NOT found in results (count={len(bookings)})")
            test("GET bookings with phone=%2B91%2098765%2043210", False, f"Booking {booking_id} not in results")
    else:
        print(f"   ✗ Request failed: {r.status_code} {r.text}")
        test("GET bookings with phone=%2B91%2098765%2043210", False, f"Status {r.status_code}")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("GET bookings with phone=%2B91%2098765%2043210", False, str(e))

# 1d. GET /api/bookings?phone=919876543210 (with country code, no formatting)
print("\n1d. GET /api/bookings?phone=919876543210 (with country code, no formatting)...")
try:
    r = requests.get(f"{BASE_URL}/bookings?phone=919876543210", timeout=10)
    if r.status_code == 200:
        bookings = r.json()
        found = any(b["id"] == booking_id for b in bookings)
        if found:
            print(f"   ✓ Found booking {booking_id} in results (count={len(bookings)})")
            test("GET bookings with phone=919876543210", True, f"Found booking in {len(bookings)} results")
        else:
            print(f"   ✗ Booking {booking_id} NOT found in results (count={len(bookings)})")
            test("GET bookings with phone=919876543210", False, f"Booking {booking_id} not in results")
    else:
        print(f"   ✗ Request failed: {r.status_code} {r.text}")
        test("GET bookings with phone=919876543210", False, f"Status {r.status_code}")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("GET bookings with phone=919876543210", False, str(e))

# 1e. GET /api/bookings?phone=1112223333 (different last-10 digits)
print("\n1e. GET /api/bookings?phone=1112223333 (different phone, should NOT find booking)...")
try:
    r = requests.get(f"{BASE_URL}/bookings?phone=1112223333", timeout=10)
    if r.status_code == 200:
        bookings = r.json()
        found = any(b["id"] == booking_id for b in bookings)
        if not found:
            print(f"   ✓ Correctly did NOT find booking {booking_id} (count={len(bookings)})")
            test("GET bookings with phone=1112223333 (should NOT find)", True, f"Correctly excluded booking")
        else:
            print(f"   ✗ Incorrectly found booking {booking_id} in results")
            test("GET bookings with phone=1112223333 (should NOT find)", False, f"Booking should not be in results")
    else:
        print(f"   ✗ Request failed: {r.status_code} {r.text}")
        test("GET bookings with phone=1112223333 (should NOT find)", False, f"Status {r.status_code}")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("GET bookings with phone=1112223333 (should NOT find)", False, str(e))

print("\n" + "=" * 80)
print("TEST 2: PATCH /api/bookings/{id}/cancel?phone= with phone variations")
print("=" * 80)

# 2a. PATCH with wrong phone (0000000000) -> expect 403
print(f"\n2a. PATCH /api/bookings/{booking_id}/cancel?phone=0000000000 (wrong phone, expect 403)...")
try:
    r = requests.patch(f"{BASE_URL}/bookings/{booking_id}/cancel?phone=0000000000", timeout=10)
    if r.status_code == 403:
        print(f"   ✓ Correctly rejected with 403")
        test("Cancel with wrong phone returns 403", True, "Correctly rejected")
    else:
        print(f"   ✗ Expected 403, got {r.status_code}: {r.text}")
        test("Cancel with wrong phone returns 403", False, f"Got {r.status_code} instead of 403")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("Cancel with wrong phone returns 403", False, str(e))

# 2b. PATCH with correct phone (9876543210) -> expect 200 with status=cancelled
print(f"\n2b. PATCH /api/bookings/{booking_id}/cancel?phone=9876543210 (correct phone, expect 200)...")
try:
    r = requests.patch(f"{BASE_URL}/bookings/{booking_id}/cancel?phone=9876543210", timeout=10)
    if r.status_code == 200:
        result = r.json()
        if result.get("status") == "cancelled":
            print(f"   ✓ Successfully cancelled, status={result['status']}")
            test("Cancel with phone=9876543210 returns 200", True, f"Status changed to cancelled")
        else:
            print(f"   ✗ Status is {result.get('status')}, expected 'cancelled'")
            test("Cancel with phone=9876543210 returns 200", False, f"Status is {result.get('status')}")
    else:
        print(f"   ✗ Expected 200, got {r.status_code}: {r.text}")
        test("Cancel with phone=9876543210 returns 200", False, f"Got {r.status_code} instead of 200")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("Cancel with phone=9876543210 returns 200", False, str(e))

# 2c. PATCH with alternate phone format (919876543210) -> expect 200 (already cancelled is fine)
print(f"\n2c. PATCH /api/bookings/{booking_id}/cancel?phone=919876543210 (re-attempt, expect 200)...")
try:
    r = requests.patch(f"{BASE_URL}/bookings/{booking_id}/cancel?phone=919876543210", timeout=10)
    if r.status_code == 200:
        result = r.json()
        if result.get("status") == "cancelled":
            print(f"   ✓ Re-cancel successful, status still 'cancelled'")
            test("Re-cancel with phone=919876543210 returns 200", True, "Status remains cancelled")
        else:
            print(f"   ✗ Status is {result.get('status')}, expected 'cancelled'")
            test("Re-cancel with phone=919876543210 returns 200", False, f"Status is {result.get('status')}")
    else:
        print(f"   ✗ Expected 200, got {r.status_code}: {r.text}")
        test("Re-cancel with phone=919876543210 returns 200", False, f"Got {r.status_code} instead of 200")
except Exception as e:
    print(f"   ✗ Exception: {e}")
    test("Re-cancel with phone=919876543210 returns 200", False, str(e))

# Summary
print("\n" + "=" * 80)
print("TEST SUMMARY")
print("=" * 80)
print(f"✅ Passed: {passed}")
print(f"❌ Failed: {failed}")
print(f"📊 Total:  {passed + failed}")
print(f"📈 Pass Rate: {100 * passed // (passed + failed) if (passed + failed) > 0 else 0}%")

if failed > 0:
    print("\n❌ FAILED TESTS:")
    for result in test_results:
        if result["status"] == "FAIL":
            print(f"   - {result['name']}: {result['details']}")
    sys.exit(1)
else:
    print("\n🎉 ALL TESTS PASSED!")
    sys.exit(0)
