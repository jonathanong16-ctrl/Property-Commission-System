from __future__ import annotations
from dataclasses import dataclass, field
from typing import List
import random

class Property:
    def __init__(self, address, ptype, valuation, commission_rate=0.01):
        self.address = address
        self.ptype = ptype
        self.valuation = valuation
        self.commission_rate = commission_rate

    def commission(self):
        return self.valuation * self.commission_rate


class Agent:
    def __init__(self, name, reg_no, company, start_year, share_rate=0.7):
        self.name = name
        self.reg_no = reg_no
        self.company = company
        self.start_year = start_year
        self.share_rate = share_rate
        self.sold = []
        self.unsold = []

    def total_commission(self):
        return sum(p.commission() for p in self.sold)

    def commission_after_share(self):
        return self.total_commission() * self.share_rate


class Director(Agent):
    def __init__(self, name, reg_no, company, start_year, override_rate=0.05):
        super().__init__(name, reg_no, company, start_year, share_rate=0.7)
        self.override_rate = override_rate
        self.agents = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def overriding_income(self):
        return sum(agent.total_commission() * self.override_rate for agent in self.agents)

    def total_income(self):
        return self.commission_after_share() + self.overriding_income()


class CommissionSlip:
    @staticmethod
    def slip_for_agent(agent, year=2025):
        print("----- AGENT SLIP -----")
        print(f"Commission Slip for Agent: {agent.name} (Reg: {agent.reg_no})")
        print(f"Company: {agent.company} | Start Year: {agent.start_year}")
        print(f"Year: {year}")
        print("-")

        if not agent.sold:
            print("No properties sold this year.")
        else:
            for i, p in enumerate(agent.sold, start=1):
                print(f"{i}. {p.address} [{p.ptype}] Valuation: ${p.valuation:,.2f}")
                print(f"   Commission rate: {p.commission_rate:.2%} -> ${p.commission():,.2f}")
                print(f"   Sharing rate: {agent.share_rate:.2%} -> Earned: ${p.commission() * agent.share_rate:,.2f}")

        print("-")
        print(f"Total commission (before sharing): ${agent.total_commission():,.2f}")
        print(f"Total commission (after sharing @ {agent.share_rate:.2%}): ${agent.commission_after_share():,.2f}")
        print("\n")

    @staticmethod
    def slip_for_director(director, year=2025):
        print("===== DIRECTOR SUMMARY =====")
        print(f"Commission Slip for Agent: {director.name} (Reg: {director.reg_no})")
        print(f"Company: {director.company} | Start Year: {director.start_year}")
        print(f"Year: {year}")
        print("-")

        if not director.sold:
            print("No properties sold this year.")
        else:
            for i, p in enumerate(director.sold, 1):
                print(f"{i}. {p.address} [{p.ptype}] Valuation: ${p.valuation:,.2f}")
                print(f"   Commission rate: {p.commission_rate:.2%} -> ${p.commission():,.2f}")
                print(f"   Sharing rate: {director.share_rate:.2%} -> Earned: ${p.commission() * director.share_rate:,.2f}")

        print("\nOverriding income breakdown:")
        for agent in director.agents:
            print(f"- Agent {agent.name}: agent total before sharing ${agent.total_commission():,.2f} "
                  f"-> overriding @ {director.override_rate:.2%} = ${agent.total_commission() * director.override_rate:,.2f}")
        print(f"Total overriding income: ${director.overriding_income():,.2f}")
        print(f"Director total income (own after sharing + overriding): ${director.total_income():,.2f}")
        print("\n")


def build_sample_environment():
    company = "BestProperties Pte Ltd"
    directors = []

    for d_idx in range(2):  
        director = Director(f"Director {d_idx+1}", f"D{1000+d_idx}", company, 2010-d_idx, override_rate=0.05+0.02*d_idx)

        for a_idx in range(3):  
            agent = Agent(f"Agent {d_idx+1}.{a_idx+1}", f"A{d_idx+1}{a_idx+1}00", company, 2015-a_idx)

            for u in range(5):
                unique_id = f"U-{d_idx}-{a_idx}-{u}"
                prop = Property(f"Unit {unique_id}, Example Street",
                                random.choice(["HDB", "Condo", "Landed", "Commercial"]),
                                random.uniform(100_000, 1_500_000))
                agent.unsold.append(prop)

            sold_count = random.randint(3, 10)
            for s in range(sold_count):
                unique_id = f"S-{d_idx}-{a_idx}-{s}"
                prop = Property(f"Unit {unique_id}, Example Street",
                                random.choice(["HDB", "Condo", "Landed", "Commercial"]),
                                random.uniform(150_000, 1_500_000))
                agent.sold.append(prop)

            director.add_agent(agent)
        directors.append(director)

    return directors


if __name__ == "__main__":
    directors = build_sample_environment()
    for director in directors:
        CommissionSlip.slip_for_director(director, year=2025)
        for agent in director.agents:
            CommissionSlip.slip_for_agent(agent, year=2025)
