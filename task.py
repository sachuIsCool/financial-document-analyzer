## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, FinancialDocumentTool

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Analyze the financial document provided by the user: {query}\n\
Read the document carefully and extract key financial metrics including revenue, profit margins, debt ratios, and cash flow.\n\
Search for relevant market context and industry benchmarks to provide accurate analysis.\n\
Provide detailed insights on the company's financial health and performance trends.",

    expected_output="""A comprehensive financial analysis report including:
- Key financial metrics and their interpretation
- Company financial health assessment
- Performance trends and comparisons to industry standards
- Clear, factual analysis with supporting data
- Professional formatting with relevant financial terminology""",

    agent=financial_analyst,
    tools=[search_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Based on the financial analysis of {query}, provide suitable investment recommendations.\n\
Consider the company's financial position, growth prospects, and risk profile.\n\
Recommend investment strategies that align with typical investor risk profiles.\n\
Support recommendations with specific financial metrics and analysis.",

    expected_output="""Professional investment recommendations including:
- Suitable investment opportunities based on financial analysis
- Risk-adjusted return expectations
- Asset allocation suggestions where appropriate
- Clear rationale for each recommendation backed by financial data
- Alignment with standard investment best practices""",

    agent=investment_advisor,
    tools=[search_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Conduct a comprehensive risk assessment for {query}.\n\
Analyze financial risks including liquidity risk, solvency risk, market risk, and operational risk.\n\
Identify key risk factors from the financial document and market conditions.\n\
Provide practical risk management recommendations.",

    expected_output="""Detailed risk assessment including:
- Identification of major financial and operational risks
- Risk quantification where possible (ratios, metrics)
- Risk mitigation strategies aligned with best practices
- Regulatory and compliance considerations
- Clear recommendations for risk management""",

    agent=risk_assessor,
    tools=[search_tool],
    async_execution=False,
)

    
verification = Task(
    description="Verify that the provided document is a legitimate financial document for analysis.\n\
Check for proper financial document structure and key financial statements.\n\
Ensure the document contains verifiable financial information.\n\
Flag any concerns about document authenticity or completeness.",

    expected_output="""Verification report including:
- Confirmation of document type and legitimacy
- Assessment of document completeness
- List of financial statements present
- Any concerns or limitations noted
- Recommendation for proceeding with analysis""",

    agent=verifier,
    tools=[search_tool],
    async_execution=False
)