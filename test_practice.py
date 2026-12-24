import importlib
import os
from datetime import datetime

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

module = importlib.import_module(os.environ.get('PRACTICE_MODULE', 'start'))
Base, Stock, EquipmentRequest, allocate = module.Base, module.Stock, module.EquipmentRequest, module.allocate


@pytest.mark.parametrize('amount,needs,expected,remaining', [
    (80, [30, 70], [30, 50], 0), (95, [20, 30, 60], [20, 30, 45], 0),
    (100, [30, 20], [30, 20], 50), (0, [30], [0], 0), (30, [30], [30], 0),
])
async def test_distribution(amount, needs, expected, remaining):
    engine = create_async_engine('sqlite+aiosqlite://')
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    sessions = async_sessionmaker(engine, expire_on_commit=False)
    async with sessions() as session, session.begin():
        session.add(Stock(id=1, available=amount))
        session.add_all(EquipmentRequest(requested=n, create_date=datetime(2026, 1, 1)) for n in needs)
    async with sessions() as session, session.begin():
        await allocate(session)
    async with sessions() as session:
        requests = (await session.scalars(select(EquipmentRequest).order_by(EquipmentRequest.id))).all()
        assert [r.allocated for r in requests] == expected
        assert (await session.get(Stock, 1)).available == remaining
    await engine.dispose()


async def test_rollback():
    engine = create_async_engine('sqlite+aiosqlite://')
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    sessions = async_sessionmaker(engine, expire_on_commit=False)
    async with sessions() as session, session.begin():
        session.add(Stock(id=1, available=80))
        session.add_all([EquipmentRequest(requested=30), EquipmentRequest(requested=70)])
    with pytest.raises(RuntimeError):
        async with sessions() as session, session.begin():
            await allocate(session, fail=True)
    async with sessions() as session:
        assert (await session.get(Stock, 1)).available == 80
        assert [r.allocated for r in (await session.scalars(select(EquipmentRequest))).all()] == [0, 0]
    await engine.dispose()
