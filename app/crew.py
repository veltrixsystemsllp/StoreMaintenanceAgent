from crewai import Agent, Crew, Process, Task

from app.llm import llm


def run_ticket(store_id: str, ticket: str, store_facts: str, policy: str) -> str:
    triage = Agent(
        role="Maintenance Ticket Triage Agent",
        goal="Classify the store maintenance ticket (food safety, life safety, leak, HVAC, lighting, doors, POS, cosmetic) and set priority and urgency",
        backstory="Experienced Tesco facilities desk lead who routes maintenance tickets accurately.",
        llm=llm,
        allow_delegation=False,
    )
    investigator = Agent(
        role="Store Asset Investigator",
        goal="Summarize the provided store and asset register facts that matter for the ticket",
        backstory="Facilities analyst who only uses the provided store register data and never invents assets.",
        llm=llm,
        allow_delegation=False,
    )
    resolution = Agent(
        role="Maintenance Policy Agent",
        goal="Decide dispatch priority, SLA hours, engineer type, stock/bay actions, and whether human approval is required — strictly per the provided policy",
        backstory="Maintenance policy specialist who applies SLA rules consistently and flags high-cost jobs for approval.",
        llm=llm,
        allow_delegation=False,
    )
    writer = Agent(
        role="Store Response Writer",
        goal="Write a clear reply to the store manager with the decision, SLA, and next steps",
        backstory="Facilities communicator who is concise, operational, and never promises beyond the approved decision.",
        llm=llm,
        allow_delegation=False,
    )

    t1 = Task(
        description=(
            "Maintenance ticket for store {store_id}: {ticket}\n"
            "Classify category, priority (P1-P4), and urgency. Note any food or life safety risk."
        ),
        expected_output="Category, priority, urgency, safety flags.",
        agent=triage,
    )
    t2 = Task(
        description=(
            "Ticket for store {store_id}: {ticket}\n\n"
            "Store register data (use only this; do not invent facts):\n{store_facts}\n\n"
            "Summarize store format, region, hours, contact, and asset status relevant to the ticket."
        ),
        expected_output="Store facts and matching asset details.",
        agent=investigator,
        context=[t1],
    )
    t3 = Task(
        description=(
            "Using the triage and store/asset facts, apply this policy and decide the work order.\n\n"
            "Policy:\n{policy}\n\n"
            "Decide: SLA hours, dispatch type, temporary controls (stock move, bay close, wet floor), "
            "and whether human approval is required."
        ),
        expected_output="Decision, SLA, actions, estimated cost band if relevant, human_approval_required (yes/no).",
        agent=resolution,
        context=[t1, t2],
    )
    t4 = Task(
        description=(
            "Write the final reply to the store manager based on the decision. "
            "Keep it under 1200 characters. Include store ID, what will happen next, SLA, "
            "and any actions the store must take now. Do not promise anything beyond the decision."
        ),
        expected_output="A short store-manager-ready email under 1200 characters.",
        agent=writer,
        context=[t1, t2, t3],
    )

    crew = Crew(
        agents=[triage, investigator, resolution, writer],
        tasks=[t1, t2, t3, t4],
        process=Process.sequential,
    )
    return str(
        crew.kickoff(
            inputs={
                "store_id": store_id,
                "ticket": ticket,
                "store_facts": store_facts,
                "policy": policy,
            }
        )
    )
