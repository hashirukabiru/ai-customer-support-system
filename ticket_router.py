# ticket_router.py
"""
Intelligent ticket routing system for assigning tickets to teams and agents.
"""
from typing import Dict, Any, List, Optional
from datetime import datetime
import random


class TicketRouter:
    """
    Routes tickets to appropriate teams and agents based on classification.
    """
    
    # Define team structures
    TEAMS = {
        "billing": {
            "name": "Billing & Payments Team",
            "agents": ["Sarah Johnson", "Michael Chen", "Emma Rodriguez"],
            "sla_hours": 24,
            "priority_sla_hours": 4
        },
        "technical": {
            "name": "Technical Support Team",
            "agents": ["David Park", "Lisa Anderson", "James Wilson"],
            "sla_hours": 48,
            "priority_sla_hours": 8
        },
        "security": {
            "name": "Security & Compliance Team",
            "agents": ["Alex Thompson", "Maria Garcia"],
            "sla_hours": 2,  # Immediate for security
            "priority_sla_hours": 1
        },
        "account": {
            "name": "Account Management Team",
            "agents": ["Jennifer Lee", "Robert Smith", "Amanda Brown"],
            "sla_hours": 24,
            "priority_sla_hours": 6
        },
        "sales": {
            "name": "Sales & Upgrades Team",
            "agents": ["Christopher Davis", "Michelle White"],
            "sla_hours": 12,
            "priority_sla_hours": 4
        },
        "general": {
            "name": "General Support Team",
            "agents": ["Ryan Martinez", "Sophie Turner", "Kevin Nguyen"],
            "sla_hours": 48,
            "priority_sla_hours": 12
        }
    }
    
    # Category to team mapping
    CATEGORY_TEAM_MAP = {
        "billing": "billing",
        "refund": "billing",
        "upgrade": "sales",
        "technical": "technical",
        "security": "security",
        "account_access": "account",
        "complaint": "general",
        "inquiry": "general",
        "other": "general"
    }
    
    @staticmethod
    def route_ticket(classification: Dict[str, Any]) -> Dict[str, Any]:
        """
        Route ticket to appropriate team and agent.
        
        Args:
            classification: Classification result from AI/hybrid system
            
        Returns:
            Routing information including team, agent, SLA, ticket ID
        """
        category = classification.get("category", "other")
        priority = classification.get("issue_priority", "low")
        tier = classification.get("customer_tier", "free")
        escalation = classification.get("escalation_required", False)
        
        # Determine team
        team_key = TicketRouter.CATEGORY_TEAM_MAP.get(category, "general")
        team_info = TicketRouter.TEAMS[team_key]
        
        # Select agent (simple round-robin simulation)
        agent = TicketRouter._select_agent(team_info["agents"], tier, escalation)
        
        # Determine SLA based on priority
        if priority in ["high", "critical"] or escalation:
            sla_hours = team_info["priority_sla_hours"]
        else:
            sla_hours = team_info["sla_hours"]
        
        # Adjust SLA for customer tier
        if tier == "enterprise":
            sla_hours = max(1, int(sla_hours * 0.5))  # 50% faster for enterprise
        elif tier == "pro":
            sla_hours = max(2, int(sla_hours * 0.75))  # 25% faster for pro
        
        # Generate ticket ID
        ticket_id = TicketRouter._generate_ticket_id(team_key, priority)
        
        # Calculate expected resolution time
        expected_resolution = TicketRouter._calculate_resolution_time(sla_hours)
        
        return {
            "ticket_id": ticket_id,
            "assigned_team": team_info["name"],
            "assigned_agent": agent,
            "team_key": team_key,
            "sla_hours": sla_hours,
            "expected_resolution": expected_resolution,
            "queue_position": TicketRouter._estimate_queue_position(priority, tier),
            "escalated": escalation,
            "routing_reason": TicketRouter._get_routing_reason(category, priority, escalation)
        }
    
    @staticmethod
    def _select_agent(agents: List[str], tier: str, escalation: bool) -> str:
        """
        Select best agent for the ticket.
        
        Args:
            agents: List of available agents
            tier: Customer tier
            escalation: Whether ticket is escalated
            
        Returns:
            Agent name
        """
        # In a real system, this would check agent availability, workload, etc.
        # For now, use tier-based selection
        if escalation or tier == "enterprise":
            # Assign to first (senior) agent
            return agents[0]
        else:
            # Random selection from available agents
            return random.choice(agents)
    
    @staticmethod
    def _generate_ticket_id(team_key: str, priority: str) -> str:
        """
        Generate a unique ticket ID.
        
        Args:
            team_key: Team identifier
            priority: Priority level
            
        Returns:
            Ticket ID string
        """
        # Prefix mapping
        prefix_map = {
            "billing": "BIL",
            "technical": "TEC",
            "security": "SEC",
            "account": "ACC",
            "sales": "SAL",
            "general": "GEN"
        }
        
        prefix = prefix_map.get(team_key, "GEN")
        
        # Priority indicator
        priority_code = priority[0].upper() if priority else "M"
        
        # Timestamp-based number
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_suffix = random.randint(10, 99)
        
        return f"{prefix}-{priority_code}-{timestamp[-6:]}{random_suffix}"
    
    @staticmethod
    def _calculate_resolution_time(sla_hours: int) -> str:
        """
        Calculate human-readable expected resolution time.
        
        Args:
            sla_hours: SLA in hours
            
        Returns:
            Human-readable time string
        """
        if sla_hours <= 1:
            return "Within 1 hour"
        elif sla_hours <= 4:
            return f"Within {sla_hours} hours"
        elif sla_hours <= 24:
            return f"Within {sla_hours} hours (same day)"
        elif sla_hours <= 48:
            return f"Within {sla_hours // 24} business days"
        else:
            return f"Within {sla_hours // 24} business days"
    
    @staticmethod
    def _estimate_queue_position(priority: str, tier: str) -> int:
        """
        Estimate position in queue (simulated).
        
        Args:
            priority: Priority level
            tier: Customer tier
            
        Returns:
            Queue position number
        """
        base_position = {
            "critical": 1,
            "high": random.randint(2, 5),
            "medium": random.randint(6, 15),
            "low": random.randint(16, 30)
        }.get(priority, 20)
        
        # Enterprise gets priority
        if tier == "enterprise":
            base_position = max(1, base_position - 10)
        elif tier == "pro":
            base_position = max(2, base_position - 5)
        
        return base_position
    
    @staticmethod
    def _get_routing_reason(category: str, priority: str, escalation: bool) -> str:
        """
        Get human-readable routing reason.
        
        Args:
            category: Issue category
            priority: Priority level
            escalation: Escalation flag
            
        Returns:
            Routing reason string
        """
        if escalation:
            return f"Escalated {category} issue requiring immediate attention"
        elif priority == "critical":
            return f"Critical {category} issue - high priority routing"
        else:
            return f"Standard {category} request routing"
