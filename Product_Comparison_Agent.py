# GRAPH STRUCTURE:
#
#   START
#     |
#   user_input - Product A, Product B, Intended Usage
#     |
#     +---> compare_price_and_value --------+
#     |                               |
#     +---> compare_features ------+------>  
#     |                               |         |
#     +---> compare_reliabilit ---------+    (conditional)
#                                        /          \
#                                   Winner?         Close All?
#                                     |               |
#                               Recommendation   Detailed Report
#                                     |               |
#                                    END             END
# DEPENDENCIES (same as requirements.txt):
#   langgraph, langchain-openai, python-dotenv, pydantic
#
# =============================================================================

import sys
import operator
import json
from typing import Annotated

from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()

class ProductComparisonState(BaseModel):
    product_a: str =""
    product_b: str =""
    usage: str
    price_comparison: str =""
    feature_comparison: str =""
    reliability_comparison: str =""
    decision: str =""
    final_recommendation: str =""

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)

 # Specialist Node 1
def compare_price_and_value(state: ProductComparisonState):

    prompt = f"""
    Compare the price and value for money of these products.

    Product A: {state.product_a}
    Product B: {state.product_b}

    Intended Usage: {state.usage}

    Evaluate:
    1. Current price
    2. Available offers and discounts
    3. Maintenance costs
    4. Long-term value for money
    5. Overall price-to-value ratio

    Provide a comparison and identify which product
    offers better value.

    Provide 3-5 concise bullet points for each product
    """

    response = llm.invoke(prompt)

    return {
        "price_comparison": response.content
    }

# Specialist Node 2
def compare_features(state: ProductComparisonState):

    prompt = f"""
    Compare the features of these two products.

    Product A: {state.product_a}
    Product B: {state.product_b}

    Intended Usage: {state.usage}

    Evaluate:
    1. Features relevant to the intended usage
    2. Performance
    3. Ease of use
    4. Important technical specifications
    5. Advantages and disadvantages

    Prioritize features based on the user's
    intended usage.

    Provide a detailed comparison and identify
    which product is better for this usage.

    Provide 3-5 concise bullet points for each product
    """

    response = llm.invoke(prompt)

    return {
        "feature_comparison": response.content
    }

# Specialist Node 3
def compare_reliability_and_support(
    state: ProductComparisonState
):

    prompt = f"""
    Compare the reliability and after-sales support
    of these products.

    Product A: {state.product_a}
    Product B: {state.product_b}

    Intended Usage: {state.usage}

    Evaluate:
    1. Build quality
    2. Reliability and durability
    3. Warranty coverage
    4. Customer support
    5. Repair and maintenance availability

    Provide a comparison and identify which product
    is better in terms of reliability and support.

    Provide 3-5 concise bullet points for each product, highlighting
    their respective strengths and weaknesses.
    """

    response = llm.invoke(prompt)

    return {
        "reliability_comparison": response.content
    }

# Decision Node
def make_decision(state: ProductComparisonState):

    prompt = f"""
    You are a product comparison decision evaluator.

    Evaluate the following comparison results.

    Product A: {state.product_a}
    Product B: {state.product_b}

    Intended Usage: {state.usage}

    Price Comparison:
    {state.price_comparison}

    Feature Comparison:
    {state.feature_comparison}

    Reliability Comparison:
    {state.reliability_comparison}

    Decide whether there is a clear winner or
    whether it is a close call.

    Consider the user's intended usage as the
    primary decision factor.

    Rules:
    - CLEAR_WINNER: One product has a meaningful
      overall advantage.
    - CLOSE_CALL: Both products have comparable
      advantages, or available evidence is
      insufficient to establish a winner.

    Return ONLY one of these values:
    CLEAR_WINNER
    CLOSE_CALL
    """

    response = llm.invoke(prompt)

    decision = response.content.strip().upper()

    if "CLEAR_WINNER" in decision:
        decision = "CLEAR_WINNER"
    else:
        decision = "CLOSE_CALL"

    return {
        "decision": decision
    }

