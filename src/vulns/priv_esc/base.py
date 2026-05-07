from abc import ABC, abstractmethod


class PrivilegeEscalation(ABC):
    @abstractmethod
    def run(self):
        """Run the privilege escalation check or exploit."""

    @abstractmethod
    def check(self):
        """Check if the privilege escalation exploit was successful."""
