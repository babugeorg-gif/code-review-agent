from app.llm import CodeReviewLLM

reviewer = CodeReviewLLM()

code = """
def add(a,b):
 return a+b
"""

review = reviewer.review_code(code)

print(review)