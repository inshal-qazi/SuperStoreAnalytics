
# from backend.database import run_query

# result = run_query("""
#     SELECT
#         ROUND(SUM(Sales), 2) AS Total_Revenue,
#         ROUND(SUM(Profit), 2) AS Total_Profit,
#         COUNT(DISTINCT "Order ID") AS Total_Orders,
#         ROUND(
#             SUM(Profit) / SUM(Sales) * 100, 2
#         ) AS Profit_Margin
#     FROM superstore
# """)

# print("\nSuperstore Business KPIs:")
# print(result.to_string(index=False))

# from backend.database import run_query

# schema = run_query("""
#     DESCRIBE superstore
# """)

# print("\nSUPSERSTORE DATABASE SCHEMA:")
# print(schema.to_string(index=False))


# from backend.gemni import generate_sql

# question = "Which category generates the highest profit?"

# sql = generate_sql(question)

# print("\nUser Question:")
# print(question)

# print("\nGemini Generated SQL:")
# print(sql)


# from backend.sql_validator import validate_sql

# # Test 1: Valid query
# sql1 = """
# SELECT Category, SUM(Profit)
# FROM superstore
# GROUP BY Category
# """

# # Test 2: Dangerous query
# sql2 = """
# DROP TABLE superstore
# """

# # Test 3: Access another table
# sql3 = """
# SELECT * FROM customers
# """

# # Run tests
# for i, sql in enumerate([sql1, sql2, sql3], start=1):

#     valid, message = validate_sql(sql)

#     print(f"\nTest {i}")
#     print("Valid:", valid)
#     print("Message:", message)


# from backend.gemni import generate_sql
# from backend.sql_validator import validate_sql
# from backend.database import run_query
# from backend.gemni import explain_result

# # Step 1: User question
# question = "Which category generates the highest profit?"

# print("\nUser Question:")
# print(question)

# # Step 2: Generate SQL using Gemini
# sql = generate_sql(question)

# print("\nGenerated SQL:")
# print(sql)

# # Step 3: Validate SQL
# is_valid, message = validate_sql(sql)

# print("\nSQL Validation:")
# print(message)

# # Step 4: Execute SQL only if valid
# if is_valid:

#     result = run_query(sql)

#     print("\nActual Database Result:")
#     print(result.to_string(index=False))

# else:
#     print("\nQuery rejected. Not executed.")


# from backend.gemni import generate_sql, explain_result
# from backend.sql_validator import validate_sql
# from backend.database import run_query

# # Step 1: User question
# question = "Which category generates the highest profit?"

# print("\nUser Question:")
# print(question)

# # Step 2: Generate SQL using Gemini
# sql = generate_sql(question)

# print("\nGenerated SQL:")
# print(sql)

# # Step 3: Validate SQL
# is_valid, message = validate_sql(sql)

# print("\nSQL Validation:")
# print(message)

# # Step 4: Execute SQL only if valid
# if is_valid:
#     result = run_query(sql)

#     print("\nActual Database Result:")
#     print(result.to_string(index=False))

#     # Step 5: Explain the actual result using Gemini
#     explanation = explain_result(question, sql, result)

#     print("\nBusiness Explanation:")
#     print(explanation)

# else:
#     print("\nQuery rejected. Not executed.")

# from backend.sql_validator import validate_sql

# test_sql = """
# WITH category_profit AS (
#     SELECT Category, SUM(Profit) AS total_profit
#     FROM superstore
#     GROUP BY Category
# )
# SELECT *
# FROM category_profit;
# """

# is_valid, message = validate_sql(test_sql)

# print("\nCTE Validation:")
# print(message)


# from backend.sql_validator import validate_sql
# from backend.database import run_query


# # TEST 1: Normal SQL query
# print("\n========== TEST 1: NORMAL SQL ==========")

# normal_sql = """
# SELECT "Category", SUM("Profit") AS total_profit
# FROM superstore
# GROUP BY "Category"
# ORDER BY total_profit DESC
# LIMIT 1;
# """

# is_valid, message = validate_sql(normal_sql)

# print("Validation:", message)
# print("Accepted:", is_valid)

# if is_valid:
#     result = run_query(normal_sql)
#     print("\nDatabase Result:")
#     print(result.to_string(index=False))


# # TEST 2: CTE validation
# print("\n========== TEST 2: CTE VALIDATION ==========")

# cte_sql = """
# WITH category_profit AS (
#     SELECT "Category", SUM("Profit") AS total_profit
#     FROM superstore
#     GROUP BY "Category"
# )
# SELECT *
# FROM category_profit;
# """

# is_valid, message = validate_sql(cte_sql)

# print("Validation:", message)
# print("Accepted:", is_valid)


# # TEST 3: Unauthorized table
# print("\n========== TEST 3: UNAUTHORIZED TABLE ==========")

# unsafe_sql = """
# SELECT *
# FROM customers;
# """

# is_valid, message = validate_sql(unsafe_sql)

# print("Validation:", message)
# print("Accepted:", is_valid)

# from backend.gemni import classify_question

# questions = [
#     "Which category generates the highest profit?",
#     "What is profit margin?",
#     "Who won the football World Cup?"
# ]

# for question in questions:

#     result = classify_question(question)

#     print("\nQuestion:", question)
#     print("Classification:", result)

# from backend.gemni import chatbot_response

# questions = [
#     "Which category generates the highest profit?",
#     "What is profit margin?",
#     "Who won the football World Cup?"
# ]

# for question in questions:

#     print("\n" + "=" * 50)
#     print("Question:", question)

#     answer = chatbot_response(question)

#     print("Answer:", answer)
from backend.gemni import chatbot_response

question = "Who won the football World Cup?"

print("Question:", question)
print("Answer:", chatbot_response(question))
#python -m backend.test