from mcp.server.fastmcp import FastMCP
from datetime import datetime
from typing import Dict, List

#In-mortal: This is a simple MCP server for an HR Leave Assistant. It allows employees to check their leave balance, apply for leave, and view their leave history. The data is stored in-memory for demonstration purposes.
employee_leaves = {
    "JOHN SMITH": {"balance": 15, "history": ["2024-12-20", "2025-01-01"]},
    "CHRIS WILLIAMS": {"balance": 10, "history": ["2026-02-15"]},
    "PAMELA JONES": {"balance": 18, "history": []} 
}


# Initialize MCP server
mcp = FastMCP("HR Leave Assistant")

# --- Mock Database ---
leave_balance: Dict[str, int] = {
    "JOHN SMITH": 15,
    "CHRIS WILLIAMS": 10,
    "PAMELA JONES": 18
}

leave_history: Dict[str, List[Dict]] = {
    "JOHN SMITH": [],
    "CHRIS WILLIAMS": [],
    "PAMELA JONES": []
}

# --- Tools ---

@mcp.tool()
def get_leave_balance(employee_name: str) -> str:
    """Get remaining leave balance for an employee."""
    employee_id = employee_name.lower()

    if employee_id not in leave_balance:
        return f"Employee '{employee_id}' not found."

    balance = leave_balance[employee_id]
    return f"{employee_id.capitalize()} has {balance} leave days remaining."


@mcp.tool()
def apply_leave(employee_name: str, leave_dates: List[str], reason: str) -> str:
    """Apply leave for specific dates (e.g., 2024-12-20 to 2024-12-22)."""
    employee_id = employee_name.lower()

    if employee_id not in leave_balance:
        return f"Employee '{employee_id}' not found."

    # Calculate the number of leave days
    days = len(leave_dates)

    if days <= 0:
        return "Leave days must be greater than 0."

    if leave_balance[employee_id] < days:
        return f"Insufficient leave balance. Available: {leave_balance[employee_id]} days."

    # Deduct leave
    leave_balance[employee_id] -= days

    # Record history
    leave_history[employee_id].append({
        "days": days,
        "reason": reason,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return f"Leave approved for {employee_id.capitalize()} for {days} days."


@mcp.tool()
def get_leave_history(employee_name: str) -> str:
    """Get leave history for an employee."""
    employee_id = employee_name.lower()

    if employee_id not in leave_history:
        return f"Employee '{employee_id}' not found."

    history = leave_history[employee_id]

    if not history:
        return f"No leave history for {employee_id.capitalize()}."

    result = f"Leave history for {employee_id.capitalize()}:\n"
    for entry in history:
        result += (
            f"- {entry['date']}: {entry['days']} days "
            f"(Reason: {entry['reason']})\n"
        )

    return result


# --- Run Server ---
if __name__ == "__main__":
    mcp.run()