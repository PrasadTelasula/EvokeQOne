#!/bin/bash
# run-all-tests.sh - Comprehensive test runner for QA Team Portal

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "=================================================="
echo "  QA Team Portal - Comprehensive Test Suite"
echo "=================================================="
echo ""

# Initialize exit codes
BACKEND_EXIT=0
FRONTEND_UNIT_EXIT=0
E2E_EXIT=0

# Backend Tests
echo -e "${YELLOW}=== Running Backend Tests ===${NC}"
cd backend

echo "Running pytest with coverage..."
if uv run pytest --cov=app --cov-report=term --cov-report=html -v; then
    echo -e "${GREEN}✓ Backend tests passed${NC}"
else
    echo -e "${RED}✗ Backend tests failed${NC}"
    BACKEND_EXIT=1
fi

echo ""
echo "Backend coverage report: backend/htmlcov/index.html"
echo ""

# Frontend Component Tests
echo -e "${YELLOW}=== Running Frontend Component Tests ===${NC}"
cd ../frontend

echo "Running Vitest with coverage..."
if npm run test:coverage -- --run; then
    echo -e "${GREEN}✓ Frontend component tests passed${NC}"
else
    echo -e "${RED}✗ Frontend component tests failed${NC}"
    FRONTEND_UNIT_EXIT=1
fi

echo ""
echo "Frontend coverage report: frontend/coverage/index.html"
echo ""

# Frontend E2E Tests
echo -e "${YELLOW}=== Running Frontend E2E Tests ===${NC}"

echo "Running Playwright tests..."
if npm run e2e; then
    echo -e "${GREEN}✓ E2E tests passed${NC}"
else
    echo -e "${RED}✗ E2E tests failed${NC}"
    E2E_EXIT=1
fi

echo ""

# Summary
echo "=================================================="
echo "  Test Summary"
echo "=================================================="

if [ $BACKEND_EXIT -eq 0 ]; then
    echo -e "Backend Tests:           ${GREEN}PASSED ✓${NC}"
else
    echo -e "Backend Tests:           ${RED}FAILED ✗${NC}"
fi

if [ $FRONTEND_UNIT_EXIT -eq 0 ]; then
    echo -e "Frontend Component Tests: ${GREEN}PASSED ✓${NC}"
else
    echo -e "Frontend Component Tests: ${RED}FAILED ✗${NC}"
fi

if [ $E2E_EXIT -eq 0 ]; then
    echo -e "E2E Tests:               ${GREEN}PASSED ✓${NC}"
else
    echo -e "E2E Tests:               ${RED}FAILED ✗${NC}"
fi

echo "=================================================="

TOTAL_EXIT=$(($BACKEND_EXIT + $FRONTEND_UNIT_EXIT + $E2E_EXIT))

if [ $TOTAL_EXIT -eq 0 ]; then
    echo -e "${GREEN}All tests passed! ✓${NC}"
    exit 0
else
    echo -e "${RED}Some tests failed. Please review the output above.${NC}"
    exit 1
fi
