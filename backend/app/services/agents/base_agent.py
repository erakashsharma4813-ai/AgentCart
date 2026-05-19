from abc import ABC, abstractmethod
from typing import Dict, Any
from app.models.workflow import AgentType


class BaseAgent(ABC):
    """Base class for all agents"""

    def __init__(self, agent_type: AgentType, name: str):
        self.agent_type = agent_type
        self.name = name

    @abstractmethod
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute agent logic"""
        pass

    @abstractmethod
    def requires_approval(self) -> bool:
        """Check if this agent requires user approval"""
        pass

    def get_metadata(self) -> Dict[str, Any]:
        """Get agent metadata"""
        return {
            "agent_type": self.agent_type,
            "name": self.name,
            "requires_approval": self.requires_approval(),
        }
