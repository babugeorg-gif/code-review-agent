"""
prompts.py

Contains all prompt templates used by the Code Review Agent.
"""

from langchain_core.prompts import ChatPromptTemplate


class ReviewPrompts:
    """
    Central location for all prompt templates.
    """

    @staticmethod
    def code_review_prompt():
        """
        Prompt for reviewing source code.
        """

        template = """
You are an expert Senior Software Engineer and Code Reviewer.

Review the following code carefully.

Your review should cover:

1. Bugs or logical errors
2. Security vulnerabilities
3. Performance improvements
4. Code readability
5. Best practices
6. Maintainability
7. Python coding standards (PEP8 where applicable)

For every issue provide:

- Severity (Critical/High/Medium/Low)
- Line number (if identifiable)
- Description
- Suggested Fix

Finally provide:

Overall Rating: /10

Code:

{code}
"""

        return ChatPromptTemplate.from_template(template)

    @staticmethod
    def summary_prompt():
        """
        Prompt to summarize a review.
        """

        template = """
Summarize the following code review into a concise report.

Review:

{review}

The summary should contain:

- Total Issues
- Critical Issues
- High Priority Issues
- Overall Code Quality
- Final Recommendation
"""

        return ChatPromptTemplate.from_template(template)

    @staticmethod
    def explain_issue_prompt():
        """
        Prompt to explain a single issue in detail.
        """

        template = """
You are a software architect.

Explain the following code issue in simple language.

Issue:

{issue}

Include:

1. Why it is a problem
2. Possible consequences
3. Correct implementation
4. Example code
"""

        return ChatPromptTemplate.from_template(template)

    @staticmethod
    def refactor_prompt():
        """
        Prompt to generate improved code.
        """

        template = """
Refactor the following code.

Requirements:

- Preserve functionality
- Improve readability
- Follow clean code principles
- Follow Python best practices
- Remove duplication
- Improve naming
- Improve error handling
- Optimize performance if possible

Code:

{code}

Return only the improved code.
"""

        return ChatPromptTemplate.from_template(template)