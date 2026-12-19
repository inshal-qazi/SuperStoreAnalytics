
import sqlglot
from sqlglot import exp


def validate_sql(sql):

    try:
        # Step 1: Parse SQL using DuckDB dialect
        parsed = sqlglot.parse(sql, read="duckdb")

        # Step 2: Reject empty queries or multiple statements
        if len(parsed) != 1 or parsed[0] is None:
            return False, "Only one SQL statement is allowed."

        query = parsed[0]

        # Step 3: Allow SELECT queries only
        if not isinstance(query, exp.Select):
            return False, "Only SELECT queries are allowed."

        # Step 4: Find all referenced tables
        tables = query.find_all(exp.Table)

        if not tables:
            return False, "Query must reference the superstore view."

        # Step 5: Identify CTE names
        cte_names = {
            cte.alias_or_name.lower()
            for cte in query.find_all(exp.CTE)
        }

        # Step 6: Validate table references
        for table in tables:

            table_name = table.name.lower()

            if table_name != "superstore" and table_name not in cte_names:
                return False, "Access to other tables is not allowed."

        # Step 7: Reject SELECT INTO
        if query.args.get("into"):
            return False, "SELECT INTO is not allowed."

        return True, "SQL query is valid."

    except Exception:
        return False, "Invalid SQL syntax."
