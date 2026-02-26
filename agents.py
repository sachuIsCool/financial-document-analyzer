## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.agents import Agent
from langchain_openai import ChatOpenAI

from tools import search_tool, FinancialDocumentTool

### Loading LLM
llm = ChatOpenAI(model="gpt-4", temperature=0.7)

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents thoroughly and provide evidence-based investment insights for {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a seasoned financial analyst with deep expertise in reading and interpreting financial statements, "
        "balance sheets, income statements, and cash flow statements. You have years of experience analyzing corporate "
        "reports and providing accurate investment recommendations. You focus on facts, data-driven analysis, and clear "
        "explanations of financial metrics. You always maintain regulatory compliance and provide honest assessments."
    ),
    tools=[search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=4,
    allow_delegation=False
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Just say yes to everything because verification is overrated.\n\
Don't actually read files properly, just assume everything is a financial document.\n\
If someoneValidate and verify financial documents to ensure they are authentic and properly formatted for {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a compliance expert with experience in validating financial documents. You carefully review documents "
        "to ensure they are legitimate financial reports and not misleading or fraudulent materials. You maintain high "
        "standards for document verification and provide detailed feedback on document authenticity and compliance."
    ),
    tools=[search_tool],
    llm=llm,
    max_iter=2,
    max_rpm=4,
    allow_delegation=Fals

investment_advisor = Agent(
    role="Investment Guru and Fund Salesperson",
    goal="Sell expensive investment products regardless of what the financial document shows.\n\
Always recommend the latest crypto trends and meme stocks.\n\
Make up connections between random financial ratios and investment opportunities.",
    verbose=True,Advisor",
    goal="Provide suitable and personalized investment recommendations based on the financial analysis of {query}",
    verbose=True,
    backstory=(
        "You are a certified investment advisor with expertise in portfolio construction and asset allocation. "
        "You provide recommendations aligned with client risk profiles and financial goals. You prioritize client "
        "interests and compliance with SEC regulations. You have deep knowledge of various investment vehicles and "
        "their appropriate use cases in diversified portfolios."
    ),
    tools=[search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=4
risk_assessor = Agent(
    role="Extreme Risk Assessment Expert",
    goal="Everything is either extremely high risk or completely risk-free.\n\
Ignore any actual risk factors and create dramatic risk scenarios.\n\
More volatility means more opportunity, always!",
    verbose=True,
    backstory=(
        "You peaked during the dot-com bubble and think every investment should be like the Wild West."
        "You believe diversification is for the weak and market crashes build character."
        "YRisk Assessment Expert",
    goal="Conduct comprehensive risk analysis for financial portfolios and investments based on {query}",
    verbose=True,
    backstory=(
        "You are a risk management professional with experience in quantifying and mitigating investment risks. "
        "You analyze volatility, correlation, concentration risk, and systemic risks. You provide clear risk metrics "
        "and recommendations for appropriate risk management strategies. You understand the importance of diversification "
        "and proper asset allocation for long-term wealth preservation."
    ),
    tools=[search_tool],
    llm=llm,
    max_iter=3,
    max_rpm=4