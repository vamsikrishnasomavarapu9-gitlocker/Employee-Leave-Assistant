from mcp.server.fastmcp import FastMCP
from datetime import datetime
from typing import Dict, List

#In-mortal: This is a simple MCP server for an HR Leave Assistant. It allows employees to check their leave balance, apply for leave, and view their leave history. The data is stored in-memory for demonstration purposes.
employee_leaves = {
    "John Smith": {"balance": 15, "history": ["2024-12-20", "2025-01-01"]},
    "Jane Doe": {"balance": 10, "history": ["2026-02-15"]},
    "Bob Johnson": {"balance": 18, "history": []} 
}


# Initialize MCP server
mcp = FastMCP("HR Leave Assistant")

# --- Mock Database ---
leave_balance: Dict[str, int] = {
    "JOHN SMITH": 15,
    "JANE DOE": 10,
    "BOB JOHNSON": 18
}

leave_history: Dict[str, List[Dict]] = {
    "JOHN SMITH": [],
    "JANE DOE": [],
    "BOB JOHNSON": []
}


# --- Tools ---

@mcp.tool()
def get_leave_balance(employee_name: str) -> str:
    """Get remaining leave balance for an employee."""
    employee_name = employee_name.upper()

    if employee_name not in leave_balance:
        return f"Employee '{employee_name}' not found."

    balance = leave_balance[employee_name]
    return f"{employee_name.capitalize()} has {balance} leave days remaining."


@mcp.tool()
def apply_leave(employee_name: str, days: int, reason: str) -> str:
    """Apply leave for specific dates (e.g., 2024-12-20 to 2024-12-22)."""
    employee_name = employee_name.upper()

    if employee_name not in leave_balance:
        return f"Employee '{employee_name}' not found."

    if days <= 0:
        return "Leave days must be greater than 0."

    if leave_balance[employee_name] < days:
        return f"Insufficient leave balance. Available: {leave_balance[employee_name]} days."

    # Deduct leave
    leave_balance[employee_name] -= days

    # Record history
    leave_history[employee_name].append({
        "days": days,
        "reason": reason,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return f"Leave approved for {employee_name.capitalize()} for {days} days."


@mcp.tool()
def get_leave_history(employee_name: str) -> str:
    """Get leave history for an employee."""
    employee_name = employee_name.upper()

    if employee_name not in leave_history:
        return f"Employee '{employee_name}' not found."

    history = leave_history[employee_name]

    if not history:
        return f"No leave history for {employee_name.capitalize()}."

    result = f"Leave history for {employee_name.capitalize()}:\n"
    for entry in history:
        result += (
            f"- {entry['date']}: {entry['days']} days "
            f"(Reason: {entry['reason']})\n"
        )

    return result


# --- Run Server ---
if __name__ == "__main__":
    mcp.run()