# Final Node 1
def clear_winner_recommendation(
    state: ProductComparisonState
):

    prompt = f"""
    Provide a final product recommendation.

    Product A: {state.product_a}
    Product B: {state.product_b}

    Intended Usage: {state.usage}

    Price Analysis:
    {state.price_comparison}

    Feature Analysis:
    {state.feature_comparison}

    Reliability Analysis:
    {state.reliability_comparison}

    One product is a clear winner.

    Provide:
    1. Recommended product
    2. Why it is the winner
    3. Key advantages
    4. Why the other product is less suitable
    5. Final buying recommendation

    Be objective and avoid unsupported claims.
    """

    response = llm.invoke(prompt)

    return {
        "final_recommendation": response.content
    }

# Final Node 2
def detailed_tradeoff_report(
    state: ProductComparisonState
):

    prompt = f"""
    Prepare a detailed trade-off report.

    Product A: {state.product_a}
    Product B: {state.product_b}

    Intended Usage: {state.usage}

    Price Analysis:
    {state.price_comparison}

    Feature Analysis:
    {state.feature_comparison}

    Reliability Analysis:
    {state.reliability_comparison}

    The comparison is a close call.

    Provide:
    1. Advantages of Product A
    2. Advantages of Product B
    3. Price and value differences
    4. Feature differences
    5. Reliability and support differences
    6. Which type of user should choose Product A
    7. Which type of user should choose Product B
    8. Final buying guidance

    Do not force a winner if both products
    have comparable advantages.
    """

    response = llm.invoke(prompt)

    return {
        "final_recommendation": response.content
    }

# Conditional routing function
def route_decision(state: ProductComparisonState):

    if state.decision == "CLEAR_WINNER":
        return "clear_winner"

    return "tradeoff_report"

# Create graph
graph = StateGraph(ProductComparisonState)

# Register nodes
graph.add_node(
    "compare_price_and_value",
    compare_price_and_value
)

graph.add_node(
    "compare_features",
    compare_features
)

graph.add_node(
    "compare_reliability_and_support",
    compare_reliability_and_support
)

graph.add_node(
    "make_decision",
    make_decision
)

graph.add_node(
    "clear_winner_recommendation",
    clear_winner_recommendation
)

graph.add_node(
    "detailed_tradeoff_report",
    detailed_tradeoff_report
)


# Define sequential workflow
graph.add_edge(
    START,
    "compare_price_and_value"
)

graph.add_edge(
    "compare_price_and_value",
    "compare_features"
)

graph.add_edge(
    "compare_features",
    "compare_reliability_and_support"
)

graph.add_edge(
    "compare_reliability_and_support",
    "make_decision"
)


# Conditional edge
graph.add_conditional_edges(
    "make_decision",
    route_decision,
    {
        "clear_winner": "clear_winner_recommendation",
        "tradeoff_report": "detailed_tradeoff_report"
    }
)


# Final edges
graph.add_edge(
    "clear_winner_recommendation",
    END
)

graph.add_edge(
    "detailed_tradeoff_report",
    END
)

# Compile graph
app = graph.compile()

if __name__ == "__main__":
    print("\n========== Execution Started ==========")

    product1 = input("  Product 1: ").strip()

    product2 = input("  Product 2: ").strip()

    usage = input("  Intended Usage: ").strip()

    initial_state = ProductComparisonState(
        product_a=product1,
        product_b=product2,
        usage=usage
    )


    # Execute LangGraph
    result = app.invoke(initial_state)


    # Display results
    print("\n========== PRODUCT COMPARISON ==========")

    print("\nPRICE COMPARISON:")
    print(result["price_comparison"])

    print("\nFEATURE COMPARISON:")
    print(result["feature_comparison"])

    print("\nRELIABILITY COMPARISON:")
    print(result["reliability_comparison"])

    print("\nDECISION:")
    print(result["decision"])

    print("\nFINAL RECOMMENDATION:")
    print(result["final_recommendation"])
