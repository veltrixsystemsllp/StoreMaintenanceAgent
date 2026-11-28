from crewai import Agent, Crew, Process, Task

from app.llm import llm
from app.tools import order_lookup, policy_lookup


def run_ticket(order_id: str, ticket: str) -> str:
    triage = Agent(
        role="Ticket Triage Agent",
        goal="Classify the ticket (delivery delay, damaged, missing, return, refund) and set priority and sentiment",
        backstory="Experienced support lead who routes tickets accurately.",
        llm=llm,
    )
    investigator = Agent(
        role="Order Investigator",
        goal="Retrieve the real order and shipment facts for the ticket",
        backstory="Logistics analyst who never guesses; relies only on order system data.",
        tools=[order_lookup],
        llm=llm,
    )
    resolution = Agent(
        role="Resolution Policy Agent",
        goal="Decide the correct resolution (refund, replace, credit, decline) strictly per policy",
        backstory="Policy specialist who applies rules consistently and flags cases needing human approval.",
        tools=[policy_lookup],
        llm=llm,
    )
    writer = Agent(
        role="Customer Response Writer",
        goal="Write a clear, empathetic reply to the customer with the decision and next steps",
        backstory="Customer-care communicator with a warm, concise tone.",
        llm=llm,
    )

    t1 = Task(
        description="Ticket for order {order_id}: {ticket}\nClassify category, priority and customer sentiment.",
        expected_output="Category, priority, sentiment.",
        agent=triage,
    )
    t2 = Task(
        description="Look up order {order_id} and summarize the facts relevant to the ticket.",
        expected_output="Order status, dates, item, price, carrier, tracking, delays.",
        agent=investigator,
        context=[t1],
    )
    t3 = Task(
        description="Using the triage and order facts, check policy and decide the resolution. State if human approval is required.",
        expected_output="Decision, reasoning, amount, human_approval_required (yes/no).",
        agent=resolution,
        context=[t1, t2],
    )
    t4 = Task(
        description="Write the final customer email based on the decision. Do not promise anything beyond the decision.",
        expected_output="A short customer-ready email.",
        agent=writer,
        context=[t1, t2, t3],
    )

    crew = Crew(
        agents=[triage, investigator, resolution, writer],
        tasks=[t1, t2, t3, t4],
        process=Process.sequential,
    )
    return str(crew.kickoff(inputs={"order_id": order_id, "ticket": ticket}))
