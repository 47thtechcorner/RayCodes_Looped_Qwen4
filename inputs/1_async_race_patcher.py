"""Async Wallet & Ledger Settlement Service (Contains Concurrency & Lock-Ordering Bugs)."""
import asyncio
from dataclasses import dataclass, field


@dataclass
class Account:
    account_id: str
    balance: float
    lock: asyncio.Lock = field(default_factory=asyncio.Lock)


class LedgerService:
    def __init__(self) -> None:
        self.accounts: dict[str, Account] = {
            "acct_alpha": Account("acct_alpha", 1000.0),
            "acct_beta": Account("acct_beta", 500.0),
        }
        self.audit_log: list[str] = []

    async def withdraw(self, account_id: str, amount: float) -> bool:
        acct = self.accounts[account_id]
        # BUG 1: Check-then-act race condition without holding acct.lock
        if acct.balance < amount:
            return False
        await asyncio.sleep(0.02)  # Simulates async DB/fraud check I/O
        acct.balance -= amount
        self.audit_log.append(f"withdraw:{account_id}:{amount}")
        return True

    async def transfer(self, src_id: str, dst_id: str, amount: float) -> bool:
        src = self.accounts[src_id]
        dst = self.accounts[dst_id]
        # BUG 2: Unordered lock acquisition (A->B vs B->A deadlock risk)
        async with src.lock:
            await asyncio.sleep(0.01)
            async with dst.lock:
                if src.balance < amount:
                    return False
                src.balance -= amount
                dst.balance += amount
                self.audit_log.append(f"transfer:{src_id}->{dst_id}:{amount}")
                return True


async def main() -> None:
    svc = LedgerService()
    await asyncio.gather(
        svc.withdraw("acct_alpha", 700.0),
        svc.withdraw("acct_alpha", 700.0),
        svc.transfer("acct_alpha", "acct_beta", 100.0),
        svc.transfer("acct_beta", "acct_alpha", 50.0),
    )
    print("Final Alpha:", svc.accounts["acct_alpha"].balance)


if __name__ == "__main__":
    asyncio.run(main())

