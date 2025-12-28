"""
consumer.py

This worker process connects to a Redis Stream, continuously listens for incoming financial events,
and processes them into the immutable ledger stored in Postgres. 

Responsibilities:
1. Consume events from Redis Streams in an append-only, idempotent manner.
2. Validate event integrity and idempotency to prevent double-processing.
3. Apply business logic for ledger updates (CREDIT/DEBIT) and ensure auditability.
4. Handle errors gracefully, optionally routing invalid events to a Dead Letter Queue.

Time Complexity: O(N) per batch of N events.
Space Complexity: O(1) per event (or O(B) for a batch of size B).

This file is a critical part of the event-driven architecture ensuring that
financial events are safely and reliably persisted, even under high load or system crashes.
"""